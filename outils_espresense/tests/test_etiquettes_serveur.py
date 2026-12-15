"""Bancs du serveur des etiquettes QR (port 8630) : routes, bornes, garde HTTP, rien d'ecrit, rien d'imprime.

Depot temporaire bati sur le vrai .cenv de la cuisine ; faux /json et sortie arp injectes (IP et MAC factices).
"""
import contextlib, hashlib, http.client, io, json, shutil, socket, tempfile, threading, unittest
from pathlib import Path

from outils_espresense.annuaire import registre
from outils_espresense.commun.module_http import ModuleInjoignable
from outils_espresense.etiquettes import serveur

RACINE = Path(__file__).resolve().parents[2]
CUISINE = 'esp32s3-rdc-cuisine'
IP, MAC = '192.168.100.200', 'AA:BB:CC:DD:EE:FF'
INI = f'[valeurs]\nadresse_{CUISINE} = {IP}\nmqtt_pass = valeur-tres-secrete\n'
ARP = f'  {IP}       aa-bb-cc-dd-ee-ff     dynamique\r\n'


def port_libre():
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        return s.getsockname()[1]


def json_module(ip):
    if ip != IP:
        raise ModuleInjoignable(f'{ip} injoignable')
    return {'room': 'Cuisine', 'board': 'esp32s3', 'firm': CUISINE}


class TestServeur(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.racine = Path(self.tmp.name)
        cuisine = self.racine / 'modules' / 'rdc' / 'cuisine'
        cuisine.mkdir(parents=True)
        shutil.copy(RACINE / 'modules' / 'rdc' / 'cuisine' / f'{CUISINE}.cenv', cuisine)
        self.ini = self.racine / 'valeurs.ini'
        self.ini.write_text(INI, encoding='utf-8')
        self.port = port_libre()
        self.srv = serveur.cree(self.port, self.racine, self.ini, json_module, lambda ip: ARP)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    def tearDown(self):
        self.srv.shutdown()
        self.srv.server_close()
        self.tmp.cleanup()

    def requete(self, chemin, **entetes):
        c = http.client.HTTPConnection('127.0.0.1', self.port, timeout=10)
        entetes.setdefault('Host', f'127.0.0.1:{self.port}')
        c.request('GET', chemin, headers=entetes)
        r = c.getresponse()
        rendu = r.status, r.read(), dict(r.getheaders())
        c.close()
        return rendu

    def json(self, chemin, **entetes):
        code, brut, _ = self.requete(chemin, **entetes)
        return code, json.loads(brut)

    def test_page_sans_iframe(self):
        code, corps, entetes = self.requete('/')
        self.assertEqual(code, 200)
        self.assertIn(b'<html', corps)
        self.assertEqual(entetes['X-Frame-Options'], 'DENY')

    def test_modules(self):
        self.assertEqual(self.json('/modules'), (200, [{'env': CUISINE, 'etage': 'rdc', 'local': 'cuisine'}]))

    def test_etiquette(self):
        code, e = self.json(f'/etiquette?env={CUISINE}')
        self.assertEqual(code, 200)
        self.assertEqual(e['lignes'], [['Module', CUISINE], ['Piece', 'Cuisine'], ['IP', IP], ['MAC', MAC]])
        self.assertEqual(len(e['manque']), 1)  # version : binaire sans FW_VERSION

    def test_depot_verrouille(self):
        self.ini.write_bytes(b'\x00GITCRYPT\x00\x8f\xd3\xff\x10\xc0\xaf' * 8)  # vrai fichier chiffre : binaire
        code, e = self.json(f'/etiquette?env={CUISINE}')
        self.assertEqual(code, 200)
        self.assertEqual(e['lignes'], [['Module', CUISINE], ['Piece', 'Cuisine']])

    def test_env_inconnu(self):
        self.assertEqual(self.json('/etiquette?env=esp32-rdc-salon')[0], 404)
        self.assertEqual(self.json('/etiquette?env=../x')[0], 400)
        self.assertEqual(self.json('/etiquette')[0], 400)

    def test_verdict(self):
        code, v = self.json('/verdict?octets=115&mm=25')
        self.assertEqual((code, v['version'], v['modules'], v['niveau']), (200, 7, 45, 'lisible'))

    def test_verdict_bornes(self):
        for q in ('octets=0&mm=25', 'octets=3001&mm=25', 'octets=115&mm=5', 'octets=115&mm=101', 'octets=115&mm=abc',
                  'octets=1.5&mm=25', 'mm=25', 'octets=115&mm=nan'):
            self.assertEqual(self.json(f'/verdict?{q}')[0], 400, q)

    def test_qr_js(self):
        code, corps, entetes = self.requete('/qr.js')
        self.assertEqual(code, 200)
        self.assertIn('javascript', entetes['Content-Type'])
        self.assertEqual(hashlib.sha256(corps.replace(b'\r\n', b'\n')).hexdigest(),
                         '429de523c7563fc0647e618f5a8ea567d5a16412a13ef5d6a082b4502f5a54f9')

    def test_host_reseau_403(self):
        self.assertEqual(self.requete(f'/etiquette?env={CUISINE}', Host=f'attaquant.example:{self.port}')[0], 403)

    def test_autre_origine_403(self):
        self.assertEqual(self.requete(f'/etiquette?env={CUISINE}', Origin='http://attaquant.example')[0], 403)

    def test_rien_ecrit_rien_imprime(self):
        avant = {p: p.read_bytes() for p in self.racine.rglob('*') if p.is_file()}
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie), contextlib.redirect_stderr(sortie):
            for chemin in ('/', '/modules', f'/etiquette?env={CUISINE}', '/verdict?octets=115&mm=25', '/inconnu'):
                self.requete(chemin)
        self.assertEqual({p: p.read_bytes() for p in self.racine.rglob('*') if p.is_file()}, avant)
        self.assertNotIn(IP, sortie.getvalue())
        self.assertNotIn('AA:BB', sortie.getvalue())

    def test_nom_lie(self):
        o = next(o for o in registre.OUTILS_PAGE if o.id == 'etiquettes')
        self.assertEqual((o.nom, o.port, o.module), (serveur.NOM, serveur.PORT, 'outils_espresense.etiquettes'))


if __name__ == '__main__':
    unittest.main()
