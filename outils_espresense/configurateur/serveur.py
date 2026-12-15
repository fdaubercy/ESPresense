"""Configurateur d'env : python -m outils_espresense.configurateur [--port 8620]

Guide : outils_docs/guides_outils/configurateur.md. Une page (page.html) qui cree ou modifie le .cenv d'un module.
Ce PC seulement (Acces local) ; meme garde HTTP que l'annuaire (GestionBase). Les regles sont dans formulaire.py,
l'ecriture dans ecriture.py ; la page ne fait qu'afficher ce que POST /essai renvoie.
"""
import argparse
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from outils_espresense.annuaire import presence
from outils_espresense.annuaire.acces import Acces
from outils_espresense.annuaire.serveur import GestionBase, _Serveur, port_valide
from outils_espresense.commun.cenv import lire_cenv, trouver_cenv
from outils_espresense.commun.idf import DEPOT
from outils_espresense.commun.secrets import LONGUEUR_MIN, charger_valeurs
from outils_espresense.configurateur import ecriture
from outils_espresense.configurateur.formulaire import valider
from outils_espresense.configurateur.listes import listes, modeles, noms_secrets

PORT = 8620
NOM = "Configurateur d'env"  # = OutilPage.nom de registre.OUTILS_PAGE (fiche de presence)
TAILLE_MAX = 16 * 1024  # un .cenv a 55 reglages depasse les 4 Ko de l'annuaire
PAGE = Path(__file__).with_name('page.html')
INI = DEPOT / 'secrets' / 'valeurs.ini'


def proposer(d: dict, racine: Path, ini: Path) -> tuple:
    """-> (reponse pour la page, prive) ; prive = {"texte", "chemin", "origine"} pour l'ecriture, absent s'il y a des
    erreurs. reponse = {"env", "chemin", "diff", "erreurs", "empreinte", "conflit", "verrouille"}."""
    noms = noms_secrets(ini)
    connues = [v for v in charger_valeurs(ini).values() if len(v) >= LONGUEUR_MIN] if noms is not None else []
    env, sections, erreurs = valider(d, racine, set(noms or []), connues)
    reponse = {'env': env, 'chemin': None, 'diff': '', 'erreurs': erreurs, 'empreinte': None, 'conflit': None,
               'verrouille': noms is None}
    if erreurs:
        return reponse, None
    origine = trouver_cenv(d['origine'], racine) if d.get('origine') else None
    m = dict(sections['module'])
    depart_chemin = origine or Path(racine) / 'modules' / 'base' / f"{m['base']}-base.cenv"
    depart = ecriture.lire(depart_chemin)
    dossier = origine.parent if origine else Path(racine) / 'modules' / m['etage'] / m['local']
    chemin = dossier / f'{env}.cenv'
    texte = ecriture.rendre(depart, sections)
    try:
        ecriture.verifier(texte, env)
    except ValueError as e:
        erreurs.append({'champ': 'cenv', 'message': str(e)})
        return reponse, None
    if origine is None and any(dossier.glob('*.cenv')):
        reponse['conflit'] = f'{dossier.relative_to(racine).as_posix()} a deja un module : le modifier plutot'
    elif origine is not None and chemin != origine and chemin.exists():
        reponse['conflit'] = f'{chemin.name} existe deja'
    rel = lambda p: Path(p).relative_to(racine).as_posix()
    reponse.update(chemin=rel(chemin), diff=ecriture.differentiel(depart, texte, rel(depart_chemin), rel(chemin)),
                   empreinte=ecriture.empreinte(depart) if origine else None)
    return reponse, {'texte': texte, 'chemin': chemin, 'origine': origine}


def contenu(racine: Path, env: str = '', base: str = '') -> dict:
    """Valeurs d'un module existant (et l'empreinte du fichier lu), ou du modele d'une base pour un nouveau module."""
    if base:
        if base not in modeles(racine):
            raise ValueError(f'base sans modele : {base!r}')
        chemin = Path(racine) / 'modules' / 'base' / f'{base}-base.cenv'
    else:
        chemin = trouver_cenv(env, racine)
    c = lire_cenv(chemin)
    return {'module': {'base': c.base, 'port': c.port, 'etage': c.etage, 'local': c.local, 'adresse': c.adresse},
            'compilation': [list(p) for p in c.compilation.items()], 'reglages': [list(p) for p in c.reglages.items()],
            'wifi': {'ssid': c.wifi.get('ssid', ''), 'mdp': c.wifi.get('mdp', '')},
            'empreinte': None if base else ecriture.empreinte(ecriture.lire(chemin))}


def cree(port: int, racine: Path = DEPOT, ini: Path = INI) -> _Serveur:
    acces = Acces(port, local=True)
    verrou = __import__('threading').Lock()  # deux /ecris simultanes : l'empreinte est relue sous le verrou

    class Gestion(GestionBase):
        def do_GET(self):
            if not acces.controle(self):
                return
            url = urlsplit(self.path)
            if url.path == '/':
                return self.repondre(200, PAGE.read_bytes(), 'text/html; charset=utf-8')
            if url.path == '/listes':
                return self.repondre(200, listes(racine, ini))
            if url.path == '/cenv':
                try:
                    q = {k: v[0] for k, v in parse_qs(url.query).items()}
                    return self.repondre(200, contenu(racine, q.get('env', ''), q.get('base', '')))
                except FileNotFoundError:
                    return self.repondre(404, {'erreur': 'module introuvable'})
                except ValueError as e:
                    return self.repondre(400, {'erreur': str(e)})
            self.repondre(404, {'erreur': 'introuvable'})

        def do_POST(self):
            d = self.lire_post(acces, TAILLE_MAX)
            if d is None:
                return
            chemin = urlsplit(self.path).path
            if chemin not in ('/essai', '/ecris'):
                return self.repondre(404, {'erreur': 'introuvable'})
            with verrou:
                reponse, prive = proposer(d, racine, ini)
                if chemin == '/essai':
                    return self.repondre(200, reponse)
                if reponse['verrouille']:
                    return self.repondre(409, {**reponse, 'erreur': 'secrets/valeurs.ini illisible (git-crypt unlock)'})
                if prive is None:
                    return self.repondre(400, reponse)
                if reponse['conflit']:
                    return self.repondre(409, {**reponse, 'erreur': reponse['conflit']})
                if prive['origine'] is not None and d.get('empreinte') != reponse['empreinte']:
                    return self.repondre(409, {**reponse, 'erreur': 'fichier modifie depuis sa lecture : recharger'})
                try:
                    ecriture.ecrire(prive['chemin'], prive['texte'], prive['origine'])
                except OSError as e:
                    return self.repondre(500, {**reponse, 'erreur': f'ecriture impossible : {e}'})
            self.repondre(200, reponse)

    return _Serveur(('127.0.0.1', port), Gestion)


def main(argv: list | None = None) -> int:
    p = argparse.ArgumentParser(description="Configurateur d'env ESPresense (guide : outils_docs/guides_outils/configurateur.md)")
    p.add_argument('--port', type=port_valide, default=PORT)
    a = p.parse_args(argv)
    try:
        srv = cree(a.port)
    except OSError:
        print(f'Port {a.port} deja pris (configurateur deja lance ?) : http://127.0.0.1:{a.port}/')
        return 1
    presence.ecrire_fiche(presence.dossier_presence(presence.dossier_donnees()), NOM, a.port)
    print(f"Configurateur d'env -> http://127.0.0.1:{a.port}/", flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()
    return 0
