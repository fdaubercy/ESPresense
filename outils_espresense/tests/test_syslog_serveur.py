"""Bancs de la commande du relais syslog (port 8640) : page d'etat, garde HTTP, adresses, console muette."""
import contextlib, functools, http.client, io, os, shutil, socket, tempfile, threading, time, unittest
from pathlib import Path
from unittest import mock

from outils_espresense.annuaire import registre
from outils_espresense.syslog import serveur
from outils_espresense.syslog.relais import Relais
from outils_espresense.tests.faux_journal import FauxJournal

RACINE = Path(__file__).resolve().parents[2]
CUISINE = 'esp32s3-rdc-cuisine'
IP = '192.168.100.200'


def port_libre():
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        return s.getsockname()[1]


def requete(port, chemin='/', **entetes):
    c = http.client.HTTPConnection('127.0.0.1', port, timeout=10)
    entetes.setdefault('Host', f'127.0.0.1:{port}')
    c.request('GET', chemin, headers=entetes)
    r = c.getresponse()
    rendu = r.status, r.read().decode('utf-8'), r.getheader('Content-Type')
    c.close()
    return rendu


class FauxRelais:
    def __init__(self, **etat):
        self._etat = {'env': CUISINE, 'etat': 'connecte', 'lignes': 12, 'derniere': '10:00:00', 'recepteur': True, **etat}

    def etat(self):
        return self._etat


class TestPage(unittest.TestCase):
    def servir(self, *relais):
        port = port_libre()
        srv = serveur.cree(port, list(relais))
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        self.addCleanup(srv.server_close)
        self.addCleanup(srv.shutdown)
        return port

    def test_etat(self):
        code, texte, type_ = requete(self.servir(
            FauxRelais(), FauxRelais(env='esp32-cave-atelier', etat='injoignable', lignes=0, derniere=None)))
        self.assertEqual((code, type_), (200, 'text/plain; charset=utf-8'))
        [cuisine] = [l for l in texte.splitlines() if CUISINE in l]
        [cave] = [l for l in texte.splitlines() if 'esp32-cave-atelier' in l]
        for mot in ('connecte', '12', '10:00:00'):
            self.assertIn(mot, cuisine)
        self.assertIn('injoignable', cave)
        self.assertNotIn('absent', texte)

    def test_recepteur_absent(self):
        texte = requete(self.servir(FauxRelais(recepteur=False)))[1]
        self.assertIn('Serveur syslog absent', texte)
        self.assertIn('annuaire', texte)
        self.assertIn('dernier envoi', texte)  # l'etat date de la derniere ligne : le serveur a pu revenir depuis

    def test_recepteur_absent_module_parti(self):
        texte = requete(self.servir(FauxRelais(), FauxRelais(etat='injoignable', recepteur=False)))[1]
        self.assertNotIn('absent', texte)

    def test_aucun_module(self):
        self.assertIn('Aucun module', requete(self.servir())[1])

    def test_garde_http(self):
        port = self.servir(FauxRelais())
        self.assertEqual(requete(port, Host=f'attaquant.example:{port}')[0], 403)
        self.assertEqual(requete(port, Origin='http://attaquant.example')[0], 403)
        self.assertEqual(requete(port, '/inconnu')[0], 404)

    def test_nom_lie(self):
        o = next(o for o in registre.OUTILS_PAGE if o.id == 'syslog')
        self.assertEqual((o.nom, o.port, o.module), (serveur.NOM, serveur.PORT, 'outils_espresense.syslog'))


