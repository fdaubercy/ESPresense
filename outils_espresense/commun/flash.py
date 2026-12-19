"""Flash d'un module : par cable (premier passage) ou par URL servie depuis le PC (reglage `update` du firmware)."""
import http.client, os, re, socket, struct, subprocess, threading, time, urllib.error, urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from .cenv import Cenv
from .idf import DEPOT, amont, commande_module, environnement_idf, idf_py, python_idf, sans_msys, table_de
from .module_http import DELAI, ModuleInjoignable, ecrire, lire_modele
from .partitions import MO, fin
from .secrets import PREFIXE, ecrire_valeur

ATTENTE = 120  # secondes : telechargement, ecriture et redemarrage du module
PAUSE = 3  # secondes entre deux lectures de la version
SECONDES_JOURNAL = 20
DELAI_CLIENT = 30  # secondes par lecture ou envoi du serveur 8266 (l'ESP ecrit sa flash en telechargeant)


def ip_dans_journal(texte: str) -> str | None:
    """IP du module dans son journal de demarrage (main/main.cpp : "IP address:   <ip>")."""
    m = re.search(r'IP address:\s+(\d{1,3}(?:\.\d{1,3}){3})', texte)
    return m.group(1) if m else None


def ecrire_adresse(chemin: Path, env: str, ip: str, ini: Path = DEPOT / 'secrets' / 'valeurs.ini') -> None:
    """Range l'IP dans secrets/valeurs.ini (adresse_<env>) et fait pointer `adresse` du .cenv dessus (depot public)."""
    nom = f'adresse_{env}'
    ecrire_valeur(ini, nom, ip)
    texte = chemin.read_text(encoding='utf-8')
    nouveau, n = re.subn(r'^(adresse\s*=)[^;\n]*', rf'\g<1> {PREFIXE}{nom} ', texte, count=1, flags=re.M)
    if not n:
        raise ValueError(f'{chemin.name} : ligne adresse absente')
    chemin.write_text(nouveau, encoding='utf-8')


def ip_du_pc(adresse_module: str) -> str:
    """IP de l'interface du PC qui mene au module (aucun paquet envoye : UDP connect ne fait que choisir la route)."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.connect((adresse_module.rsplit(':', 1)[0], 80))
        return s.getsockname()[0]


def annoncer_url(adresse: str, env: str, port_http: int) -> str:
    """Ecrit update=http://<ip du PC>:<port>/<env>.bin sur le module."""
    url = f'http://{ip_du_pc(adresse)}:{port_http}/{env}.bin'
    # `update` est sur la page main (Updater::ConnectToWifi avant markExtra, main.cpp:225-228) ; vide, le GET l'omet
    ecrire(adresse, 'main', {'update': url})
    return url


class ServeurUnique:
    """Sert un seul fichier, sur toutes les interfaces, et s'arrete apres le premier GET reussi. `commence`, `fini`
    et `envoye` disent ou en est le telechargement."""

    def __init__(self, binaire: Path, port: int, nom: str):
        donnees = binaire.read_bytes()
        self.servi, self.commence, self.fini = threading.Event(), threading.Event(), threading.Event()
        self.envoye, self.total = 0, len(donnees)
        servi, suivi = self.servi, self

        class Gestion(BaseHTTPRequestHandler):
            timeout = DELAI_CLIENT  # serveur mono-thread : un client muet ne bloque le service que ce temps-la

            def log_message(self, format, *args):
                pass

            def do_GET(self):
                if self.path != f'/{nom}':
                    self.send_error(404)
                    return
                suivi.commence.set()
                try:
                    self.send_response(200)
                    self.send_header('Content-Type', 'application/octet-stream')
                    self.send_header('Content-Length', str(len(donnees)))
                    self.end_headers()
                    for i in range(0, len(donnees), 65536):  # delai par envoi : par morceaux, pas sur tout le binaire
                        self.wfile.write(donnees[i:i + 65536])
                        suivi.envoye = min(i + 65536, len(donnees))
                    servi.set()
                    threading.Thread(target=self.server.shutdown, daemon=True).start()
                except OSError:  # module coupe ou muet plus de DELAI_CLIENT s : flasher_url le dit avec le pourcentage
                    pass
                finally:
                    suivi.fini.set()

        try:
            self.httpd = HTTPServer(('', port), Gestion)
        except OSError as e:  # WinError 10013/10048 : ne nomme pas le port
            raise RuntimeError(f'port {port} deja pris sur le PC (autre mise a jour en cours ?) : {e}') from None
        self.port = self.httpd.server_address[1]
        self.fil = threading.Thread(target=self._tourner, daemon=True)
        self.fil.start()

    def _tourner(self):
        self.httpd.serve_forever()
        self.httpd.server_close()

    def arreter(self):
        if self.fil.is_alive():
            self.httpd.shutdown()
        self.fil.join()


