"""Outil de module : python outils_espresense/module.py <env> <sauvegarde|compile|flash|wifi|regle> [--premier|--cable] [--oui] [--mdp]

Guide : outils_docs/guides_outils/module.md. Ne montre jamais un secret : tout texte affiche ou journalise passe par masquer().
"""
import argparse, importlib.util, os, subprocess, sys
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit

if not __package__:  # lance comme script : rendre le paquet importable
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from outils_espresense.commun.cenv import Cenv, lire_cenv, trouver_cenv
from outils_espresense.commun.flash import ecrire_adresse, flasher_cable, flasher_url, redemarrer
from outils_espresense.commun.idf import DEPOT, compiler, environnement_idf, python_idf, sans_msys
from outils_espresense.commun.improv import PortOccupe, envoyer_wifi
from outils_espresense.commun.module_http import (ModuleInjoignable, appliquer_modele, ecrire, essayer_modele,
                                                  lire_types, typer)
from outils_espresense.commun.sauvegarde import purger, sauvegarder
from outils_espresense.commun.secrets import (CLES_MOT_DE_PASSE, CLES_SENSIBLES, PREFIXE, charger_valeurs, masquer,
                                              resoudre)

ACTIONS = ('sauvegarde', 'compile', 'flash', 'wifi', 'regle')
INI = DEPOT / 'secrets' / 'valeurs.ini'
RELANCE = 'OUTILS_ESPRESENSE_RELANCE'  # pose dans l'outil relance par le Python d'ESP-IDF : une seule relance


def journaliser(chemin_cenv: Path, action: str, resultat: str, secrets: dict, quand: datetime | None = None) -> None:
    ligne = f'- {(quand or datetime.now()):%Y-%m-%d %H:%M} | {action} | {masquer(resultat, secrets, frozenset())}\n'
    with open(chemin_cenv.parent / 'journal.md', 'a', encoding='utf-8') as f:
        f.write(ligne)


def _sauvegarde_auto(cenv: Cenv, origine: str, secrets: dict) -> Path:
    f = sauvegarder(cenv, origine, secrets)
    purger(f.parent, datetime.now())
    return f


def regler(cenv: Cenv, secrets: dict, confirmer, mdp: bool = False) -> str:
    """[reglages] du .cenv vers le module : essai (?dry), diff masque, confirmation, puis seulement les cles changees.
    Les mots de passe (masques par le firmware, donc incomparables) ne partent qu'avec mdp=True, par /wifi/main."""
    valeurs = resoudre({k: v for k, v in cenv.reglages.items() if v}, secrets)  # cle vide (room =) : non envoyee
    modele = typer({k: v for k, v in valeurs.items() if k not in CLES_MOT_DE_PASSE}, lire_types(cenv.adresse))
    secrets_mdp = {k: v for k, v in valeurs.items() if k in CLES_MOT_DE_PASSE} if mdp else {}
    changes = essayer_modele(cenv.adresse, modele)
    if not changes and not secrets_mdp:
        return 'rien a changer'
    lignes = [f'{c["key"]} : {masquer(c.get("from"), secrets, CLES_SENSIBLES, c["key"])} -> '
              f'{masquer(c.get("to"), secrets, CLES_SENSIBLES, c["key"])}' for c in changes]
    lignes += [f'{k} : envoye (valeur masquee)' for k in secrets_mdp]
    if not confirmer('\n'.join(lignes)):
        return 'annule'
    _sauvegarde_auto(cenv, 'avant-reglage', secrets)
    if secrets_mdp:
        ecrire(cenv.adresse, 'main', secrets_mdp)
    redemarre = appliquer_modele(cenv.adresse, modele) if changes else False
    if secrets_mdp and not redemarre:
        redemarrer(cenv.adresse)  # les mots de passe ne servent qu'au demarrage suivant
    return f'{len(changes)} reglage(s) change(s)' + (', mots de passe envoyes' if secrets_mdp else '')


def demander(texte: str) -> bool:
    print(texte)
    return input('Appliquer ? [o/N] ').strip().lower() in ('o', 'oui')


