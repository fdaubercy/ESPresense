"""Annuaire des outils ESPresense : python -m outils_espresense.annuaire [--port 7610] [--local] [--sans-navigateur]

Guide : outils_docs/guides_outils/annuaire.md. Une page (page.html) qui lance l'outil de module (module.py), lance et
arrete les outils a page (registre.OUTILS_PAGE, presence.py) et montre la progression des plans. Acces : acces.py.
Une commande a la fois par lanceur : lanceur.py.
"""
import argparse, json, socket, threading, urllib.request, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from outils_espresense.annuaire import acces as ac, plans, presence, registre
from outils_espresense.annuaire.acces import Acces
from outils_espresense.annuaire.lanceur import Lanceur, Occupe
from outils_espresense.annuaire.presence import dossier_donnees
from outils_espresense.commun.idf import DEPOT

PORT = 7610
TAILLE_MAX = 4096
VIDAGE_MAX = 64 * 1024 * 1024  # corps refuse vide jusqu'a cette taille ; au-dela (annonce absurde), connexion coupee
PAGE = Path(__file__).with_name('page.html')
SANS_PROXY = urllib.request.build_opener(urllib.request.ProxyHandler({}))  # 127.0.0.1 : jamais de proxy


def jette(rfile, restant: int) -> None:
    """Lit et jette le corps d'une requete refusee : fermer avec un corps non lu envoie sous Windows un RST qui efface la
    reponse chez le client (WLED/outils_wled/commun/serveur.py:62). S'arrete au bout du flux ; delai ou coupure avales."""
    try:
        while restant > 0:
            morceau = rfile.read(min(restant, 65536))
            if not morceau:
                break
            restant -= len(morceau)
    except OSError:
        pass


class GestionBase(BaseHTTPRequestHandler):
    """Garde HTTP commune aux pages d'outils (annuaire, configurateur) : en-tetes anti-iframe, corps d'un POST lu
    avant le controle d'acces et vide s'il est refuse, en-tete X-Annuaire et Origin exiges."""
    timeout = 30

    def log_message(self, *args):  # pas de journal des requetes : le jeton passe dans l'adresse
        pass

    def repondre(self, code: int, donnees, type_='application/json; charset=utf-8'):
        corps = donnees if isinstance(donnees, bytes) else json.dumps(donnees, ensure_ascii=False).encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', type_)
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Frame-Options', 'DENY')  # pas de page dans une iframe d'un autre site (clic leurre)
        self.send_header('Content-Security-Policy', "frame-ancestors 'none'")
        self.send_header('Content-Length', str(len(corps)))
        self.end_headers()
        self.wfile.write(corps)

    def lire_post(self, acces: Acces, taille_max: int) -> dict | None:
        """Objet JSON du corps ; None si la reponse (400, 403, 413) est deja envoyee."""
        n = self.headers.get('Content-Length', '0')
        n = (int(n) if len(n) <= 9 else VIDAGE_MAX + 1) if n.isdigit() and n.isascii() else -1
        if n < 0 or n > taille_max:  # avant le controle d'acces : un 403 aussi doit trouver le corps vide
            self.close_connection = True
            self.repondre(400 if n < 0 else 413, {'erreur': 'corps refuse'})
            jette(self.rfile, n if 0 < n <= VIDAGE_MAX else 0)
            return None
        corps = self.rfile.read(n)  # taille_max au plus, lu avant le controle pour la meme raison
        if not acces.controle(self):
            return None
        if self.headers.get('X-Annuaire') != '1' or not acces.origine_autorisee(self):
            self.repondre(403, {'erreur': 'origine ou en-tete X-Annuaire refuses'})
            return None
        try:
            d = json.loads(corps or b'{}')
        except (ValueError, RecursionError):  # [[[[... tres imbrique : RecursionError, pas une ValueError
            d = None
        if not isinstance(d, dict):
            self.repondre(400, {'erreur': 'objet JSON attendu'})
            return None
        return d


