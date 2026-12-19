"""Faux module ESPresense pour les bancs : memes routes et memes formats que main/Settings.cpp et main/HttpWebServer.cpp."""
import json, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qsl, urlsplit


class FauxModule:
    def __init__(self, pages=None, modele=None):
        self.pages = pages or {'main': {'room': 'Cuisine', 'wifi-ssid': 'reseau-de-test', 'mqtt_host': 'broker-test.lan',
                                        'mqtt_user': '***###***', 'mqtt_pass': '***###***', 'auto_update': True,
                                        'update': ''},
                               'extras': {'ref_rssi': -65, 'known_irks': 'irk-de-test-0123456789abcdef'},
                               'hardware': {'led_1_pin': -1,
                                            'leds': [{'type': 'pwm', 'pin': 2, 'count': 1, 'control': 'status'}]}}
        self.modele = modele if modele is not None else {'chip': 'esp32s3', 'settings': {}}
        self.requetes = []  # (methode, chemin avec requete, corps)
        # /restart et POST reel de /json/template qui change : 'repond', 'coupe' (connexion fermee) ou 'muet' (ouverte)
        self.redemarrage = 'repond'
        self.libere = threading.Event()
        faux = self

        class Gestion(BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def repondre(self, code, objet):
                corps = json.dumps(objet).encode()
                self.send_response(code)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Content-Length', str(len(corps)))
                self.end_headers()
                self.wfile.write(corps)

            def do_GET(self):
                faux.requetes.append(('GET', self.path, b''))
                chemin = urlsplit(self.path).path
                if chemin == '/json/template':
                    return self.repondre(200, faux.modele)
                page = chemin[len('/wifi/'):] if chemin.startswith('/wifi/') else None
                if page in faux.pages:  # comme Settings.cpp:83 et :269 : une valeur vide est omise
                    valeurs = {k: v for k, v in faux.pages[page].items() if v != ''}
                    return self.repondre(200, {'values': valeurs, 'defaults': {}})
                self.repondre(404, {'error': 'not found'})

            def do_POST(self):
                corps = self.rfile.read(int(self.headers.get('Content-Length', 0)))
                faux.requetes.append(('POST', self.path, corps))
                u = urlsplit(self.path)
                if u.path == '/json/template':
                    modele = json.loads(corps)
                    envoye = modele.get('settings', {})
                    tous = {k: v for p in faux.pages.values() for k, v in p.items()}
                    broches = any(k.endswith('_pin') or 'pin' in json.dumps(v) for k, v in envoye.items())
                    if broches and modele.get('chip') != faux.modele.get('chip'):  # SettingsTemplate.h:8-12
                        return self.repondre(400, {'error': 'missing "chip" (required when a template sets pins)'})
                    for k, v in envoye.items():  # comme settingFromJson (SettingsTemplate.h:123) : types verifies, meme en ?dry
                        ref = tous.get(k)
                        if isinstance(ref, bool) and not isinstance(v, bool):
                            return self.repondre(400, {'error': f'{k}: expected true or false'})
                        if isinstance(ref, (list, dict)) and not isinstance(v, (list, dict)):
                            return self.repondre(400, {'error': f'{k}: expected an array or object'})
                        if isinstance(ref, (int, float)) and not isinstance(ref, bool) and not (
                                isinstance(v, (int, float)) and not isinstance(v, bool)):
                            return self.repondre(400, {'error': f'{k}: expected a number'})
                    changes = [{'key': k, 'from': tous.get(k), 'to': v} for k, v in envoye.items() if tous.get(k) != v]
                    if changes and u.query != 'dry' and faux.redemarrage != 'repond':  # esp_restart avant la reponse
                        if faux.redemarrage == 'muet':
                            faux.libere.wait()
                        return
                    return self.repondre(200, {'restart': bool(changes) and u.query != 'dry', 'changes': changes})
                if u.path == '/restart':  # le vrai repond "Restarting..." en texte puis redemarre (esp_restart)
                    if faux.redemarrage == 'muet':  # esp_restart sans FIN ni RST : le client attend son delai
                        faux.libere.wait()
                    if faux.redemarrage != 'repond':  # redemarre avant d'avoir envoye la reponse
                        return
                    self.send_response(200)
                    self.send_header('Content-Type', 'text/plain')
                    self.end_headers()
                    self.wfile.write(b'Restarting...')
                    return
                page = u.path[len('/wifi/'):]
                faux.pages.setdefault(page, {}).update(dict(parse_qsl(corps.decode())))
                self.repondre(200, {'ok': True})

        self.serveur = ThreadingHTTPServer(('127.0.0.1', 0), Gestion)
        self.adresse = f'127.0.0.1:{self.serveur.server_address[1]}'
        threading.Thread(target=self.serveur.serve_forever, daemon=True).start()

    def arreter(self):
        self.libere.set()
        self.serveur.shutdown()
        self.serveur.server_close()
