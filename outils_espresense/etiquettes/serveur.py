"""Etiquettes QR des modules : page servie sur http://127.0.0.1:8630/ (guide : outils_docs/guides_outils/etiquettes.md).

Ce PC seulement (Acces local) ; meme garde HTTP que l'annuaire (GestionBase). Que des GET, sans ecriture : IP et MAC
restent en memoire et ne partent que vers la page de ce PC.
"""
import argparse
import re
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from outils_espresense.annuaire import presence, registre
from outils_espresense.annuaire.acces import Acces
from outils_espresense.annuaire.serveur import GestionBase, _Serveur, port_valide
from outils_espresense.commun.cenv import lire_cenv, trouver_cenv
from outils_espresense.commun.idf import DEPOT
from outils_espresense.commun.module_http import lire_info
from outils_espresense.commun.secrets import charger_valeurs
from outils_espresense.etiquettes.contenu import etiquette, lire_arp
from outils_espresense.etiquettes.verdict import verdict

PORT = 8630
NOM = 'Etiquettes QR'  # = OutilPage.nom de registre.OUTILS_PAGE (fiche de presence)
PAGE = Path(__file__).with_name('page.html')
LIB = Path(__file__).with_name('lib') / 'qr-code-styling.min.js'
INI = DEPOT / 'secrets' / 'valeurs.ini'


def secrets_ou_rien(ini: Path) -> dict | None:
    """Valeurs de secrets/valeurs.ini ; None si le fichier est illisible (depot verrouille)."""
    try:
        return charger_valeurs(ini) if Path(ini).is_file() else None
    except KeyError:
        return None


def lire_verdict(q: dict) -> dict | None:
    """verdict() pour octets entier 1-3000 et taille 10-100 mm ; None si la requete sort de ces bornes."""
    o, mm = q.get('octets', ''), q.get('mm', '')
    if not (o.isascii() and o.isdigit() and len(o) <= 4 and re.fullmatch(r'\d{1,3}(\.\d{1,2})?', mm)):
        return None
    o, mm = int(o), float(mm)
    return verdict(o, mm) if 1 <= o <= 3000 and 10 <= mm <= 100 else None


def cree(port: int, racine: Path = DEPOT, ini: Path = INI, lire_json=lire_info, arp=lire_arp) -> _Serveur:
    acces = Acces(port, local=True)

    class Gestion(GestionBase):
        def do_GET(self):
            if not acces.controle(self):
                return
            if not acces.origine_autorisee(self):  # fetch d'un autre site : la page n'a pas a lui repondre
                return self.repondre(403, {'erreur': 'origine refusee'})
            url = urlsplit(self.path)
            q = {k: v[0] for k, v in parse_qs(url.query).items()}
            if url.path == '/':
                return self.repondre(200, PAGE.read_bytes(), 'text/html; charset=utf-8')
            if url.path == '/qr.js':
                return self.repondre(200, LIB.read_bytes(), 'text/javascript; charset=utf-8')
            if url.path == '/modules':
                return self.repondre(200, registre.modules(racine))
            if url.path == '/etiquette':
                try:
                    cenv = lire_cenv(trouver_cenv(q.get('env', ''), racine))
                except FileNotFoundError:
                    return self.repondre(404, {'erreur': 'module introuvable'})
                except ValueError as e:
                    return self.repondre(400, {'erreur': str(e)})
                return self.repondre(200, etiquette(cenv, secrets_ou_rien(ini), lire_json, arp))
            if url.path == '/verdict':
                v = lire_verdict(q)
                if v is None:
                    return self.repondre(400, {'erreur': 'octets entier de 1 a 3000 et mm de 10 a 100 attendus'})
                return self.repondre(200, v)
            self.repondre(404, {'erreur': 'introuvable'})

    return _Serveur(('127.0.0.1', port), Gestion)


def main(argv: list | None = None) -> int:
    p = argparse.ArgumentParser(description='Etiquettes QR des modules (guide : outils_docs/guides_outils/etiquettes.md)')
    p.add_argument('--port', type=port_valide, default=PORT)
    a = p.parse_args(argv)
    try:
        srv = cree(a.port)
    except OSError:
        print(f'Port {a.port} deja pris (etiquettes deja lancees ?) : http://127.0.0.1:{a.port}/')
        return 1
    presence.ecrire_fiche(presence.dossier_presence(presence.dossier_donnees()), NOM, a.port)
    print(f'Etiquettes QR -> http://127.0.0.1:{a.port}/', flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()
    return 0
