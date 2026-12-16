"""Relais syslog des modules : python -m outils_espresense.syslog (guide : outils_docs/guides_outils/syslog.md).

Un fil par module (relais.py) et une page d'etat en texte sur http://127.0.0.1:8640/. Le port, pris en exclusif avant
toute connexion, interdit un second relais : deux relais se chasseraient l'un l'autre du journal des modules.
"""
import argparse
import threading
from functools import partial
from pathlib import Path
from urllib.parse import urlsplit

from outils_espresense.annuaire import presence, registre
from outils_espresense.annuaire.acces import Acces
from outils_espresense.annuaire.serveur import GestionBase, _Serveur, port_valide
from outils_espresense.commun.cenv import lire_cenv, trouver_cenv
from outils_espresense.commun.idf import DEPOT
from outils_espresense.commun.secrets import charger_valeurs, resoudre
from outils_espresense.syslog.recepteur import port_syslog
from outils_espresense.syslog.relais import Relais

PORT = 8640
NOM = 'Relais syslog'  # = OutilPage.nom de registre.OUTILS_PAGE (fiche de presence)
INI = DEPOT / 'secrets' / 'valeurs.ini'
PAGE_SYSLOG = 'http://127.0.0.1:7200/'


def adresse_de(env: str, racine: Path, ini: Path) -> str:
    """Adresse du module ; KeyError si elle est vide ou si le depot est verrouille."""
    adresse = lire_cenv(trouver_cenv(env, racine)).adresse
    if not adresse:
        raise KeyError(f'{env} : adresse vide')
    return resoudre({'adresse': adresse}, charger_valeurs(ini))['adresse']


def page(etats: list) -> str:
    lignes = [f'Journaux des modules -> serveur syslog ({PAGE_SYSLOG})', '']
    if not etats:
        lignes.append('Aucun module dans modules/<etage>/<local>/.')
    if any(e['etat'] == 'connecte' and not e['recepteur'] for e in etats):  # vu a l'envoi seulement, pas en continu
        lignes += ['Serveur syslog absent au dernier envoi : le lancer depuis sa tuile de l annuaire. Ce message part des '
                   'que la ligne suivante est recue.', '']
    for e in etats:
        lignes.append(f"{e['env']:<32} {e['etat']:<14} {e['lignes']} ligne(s) envoyee(s), derniere : {e['derniere'] or '-'}")
    return '\n'.join(lignes) + '\n'


def cree(port: int, relais: list) -> _Serveur:
    acces = Acces(port, local=True)

    class Gestion(GestionBase):
        def do_GET(self):
            if not acces.controle(self):
                return
            if not acces.origine_autorisee(self):
                return self.repondre(403, {'erreur': 'origine refusee'})
            if urlsplit(self.path).path != '/':
                return self.repondre(404, {'erreur': 'introuvable'})
            self.repondre(200, page([r.etat() for r in relais]).encode('utf-8'), 'text/plain; charset=utf-8')

    return _Serveur(('127.0.0.1', port), Gestion)


def main(argv: list | None = None) -> int:
    p = argparse.ArgumentParser(description='Journaux des modules vers syslog (guide : outils_docs/guides_outils/syslog.md)')
    p.add_argument('--port', type=port_valide, default=PORT)
    a = p.parse_args(argv)
    recepteur = ('127.0.0.1', port_syslog())
    relais = [Relais(m['env'], partial(adresse_de, m['env'], DEPOT, INI), recepteur) for m in registre.modules(DEPOT)]
    try:
        srv = cree(a.port, relais)
    except OSError:
        print(f'Port {a.port} deja pris (relais deja lance ?) : http://127.0.0.1:{a.port}/')
        return 1
    presence.ecrire_fiche(presence.dossier_presence(presence.dossier_donnees()), NOM, a.port)
    print(f'Relais syslog, {len(relais)} module(s) -> http://127.0.0.1:{a.port}/', flush=True)
    arret = threading.Event()
    for r in relais:
        threading.Thread(target=r.boucler, args=(arret,), daemon=True).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        arret.set()
        srv.server_close()
    return 0