def redemarrer(adresse: str) -> None:
    # /restart repond en texte ("Restarting..."), pas en JSON : hors de module_http._requete
    try:
        urllib.request.urlopen(urllib.request.Request(f'http://{adresse}/restart', data=b'', method='POST'),
                               timeout=DELAI).read()
    except urllib.error.URLError as e:  # connexion refusee ou sans reponse : la requete n'est pas arrivee
        raise ModuleInjoignable(f'{adresse} injoignable ({getattr(e, "reason", e)})') from None
    except (ConnectionError, TimeoutError, http.client.IncompleteRead):
        # requete envoyee (urllib n'enveloppe pas les erreurs de getresponse) : le module a redemarre avant de finir
        # sa reponse (esp_restart, HttpWebServer.cpp:294), connexion coupee ou laissee sans reponse
        pass
    except OSError as e:
        raise ModuleInjoignable(f'{adresse} injoignable ({e})') from None


def flasher_url(cenv: Cenv, binaire: Path, port_http: int = 8266) -> str:
    """Mise a jour par le reseau ; rend la version relue sur le module redemarre."""
    serveur = ServeurUnique(binaire, port_http, f'{cenv.env}.bin')
    try:
        annoncer_url(cenv.adresse, cenv.env, port_http)
        redemarrer(cenv.adresse)
        if not serveur.commence.wait(ATTENTE):
            raise RuntimeError(f'{cenv.env} n a pas demande le binaire en {ATTENTE} s (pare-feu sur {port_http} ?)')
        serveur.fini.wait()  # borne : un envoi bloque plus de DELAI_CLIENT s coupe la connexion
        if not serveur.servi.is_set():
            raise RuntimeError(f'{cenv.env} : telechargement coupe a {100 * serveur.envoye // serveur.total} % '
                               f'(Wi-Fi lent ou coupe ? essayer flash --cable)')
    finally:
        serveur.arreter()
    # le serveur web demarre avant le telechargement (main.cpp:340 et 609) : l'ancien firmware repond encore jusqu'au
    # redemarrage, donc attendre la version du binaire au lieu de croire la premiere reponse
    servi, relue, fin = binaire.read_bytes(), None, time.monotonic() + ATTENTE
    while time.monotonic() < fin:
        try:
            relue = lire_modele(cenv.adresse).get('version', '')
            if f'ESPresense/{relue}\0'.encode() in servi:  # userAgent() de Updater.cpp
                return relue
        except ModuleInjoignable:
            relue = None
        time.sleep(PAUSE)
    if relue is None:
        raise ModuleInjoignable(f'{cenv.adresse} ne repond plus {ATTENTE} s apres la mise a jour')
    raise RuntimeError(f'mise a jour non appliquee : le module est encore en version {relue or "inconnue"}')


