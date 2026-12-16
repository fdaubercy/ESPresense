"""Bancs du bouton « Serveur syslog » : lance le script du depot Tasmota voisin (remplace ici par un faux)."""
import contextlib, io, json, os, socket, sys, tempfile, unittest, urllib.request
from pathlib import Path
from unittest import mock

from outils_espresense.annuaire import presence, registre
from outils_espresense.syslog import recepteur

# Faux serveur syslog : note ses options, sert une page, s'arrete apres une requete sur /fin.
FAUX = '''
import sys, pathlib
from http.server import BaseHTTPRequestHandler, HTTPServer
pathlib.Path(__file__).with_name('options.txt').write_text(' '.join(sys.argv[1:]))
class G(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        self.send_response(200); self.send_header('Content-Length', '0'); self.end_headers()
        self.server.fin = self.path == '/fin'
s = HTTPServer(('127.0.0.1', int(sys.argv[sys.argv.index('--http') + 1])), G)
s.fin = False
while not s.fin: s.handle_request()
'''


def port_libre():
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        return s.getsockname()[1]


class TestRecepteur(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dossier = Path(tmp.name)
        p = mock.patch.dict(os.environ, {'OUTILS_ESPRESENSE_DOSSIER': tmp.name})
        p.start()
        self.addCleanup(p.stop)
        self.script = self.dossier / 'faux_syslog.py'
        self.port = port_libre()

    def lancer(self):
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            code = recepteur.main(['--port', str(self.port)], self.script)
        return code, sortie.getvalue()

    def fiches(self):
        return [json.loads(f.read_text(encoding='utf-8')) for f in presence.dossier_presence(self.dossier).glob('*.json')]

    def test_lance_et_depose_sa_fiche(self):
        self.script.write_text(FAUX, encoding='utf-8')
        vues, vrai = [], presence.ecrire_fiche

        def ecrire(*a):  # la fiche n'est deposee qu'une fois la page ouverte ; puis fin du faux serveur
            vrai(*a)
            vues.extend(self.fiches())
            urllib.request.urlopen(f'http://127.0.0.1:{self.port}/fin', timeout=5).close()
        with mock.patch.object(recepteur.presence, 'ecrire_fiche', ecrire):
            code, _ = self.lancer()
        self.assertEqual(code, 0)
        self.assertEqual([(f['nom'], f['port'], f['pid']) for f in vues], [(recepteur.NOM, self.port, os.getpid())])
        options = (self.dossier / 'options.txt').read_text().split()
        self.assertEqual(options, ['--http', str(self.port), '--journal', '--local', '--sans-navigateur'])

    def test_echec_du_script(self):
        self.script.write_text('import sys; sys.exit(3)', encoding='utf-8')
        self.assertEqual(self.lancer()[0], 3)
        self.assertEqual(self.fiches(), [])

    def test_deja_lance_ailleurs(self):
        self.script.write_text(FAUX, encoding='utf-8')
        with socket.socket() as s:
            s.bind(('127.0.0.1', self.port))
            s.listen()
            code, sortie = self.lancer()
        self.assertEqual(code, 0)
        self.assertIn(f'Port {self.port} deja pris', sortie)  # peut-etre par un autre programme
        self.assertFalse((self.dossier / 'options.txt').exists())

    def test_depot_tasmota_absent(self):
        code, sortie = self.lancer()
        self.assertEqual(code, 1)
        self.assertIn('Tasmota', sortie)

    def test_port_syslog(self):
        config = self.dossier / 'user_config_override.h'
        self.assertEqual(recepteur.port_syslog(config), 514)  # depot Tasmota absent
        for texte, port in (('  #define SYS_LOG_PORT    1514   // defaut 514\n#define SYS_LOG_PORT 2\n', 1514),
                            ('#define SYS_LOG_PORT "1515"\n', 1515), ('// #define SYS_LOG_PORT 1516\n', 514),
                            ('#define SYS_LOG_PORT 70000\n', 514), ('#define SYS_LOG_HOST "x"\n', 514)):
            config.write_bytes(b'// \xe9 hors UTF-8\n' + texte.encode())
            self.assertEqual(recepteur.port_syslog(config), port, texte)

    def test_nom_lie(self):
        o = next(o for o in registre.OUTILS_PAGE if o.id == 'serveur-syslog')
        self.assertEqual((o.nom, o.port, o.module),
                         (recepteur.NOM, recepteur.PORT, 'outils_espresense.syslog.recepteur'))


if __name__ == '__main__':
    unittest.main()