class _Serveur(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = False

    def server_bind(self):
        # Windows : adresse exclusive, sans quoi un programme lie a 127.0.0.1:port n'empeche pas le bind sur 0.0.0.0
        exclusive = getattr(socket, 'SO_EXCLUSIVEADDRUSE', None)
        if exclusive is not None:
            self.socket.setsockopt(socket.SOL_SOCKET, exclusive, 1)
        super().server_bind()

    def fermer(self) -> None:
        """Arrete les outils a page lances d'ici (leur job les tuerait aussi a la sortie de l'annuaire)."""
        for l in self.lanceurs.values():
            l.fermer()


def cree(port: int, lanceur: Lanceur, acces: Acces, racine: Path = DEPOT, outils: list | None = None) -> _Serveur:
    """Serveur lie a (acces.hote, port) ; OSError si le port est pris, meme par un autre programme."""
    outils = registre.OUTILS_PAGE if outils is None else outils
    lanceurs = {o.id: Lanceur(dossier_donnees(), nom=o.id) for o in outils}

    def outil_demande(d: dict):
        o = next((o for o in outils if isinstance(d.get('id'), str) and o.id == d['id']), None)
        if o is None:
            raise ValueError(f'outil inconnu : {d.get("id")!r}')
        return o

    def etat_outils(local: bool) -> list:
        return presence.etat_outils(presence.dossier_presence(dossier_donnees()), outils, lanceurs, local)

    class Gestion(GestionBase):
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
            if chemin == '/outils':
                return self.repondre(200, etat_outils(ac.est_local(self.client_address)))
            if chemin == '/etat':
                liens = acces.liens_reseau() if ac.est_local(self.client_address) else []
                return self.repondre(200, {'annuaire': 'espresense', **lanceur.etat(), 'liens_reseau': liens})
            self.repondre(404, {'erreur': 'introuvable'})

        def do_POST(self):
            d = self.lire_post(acces, TAILLE_MAX)
            if d is None:
                return
            try:
                chemin = urlsplit(self.path).path
                if chemin == '/lance':
                    cmd = registre.commande(racine, d.get('env'), d.get('action'), d.get('option', False))
                    lanceur.lance(cmd, registre.journal(racine, d['env'], d['action'], d.get('option', False)))
                elif chemin == '/repond':
                    if not isinstance(d.get('oui'), bool):
                        raise ValueError('oui : true ou false attendu')
                    lanceur.repond(d['oui'])
                elif chemin == '/arrete':
                    lanceur.arrete()
                elif chemin == '/outil/lance':
                    o = outil_demande(d)
                    if next(e for e in etat_outils(True) if e['id'] == o.id)['etat'] == 'marche':
                        raise Occupe(f'{o.nom} est deja en marche')
                    lanceurs[o.id].lance(registre.commande_outil(o))
                elif chemin == '/outil/arrete':
                    o = outil_demande(d)
                    if not lanceurs[o.id].etat()['en_cours']:
                        raise Occupe(f'{o.nom} n a pas ete lance par l annuaire : l arreter la ou il tourne')
                    lanceurs[o.id].arrete()
                else:
                    return self.repondre(404, {'erreur': 'introuvable'})
            except Occupe as e:
                return self.repondre(409, {'erreur': str(e)})
            except ValueError as e:  # json.JSONDecodeError en derive
                return self.repondre(400, {'erreur': str(e)})
            except OSError as e:  # Popen ou console impossible : une reponse plutot qu'une connexion coupee
                return self.repondre(500, {'erreur': f'commande non lancee : {e}'})
            self.repondre(200, {'ok': True})

    srv = _Serveur((acces.hote, port), Gestion)
    srv.lanceurs = lanceurs
    return srv


def est_annuaire(port: int) -> bool:
    try:
        with SANS_PROXY.open(f'http://127.0.0.1:{port}/etat', timeout=2) as r:
            return json.load(r).get('annuaire') == 'espresense'
    except (OSError, ValueError, AttributeError):
        return False


def port_valide(texte: str) -> int:
    if not texte.isdigit() or not 1024 <= int(texte) <= 65535:
        raise argparse.ArgumentTypeError(f'port entre 1024 et 65535 attendu : {texte!r}')
    return int(texte)


def main(argv: list | None = None) -> int:
    p = argparse.ArgumentParser(description='Annuaire des outils ESPresense (guide : outils_docs/guides_outils/annuaire.md)')
    p.add_argument('--port', type=port_valide, default=PORT)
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
        srv.fermer()
        srv.server_close()
    return 0