def _esptool(port: str, *args: str) -> str:
    """Lecture de la carte par esptool ; rend sa sortie."""
    idf = environnement_idf()
    r = subprocess.run([str(python_idf(idf)), '-m', 'esptool', '-p', port, *args], capture_output=True, text=True,
                       encoding='utf-8', errors='replace', env=sans_msys({**os.environ, **idf}))
    if r.returncode:
        derniere = (r.stdout.strip().splitlines() or ['esptool muet'])[-1]
        raise RuntimeError(f'carte illisible sur {port}, rien n est ecrit : {derniere}')
    return r.stdout


def taille_flash_reelle(port: str) -> int:
    """Octets de flash de la puce."""
    m = re.search(r'Detected flash size: (\d+)MB', _esptool(port, 'flash_id'))
    if not m:
        raise RuntimeError(f'taille de flash inconnue sur {port}, rien n est ecrit')
    return int(m.group(1)) * MO


def places_sur_la_carte(port: str, fichier: Path) -> dict:
    """{nom: (debut, taille)} de la table que la carte a en 0x8000 (entrees de 32 octets, marque AA 50)."""
    _esptool(port, 'read_flash', '0x8000', '0xC00', str(fichier))
    brut, places = fichier.read_bytes(), {}
    for i in range(0, len(brut) - 31, 32):
        marque, _, _, debut, taille, nom = struct.unpack_from('<2sBBII16s', brut, i)
        if marque != b'\xaaP':
            break
        places[nom.rstrip(b'\0').decode('ascii', 'replace')] = debut, taille
    return places


def verifier_flash(cenv: Cenv, effacer: bool) -> None:
    """Avant tout flash par cable. Table plus grande que la puce : ESP-IDF s'arrete au demarrage (startup_funcs.c:95),
    esptool ne fait qu'avertir. Sans effacement, spiffs ailleurs que sur la carte : le firmware la formate
    (Settings.cpp), reglages et Wi-Fi perdus."""
    table = table_de(cenv)
    if table is not None:
        reelle = taille_flash_reelle(cenv.port)
        if reelle < fin(table):
            raise RuntimeError(f'table de {fin(table) // MO} Mo pour une flash de {reelle // MO} Mo : rien n est ecrit')
    if effacer:
        return
    spiffs = (table or amont())[5]
    if places_sur_la_carte(cenv.port, DEPOT / 'build' / cenv.env / 'table_carte.bin').get('spiffs') != \
            (spiffs.debut, spiffs.taille):
        raise RuntimeError('spiffs n est pas a cette place sur la carte, ses reglages seraient perdus : rien n est '
                           'ecrit. Pour tout effacer : flash --premier, puis wifi et regle --mdp')


def flasher_cable(cenv: Cenv, effacer: bool) -> str | None:
    """Flash par le port serie (idf.py flash, effacement complet d'abord si demande), puis lit l'IP au demarrage."""
    if not cenv.port:
        raise ValueError(f'{cenv.env} : [module] port vide')
    (DEPOT / 'build' / cenv.env).mkdir(parents=True, exist_ok=True)
    verifier_flash(cenv, effacer)
    args, env_sup = commande_module(cenv)
    actions = ['erase-flash', 'flash'] if effacer else ['flash']
    dossier = DEPOT / 'build' / cenv.env
    idf_py([*args[:-1], '-p', cenv.port, *actions], env_sup, dossier / 'flash_outil.log')
    # tools/serial_log.py (amont) ouvre le port DTR et RTS bas : pas de reset a l'ouverture
    idf = environnement_idf()
    journal = subprocess.run([str(python_idf(idf)), str(DEPOT / 'tools' / 'serial_log.py'), cenv.port,
                              str(SECONDES_JOURNAL)], capture_output=True, text=True, encoding='utf-8',
                             errors='replace', env=sans_msys({**os.environ, **idf, 'PYTHONIOENCODING': 'utf-8'})).stdout
    (dossier / 'serie_outil.log').write_text(journal, encoding='utf-8')
    ip = ip_dans_journal(journal)
    if ip:
        ecrire_adresse(cenv.chemin, cenv.env, ip)
        cenv.adresse = ip
    return ip