class TestDepot(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.racine = Path(self.tmp.name)
        dossier = self.racine / 'modules' / 'rdc' / 'cuisine'
        dossier.mkdir(parents=True)
        self.cenv = dossier / f'{CUISINE}.cenv'
        shutil.copy(RACINE / 'modules' / 'rdc' / 'cuisine' / f'{CUISINE}.cenv', self.cenv)
        self.ini = self.racine / 'valeurs.ini'
        self.ecrire_ip(IP)

    def ecrire_ip(self, ip):
        self.ini.write_text(f'[valeurs]\nadresse_{CUISINE} = {ip}\n', encoding='utf-8')

    def test_adresse_de(self):
        self.assertEqual(serveur.adresse_de(CUISINE, self.racine, self.ini), IP)

    def test_adresse_vide_ou_depot_verrouille(self):
        self.ini.write_bytes(b'\x00GITCRYPT\x00\x8f\xd3\xff\x10\xc0\xaf' * 8)
        self.assertRaises(KeyError, serveur.adresse_de, CUISINE, self.racine, self.ini)
        self.ecrire_ip(IP)
        lignes = self.cenv.read_text(encoding='utf-8').splitlines()
        self.cenv.write_text('\n'.join('adresse =' if l.startswith('adresse') else l for l in lignes), encoding='utf-8')
        self.assertRaises(KeyError, serveur.adresse_de, CUISINE, self.racine, self.ini)

    def lancer_main(self, port, faux, udp):
        relais = functools.partial(Relais, port=faux.port, attente=0.2)
        sortie = io.StringIO()
        with mock.patch.multiple(serveur, DEPOT=self.racine, INI=self.ini, Relais=relais,
                                 port_syslog=lambda: udp.getsockname()[1]), \
                mock.patch.dict(os.environ, {'OUTILS_ESPRESENSE_DOSSIER': self.tmp.name}), \
                contextlib.redirect_stdout(sortie), contextlib.redirect_stderr(sortie):
            yield sortie
            self.code = serveur.main(['--port', str(port)])

    def test_console_muette(self):
        self.ecrire_ip('127.0.0.1')
        faux, port = FauxJournal(), port_libre()
        self.addCleanup(faux.fermer)
        serveurs, vrai = [], serveur.cree
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as udp:
            udp.bind(('127.0.0.1', 0))
            udp.settimeout(5)

            def scenario():
                fin = time.monotonic() + 5
                while not faux.connexions and time.monotonic() < fin:
                    time.sleep(0.01)
                faux.ecrire(b'12 New | telephone-de-test\n')
                try:
                    self.recu = udp.recv(2000)
                    self.page = requete(port)[1]
                finally:
                    serveurs[0].shutdown()

            def cree(*a):
                serveurs.append(vrai(*a))
                return serveurs[0]
            with mock.patch.object(serveur, 'cree', cree):
                fil = threading.Thread(target=scenario)
                fil.start()
                for sortie in self.lancer_main(port, faux, udp):
                    pass
                fil.join()
        self.assertEqual(self.code, 0)
        self.assertIn(b'telephone-de-test', self.recu)
        for texte in (self.page, sortie.getvalue().replace(f'http://127.0.0.1:{port}/', '')):
            self.assertIn(CUISINE, texte)
            self.assertNotIn('telephone-de-test', texte)
            self.assertNotIn('127.0.0.1', texte.replace('http://127.0.0.1:7200/', ''))

    def test_un_fil_par_module(self):
        lances, vrai = [], serveur.cree
        tous = threading.Event()

        class Espion:
            def __init__(self, env, adresse, recepteur):
                self.env = env

            def boucler(self, arret):
                lances.append(self.env)
                if len(lances) == 2:
                    tous.set()
                arret.wait(10)  # un module bloque ne retient pas les autres

        def cree(*a):
            srv = vrai(*a)
            threading.Thread(target=lambda: (tous.wait(5), srv.shutdown()), daemon=True).start()
            return srv
        with mock.patch.multiple(serveur, DEPOT=self.racine, INI=self.ini, Relais=Espion, cree=cree), \
                mock.patch.object(serveur.registre, 'modules', lambda r: [{'env': 'a'}, {'env': 'b'}]), \
                mock.patch.dict(os.environ, {'OUTILS_ESPRESENSE_DOSSIER': self.tmp.name}), \
                contextlib.redirect_stdout(io.StringIO()):
            serveur.main(['--port', str(port_libre())])
        self.assertEqual(sorted(lances), ['a', 'b'])

    def test_port_pris(self):
        self.ecrire_ip('127.0.0.1')
        faux = FauxJournal()
        self.addCleanup(faux.fermer)
        with socket.socket() as occupe, socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as udp:
            occupe.bind(('127.0.0.1', 0))
            occupe.listen()
            udp.bind(('127.0.0.1', 0))
            for sortie in self.lancer_main(occupe.getsockname()[1], faux, udp):
                pass
        time.sleep(0.3)
        self.assertEqual((self.code, faux.connexions), (1, 0))
        self.assertIn('deja pris', sortie.getvalue())


if __name__ == '__main__':
    unittest.main()