def executer(cenv: Cenv, action: str, secrets: dict, confirmer, premier: bool, mdp: bool,
             cable: bool = False) -> str:
    if action == 'sauvegarde':
        return f'sauvegarde {sauvegarder(cenv, "manuelle", secrets).name}'
    if action == 'compile':
        return f'{compiler(cenv).stat().st_size} octets'
    if action == 'flash':
        if premier or cable:
            if not confirmer(f'Effacement complet de la flash de {cenv.env} sur {cenv.port}, puis flash par cable.'
                             if premier else f'Flash par cable de {cenv.env} sur {cenv.port}, table de partitions '
                             'comprise, sans effacement (refuse si les reglages du module devaient etre perdus).'):
                return 'annule'
            if cenv.adresse:  # module deja deploye : garder ses reglages avant d'ecrire
                try:
                    _sauvegarde_auto(cenv, 'avant-flash', secrets)
                except ModuleInjoignable as e:
                    print(masquer(f'pas de sauvegarde avant flash par cable : {e}', secrets, frozenset()))
            ip = flasher_cable(cenv, effacer=premier)
            return 'flash par cable ; ' + ('adresse rangee dans secrets/valeurs.ini' if ip else
                                           'pas d IP au demarrage (donner le Wi-Fi : action wifi)')
        if not cenv.adresse:
            raise ValueError(f'{cenv.env} : adresse vide, premier flash avec --premier')
        try:
            _sauvegarde_auto(cenv, 'avant-flash', secrets)
        except ModuleInjoignable as e:
            print(masquer(f'pas de sauvegarde avant flash : {e}', secrets, frozenset()))
        return f'flash par URL ; module revenu, version {flasher_url(cenv, compiler(cenv))}'
    if action == 'wifi':
        w = resoudre(cenv.wifi, secrets)
        url = envoyer_wifi(cenv.port, w['ssid'], w['mdp'])
        ecrire_adresse(cenv.chemin, cenv.env, urlsplit(url).hostname or url)
        return 'Wi-Fi donne ; adresse rangee dans secrets/valeurs.ini'
    return regler(cenv, secrets, confirmer, mdp)


def main(argv: list | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    p = argparse.ArgumentParser(description='Outil de module ESPresense (guide : outils_docs/guides_outils/module.md)')
    p.add_argument('env')
    p.add_argument('action', choices=ACTIONS)
    par_cable = p.add_mutually_exclusive_group()
    par_cable.add_argument('--premier', action='store_true',
                           help='flash par cable avec effacement complet (module neuf)')
    par_cable.add_argument('--cable', action='store_true',
                           help='flash par cable sans effacement (nouvelle table de partitions)')
    p.add_argument('--oui', action='store_true', help='ne pas demander de confirmation')
    p.add_argument('--mdp', action='store_true', help='regle : envoyer aussi mqtt_user et mqtt_pass')
    a = p.parse_args(argv)
    chemin = None
    try:
        chemin = trouver_cenv(a.env, DEPOT)
        cenv = lire_cenv(chemin)
        secrets = charger_valeurs(INI)
        if cenv.adresse.startswith(PREFIXE):
            cenv.adresse = resoudre({'adresse': cenv.adresse}, secrets)['adresse']
    except (FileNotFoundError, KeyError, ValueError) as e:  # messages sans valeur secrete (noms seulement)
        print(f'echec : {e}')
        if chemin:  # .cenv trouve mais illisible, ou secrets illisibles : l'echec va aussi dans son journal
            journaliser(chemin, a.action, f'echec : {e}', {})
        return 1
    try:
        if a.action == 'wifi' and importlib.util.find_spec('serial') is None:
            if os.environ.get(RELANCE):
                raise RuntimeError(f'pyserial absent de {sys.executable} (Python d ESP-IDF) : pip install pyserial')
            # pyserial n'est que dans le venv d'ESP-IDF : relancer l'outil avec son Python (il journalise lui-meme)
            return subprocess.call([str(python_idf(environnement_idf())), __file__, *argv],
                                   env=sans_msys({**os.environ, RELANCE: '1'}))
        resultat = executer(cenv, a.action, secrets, (lambda t: True) if a.oui else demander, a.premier, a.mdp,
                            a.cable)
    except PortOccupe as e:
        print(e)
        return 2
    # OSError : port serie absent (pyserial), export.ps1 introuvable ; CalledProcessError : export.ps1 en echec
    except (ModuleInjoignable, RuntimeError, KeyError, ValueError, OSError, subprocess.CalledProcessError) as e:
        resultat = f'echec : {e}'
        journaliser(cenv.chemin, a.action, resultat, secrets)
        print(masquer(resultat, secrets, frozenset()))
        return 1
    journaliser(cenv.chemin, a.action, resultat, secrets)
    print(masquer(resultat, secrets, frozenset()))
    return 0


if __name__ == '__main__':
    sys.exit(main())
