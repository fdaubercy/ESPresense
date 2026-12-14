"""Annuaire des outils ESPresense : python -m outils_espresense.annuaire [--port 7610] [--local] [--sans-navigateur]

Guide : outils_docs/guides_outils/annuaire.md. Une page (page.html) qui lance l'outil de module (module.py) et montre
la progression des plans. Acces : acces.py. Une commande a la fois : lanceur.py.
"""
import argparse, json, os, socket, threading, urllib.request, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from outils_espresense.annuaire import acces as ac, plans, registre
from outils_espresense.annuaire.acces import Acces
from outils_espresense.annuaire.lanceur import Lanceur, Occupe
from outils_espresense.commun.idf import DEPOT

PORT = 7610
TAILLE_MAX = 4096
PAGE = Path(__file__).with_name('page.html')
SANS_PROXY = urllib.request.build_opener(urllib.request.ProxyHandler({}))  # 127.0.0.1 : jamais de proxy


def dossier_donnees() -> Path:
    force = os.environ.get('OUTILS_ESPRESENSE_DOSSIER')
    base = os.environ.get('LOCALAPPDATA') or str(Path.home() / 'AppData' / 'Local')
    return Path(force) if force else Path(base) / 'outils_espresense'


class _Serveur(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = False

    def server_bind(self):
        # Windows : adresse exclusive, sans quoi un programme lie a 127.0.0.1:port n'empeche pas le bind sur 0.0.0.0
        exclusive = getattr(socket, 'SO_EXCLUSIVEADDRUSE', None)
        if exclusive is not None:
            self.socket.setsockopt(socket.SOL_SOCKET, exclusive, 1)
        super().server_bind()


def cree(port: int, lanceur: Lanceur, acces: Acces, racine: Path = DEPOT) -> ThreadingHTTPServer:
    """Serveur lie a (acces.hote, port) ; OSError si le port est pris, meme par un autre programme."""

    class Gestion(BaseHTTPRequestHandler):
        timeout = 30

        def log_message(self, *args):  # pas de journal des requetes : le jeton passe dans l'adresse
            pass

        def repondre(self, code: int, donnees, type_='application/json; charset=utf-8'):
            corps = donnees if isinstance(donnees, bytes) else json.dumps(donnees, ensure_ascii=False).encode('utf-8')
            self.send_response(code)
            self.send_header('Content-Type', type_)
            self.send_header('Cache-Control', 'no-store')
            self.send_header('Content-Length', str(len(corps)))
            self.end_headers()
            self.wfile.write(corps)

        def do_GET(self):
            if not acces.controle(self):
                return
            chemin = urlsplit(self.path).path
            if chemin == '/':
                return self.repondre(200, PAGE.read_bytes(), 'text/html; charset=utf-8')
            if chemin == '/modules':
                return self.repondre(200, registre.modules(racine))
            if chemin == '/plans':
                try:
                    return self.repondre(200, plans.plans(racine))
                except (RuntimeError, ValueError) as e:  # node absent ou en echec, sortie illisible
                    return self.repondre(500, {'erreur': str(e)})
            if chemin == '/etat':
                liens = acces.liens_reseau() if ac.est_local(self.client_address) else []
                return self.repondre(200, {'annuaire': 'espresense', **lanceur.etat(), 'liens_reseau': liens})
            self.repondre(404, {'erreur': 'introuvable'})

        def do_POST(self):
            if not acces.controle(self):
                return
            n = self.headers.get('Content-Length', '0')
            n = int(n) if n.isdigit() and n.isascii() else -1
            if n < 0 or n > TAILLE_MAX:
                self.close_connection = True
                return self.repondre(400 if n < 0 else 413, {'erreur': 'corps refuse'})
            corps = self.rfile.read(n)
            if self.headers.get('X-Annuaire') != '1' or not acces.origine_autorisee(self):
                return self.repondre(403, {'erreur': 'origine ou en-tete X-Annuaire refuses'})
            try:
                d = json.loads(corps or b'{}')
                if not isinstance(d, dict):
                    raise ValueError('objet JSON attendu')
                chemin = urlsplit(self.path).path
                if chemin == '/lance':
                    lanceur.lance(registre.commande(racine, d.get('env'), d.get('action'), d.get('option', False)))
                elif chemin == '/repond':
                    if not isinstance(d.get('oui'), bool):
                        raise ValueError('oui : true ou false attendu')
                    lanceur.repond(d['oui'])
                elif chemin == '/arrete':
                    lanceur.arrete()
                else:
                    return self.repondre(404, {'erreur': 'introuvable'})
            except Occupe as e:
                return self.repondre(409, {'erreur': str(e)})
            except ValueError as e:  # json.JSONDecodeError en derive
                return self.repondre(400, {'erreur': str(e)})
            self.repondre(200, {'ok': True})

    return _Serveur((acces.hote, port), Gestion)


def est_annuaire(port: int) -> bool:
    try:
        with SANS_PROXY.open(f'http://127.0.0.1:{port}/etat', timeout=2) as r:
            return json.load(r).get('annuaire') == 'espresense'
    except (OSError, ValueError, AttributeError):
        return False


def main(argv: list | None = None) -> int:
    p = argparse.ArgumentParser(description='Annuaire des outils ESPresense (guide : outils_docs/guides_outils/annuaire.md)')
    p.add_argument('--port', type=int, default=PORT)
    p.add_argument('--local', action='store_true', help='ce PC seulement (pas d acces depuis le reseau)')
    p.add_argument('--sans-navigateur', action='store_true', help='ne pas ouvrir la page')
    a = p.parse_args(argv)
    lien = f'http://127.0.0.1:{a.port}/'
    acces = Acces(a.port, a.local)
    lanceur = Lanceur(dossier_donnees())
    try:
        srv = cree(a.port, lanceur, acces)
    except OSError:
        if est_annuaire(a.port):
            print(f'Annuaire deja lance : {lien}')
            if not a.sans_navigateur:
                webbrowser.open(lien)
            return 0
        print(f'Port {a.port} tenu par un autre programme : annuaire non lance (--port pour en choisir un autre)')
        return 1
    print(f'Annuaire ESPresense -> {lien}', flush=True)
    for l in acces.liens_reseau():
        print(f'   depuis un autre appareil du reseau : {l}', flush=True)
    if not a.sans_navigateur:
        threading.Timer(0.5, webbrowser.open, (lien,)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        lanceur.fermer()
        srv.server_close()
    return 0
