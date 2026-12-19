import os, socket, struct, sys, tempfile, unittest, urllib.error, urllib.request
from pathlib import Path
from unittest import mock

from outils_espresense.commun import flash
from outils_espresense.commun.cenv import Cenv
from outils_espresense.commun.flash import (ServeurUnique, annoncer_url, ecrire_adresse, flasher_cable, ip_dans_journal,
                                            redemarrer)
from outils_espresense.commun.idf import DEPOT
from outils_espresense.commun.module_http import ModuleInjoignable
from outils_espresense.commun.partitions import composer, lire_csv, texte_csv
from outils_espresense.tests.faux_module import FauxModule

# Format de main/main.cpp:293-294 (Log.print("IP address:   ") puis l'IP) ; a remplacer par une ligne d'un vrai
# journal serie au premier flash de la cuisine.
JOURNAL = 'Version:      v4.0.0\nWiFi BSSID:   aa:bb:cc:dd:ee:ff (channel=6 rssi=-60)\nIP address:   10.0.0.42\r\n' \
          'DNS address:  10.0.0.1\n'


class TestFlash(unittest.TestCase):
    def test_url_annoncee(self):
        m = FauxModule(pages={'main': {'room': 'Cuisine', 'update': ''}, 'extras': {}, 'hardware': {}})
        try:
            url = annoncer_url(m.adresse, 'esp32s3-rdc-cuisine', 8266)
        finally:
            m.arreter()
        # module en 127.0.0.1 : l'IP du PC vue du module est 127.0.0.1
        self.assertEqual(url, 'http://127.0.0.1:8266/esp32s3-rdc-cuisine.bin')
        self.assertEqual(m.pages['main']['update'], url)

    def test_serveur_rend_le_binaire_puis_s_arrete(self):
        with tempfile.TemporaryDirectory() as tmp:
            binaire = Path(tmp) / 'espresense.bin'
            binaire.write_bytes(b'\xe9' + bytes(range(256)) * 10)
            s = ServeurUnique(binaire, 0, 'esp32s3-rdc-cuisine.bin')
            try:
                with self.assertRaises(urllib.error.HTTPError):  # un autre chemin : 404, le serveur reste
                    urllib.request.urlopen(f'http://127.0.0.1:{s.port}/autre.bin', timeout=5)
                lu = urllib.request.urlopen(f'http://127.0.0.1:{s.port}/esp32s3-rdc-cuisine.bin', timeout=5).read()
                self.assertEqual(lu, binaire.read_bytes())
                self.assertTrue(s.servi.wait(5))
                s.fil.join(5)
                self.assertFalse(s.fil.is_alive())
                with self.assertRaises(OSError):
                    urllib.request.urlopen(f'http://127.0.0.1:{s.port}/esp32s3-rdc-cuisine.bin', timeout=2)
            finally:
                s.arreter()

    def test_client_muet_ne_bloque_pas(self):
        with tempfile.TemporaryDirectory() as tmp:
            binaire = Path(tmp) / 'espresense.bin'
            binaire.write_bytes(b'\xe9' * 200000)
            with mock.patch.object(flash, 'DELAI_CLIENT', 1):
                s = ServeurUnique(binaire, 0, 'm.bin')
            muet = socket.create_connection(('127.0.0.1', s.port))  # connecte, n'envoie rien
            try:
                lu = urllib.request.urlopen(f'http://127.0.0.1:{s.port}/m.bin', timeout=10).read()
                self.assertEqual(lu, binaire.read_bytes())
            finally:
                muet.close()
                s.arreter()

    def test_telechargement_coupe(self):
        # le module coupe en cours de route : le serveur le note (fini sans servi) et reste en place
        with tempfile.TemporaryDirectory() as tmp:
            binaire = Path(tmp) / 'espresense.bin'
            binaire.write_bytes(b'\xe9' * 4_000_000)
            s = ServeurUnique(binaire, 0, 'm.bin')
            try:
                with socket.create_connection(('127.0.0.1', s.port)) as c:
                    c.sendall(b'GET /m.bin HTTP/1.1\r\nHost: x\r\n\r\n')
                    c.recv(1000)
                    self.assertTrue(s.commence.wait(5))
                    c.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack('ii', 1, 0))  # RST a la fermeture
                self.assertTrue(s.fini.wait(10))
                self.assertFalse(s.servi.is_set())
                self.assertLess(s.envoye, s.total)
            finally:
                s.arreter()

    def test_port_deja_pris(self):
        with socket.socket() as pris, tempfile.TemporaryDirectory() as tmp:
            pris.bind(('', 0))
            pris.listen()
            binaire = Path(tmp) / 'espresense.bin'
            binaire.write_bytes(b'\xe9')
            with self.assertRaises(RuntimeError) as e:
                ServeurUnique(binaire, pris.getsockname()[1], 'm.bin')
            self.assertIn(f'port {pris.getsockname()[1]} deja pris', str(e.exception))

    def test_redemarrer(self):
        m = FauxModule()
        try:
            redemarrer(m.adresse)  # repond "Restarting..." puis redemarre
            m.redemarrage = 'coupe'
            redemarrer(m.adresse)  # redemarre avant de repondre : attendu, pas un echec
            m.redemarrage = 'muet'
            with mock.patch.object(flash, 'DELAI', 0.5):
                redemarrer(m.adresse)  # le cas probable : l'ESP disparait sans fermer la connexion
        finally:
            m.arreter()
        with socket.socket() as libre:  # port ferme : connexion refusee, la requete n'est pas partie
            libre.bind(('127.0.0.1', 0))
            port = libre.getsockname()[1]
        with self.assertRaises(ModuleInjoignable):
            redemarrer(f'127.0.0.1:{port}')

    def test_journal_serie_en_utf8(self):
        # serial_log.py ecrit le decodage du flux serie (U+FFFD sur le bruit du demarrage) : un tube cp1252 le tue
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / 'tools').mkdir()
            (d / 'tools' / 'serial_log.py').write_text(
                "import sys\nsys.stdout.write('\\ufffd\\u00e9 boot\\nIP address:   10.0.0.42\\n')\n", encoding='utf-8')
            cenv = Cenv('esp32s3-rdc-cuisine', d / 'm.cenv', 'esp32s3', 'COM99', 'rdc', 'cuisine', '', {}, {}, {})
            (d / 'build' / cenv.env).mkdir(parents=True)
            with mock.patch.object(flash, 'DEPOT', d), mock.patch.object(flash, 'idf_py'), \
                    mock.patch.object(flash, 'environnement_idf', return_value={}), \
                    mock.patch.object(flash, 'python_idf', return_value=Path(sys.executable)), \
                    mock.patch.dict(os.environ, {'PYTHONUTF8': '0'}), \
                    mock.patch.object(flash, 'ecrire_adresse') as ecrit:  # jamais le vrai secrets/valeurs.ini
                self.assertEqual(flasher_cable(cenv, effacer=True), '10.0.0.42')
            ecrit.assert_called_once_with(cenv.chemin, cenv.env, '10.0.0.42')
            self.assertIn('é boot', (d / 'build' / cenv.env / 'serie_outil.log').read_text(encoding='utf-8'))

    def test_ip_extraite_du_journal(self):
        self.assertEqual(ip_dans_journal(JOURNAL), '10.0.0.42')
        self.assertIsNone(ip_dans_journal('IP: 192.168.4.1\n'))  # portail AP, pas l'IP du reseau

    def test_adresse_rangee_dans_les_secrets(self):
        # depot public : l'IP va dans secrets/valeurs.ini, le .cenv n'en garde que le nom
        with tempfile.TemporaryDirectory() as tmp:
            f, ini = Path(tmp) / 'm.cenv', Path(tmp) / 'valeurs.ini'
            f.write_text('[module]\nport    = COM9 ; port\nadresse =            ; rempli par l outil\n',
                         encoding='utf-8')
            ini.write_text('[valeurs]\n; commentaire garde\nmqtt_port = 1883\nadresse_m = 10.0.0.1\n', encoding='utf-8')
            ecrire_adresse(f, 'm', '10.0.0.42', ini)
            self.assertIn('adresse = @secret:adresse_m ; rempli par l outil\n', f.read_text(encoding='utf-8'))
            self.assertNotIn('10.0.0', f.read_text(encoding='utf-8'))
            self.assertEqual(ini.read_text(encoding='utf-8'),
                             '[valeurs]\n; commentaire garde\nmqtt_port = 1883\nadresse_m = 10.0.0.42\n')
            ecrire_adresse(f, 'autre', '10.0.0.43', ini)  # cle absente : ajoutee en fin de fichier
            self.assertTrue(ini.read_text(encoding='utf-8').endswith('adresse_autre = 10.0.0.43\n'))


def en_binaire(table):
    """Table telle que la carte la garde en 0x8000 (entrees de 32 octets, puis MD5 et octets vierges)."""
    entrees = b''.join(struct.pack('<2sBBII16sI', b'\xaaP', 1, 0x82, p.debut, p.taille, p.nom.encode(), 0) for p in table)
    return (entrees + b'\xeb\xeb' + b'\xff' * 14 + bytes(16)).ljust(0xC00, b'\xff')


class TestTailleReelle(unittest.TestCase):
    """Flash par cable d'une table plus grande que la puce : le firmware ne demarrerait plus (assertion d'ESP-IDF)."""

    def flasher(self, sortie, code=0, app_ko=1920, carte=None, a_sa_table=True, effacer=False):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            amont = lire_csv((DEPOT / 'partitions_singleapp.csv').read_text(encoding='utf-8'))
            ajouts = [{'nom': 'fichiers', 'sous_type': 'littlefs', 'taille_ko': 64}]
            if a_sa_table:
                (d / 'partitions.csv').write_text(texte_csv(composer(amont, 16, app_ko, ajouts)), encoding='utf-8')
            lue = en_binaire(amont if carte is None else composer(amont, 16, carte, ajouts) if carte else [])
            cenv = Cenv('esp32s3-rdc-cuisine', d / 'm.cenv', 'esp32s3', 'COM99', 'rdc', 'cuisine', '', {}, {}, {})
            (d / 'build' / cenv.env).mkdir(parents=True)

            def lancer(cmd, **_):
                if 'read_flash' in cmd:
                    Path(cmd[-1]).write_bytes(lue)
                return mock.Mock(stdout=sortie, returncode=code)
            with mock.patch.object(flash, 'DEPOT', d), mock.patch.object(flash, 'idf_py') as idf_py, \
                    mock.patch.object(flash, 'commande_module', return_value=(['build'], {})), \
                    mock.patch.object(flash, 'environnement_idf', return_value={}), \
                    mock.patch.object(flash, 'python_idf', return_value=Path('python')), \
                    mock.patch.object(flash.subprocess, 'run', side_effect=lancer):
                try:
                    flasher_cable(cenv, effacer=effacer)
                finally:
                    self.actions = [c.args[0] for c in idf_py.call_args_list]

    def test_flash_assez_grande(self):
        self.flasher('Chip is ESP32-S3\nDetected flash size: 16MB\n')
        self.assertEqual(self.actions, [['-p', 'COM99', 'flash']])

    def test_refus_avant_toute_ecriture(self):
        for sortie, code in (('Detected flash size: 4MB\n', 0), ('Detected flash size: Unknown\n', 0), ('', 0),
                             ('A fatal error occurred: Could not open COM99\n', 2)):
            with self.subTest(sortie), self.assertRaises(RuntimeError):
                self.flasher(sortie, code)
            self.assertEqual(self.actions, [])

    def test_refus_si_spiffs_est_ailleurs_sur_la_carte(self):
        # le firmware formate spiffs s'il ne peut pas la monter (Settings.cpp) : reglages et Wi-Fi perdus
        bonne = 'Detected flash size: 16MB\n'
        for cas in ({'carte': 2048}, {'app_ko': 2048}, {'carte': 2048, 'a_sa_table': False}, {'carte': 0}):
            with self.subTest(cas), self.assertRaisesRegex(RuntimeError, '--premier'):
                self.flasher(bonne, **cas)
            self.assertEqual(self.actions, [])
        self.flasher(bonne, app_ko=2048, carte=2048)  # deja a cette place : reglages gardes
        self.assertEqual(self.actions, [['-p', 'COM99', 'flash']])
        self.flasher(bonne, app_ko=2048, effacer=True)  # tout est efface : la table de la carte ne compte pas
        self.assertEqual(self.actions, [['-p', 'COM99', 'erase-flash', 'flash']])


class TestVersionRelue(unittest.TestCase):
    """flash par URL : la version relue sur le module doit etre celle du binaire servi."""

    def flasher(self, *reponses):
        def lire(adresse, suite=list(reponses)):  # la derniere reponse se repete
            r = suite.pop(0) if len(suite) > 1 else suite[0]
            if isinstance(r, Exception):
                raise r
            return r
        with tempfile.TemporaryDirectory() as d:
            binaire = Path(d) / 'espresense.bin'
            binaire.write_bytes(b'\xe9\x00ESPresense/v5.0.1-37-gf9eed47\x00\xff')
            cenv = mock.Mock(adresse='192.168.100.200', env='esp32s3-rdc-cuisine')
            with mock.patch.object(flash, 'ServeurUnique'), mock.patch.object(flash, 'annoncer_url'), \
                    mock.patch.object(flash, 'redemarrer'), mock.patch.object(flash, 'lire_modele', lire), \
                    mock.patch.object(flash, 'ATTENTE', 0.2), mock.patch.object(flash, 'PAUSE', 0.01):
                return flash.flasher_url(cenv, binaire)

    def test_version_du_binaire(self):
        self.assertEqual(self.flasher({'version': 'v5.0.1-37-gf9eed47'}), 'v5.0.1-37-gf9eed47')

    def test_ancien_firmware_repond_encore(self):
        # flash de la cuisine du 2026-12-15 : binaire servi, l'ancien firmware repond encore avant de redemarrer
        self.assertEqual(self.flasher({}, {'version': 'v5.0.1'}, ModuleInjoignable('x'), {'version': 'v5.0.1-37-gf9eed47'}),
                         'v5.0.1-37-gf9eed47')

    def test_module_perdu(self):
        with self.assertRaises(ModuleInjoignable):
            self.flasher({}, ModuleInjoignable('x'))

    def attendre(self, serveur):
        cenv = mock.Mock(adresse='192.168.100.200', env='esp32s3-rdc-cuisine')
        with tempfile.TemporaryDirectory() as d:
            binaire = Path(d) / 'espresense.bin'
            binaire.write_bytes(b'\xe9\x00ESPresense/v5.0.1-37-gf9eed47\x00\xff')
            with mock.patch.object(flash, 'ServeurUnique', return_value=serveur), \
                    mock.patch.object(flash, 'annoncer_url'), mock.patch.object(flash, 'redemarrer'), \
                    mock.patch.object(flash, 'lire_modele', return_value={'version': 'v5.0.1-37-gf9eed47'}), \
                    mock.patch.object(flash, 'ATTENTE', 0.2), mock.patch.object(flash, 'PAUSE', 0.01):
                return flash.flasher_url(cenv, binaire)

    def faux_serveur(self, commence=True, servi=True, apres=0.0):
        import threading
        s = mock.Mock(commence=threading.Event(), servi=threading.Event(), fini=threading.Event(), envoye=400_000,
                      total=1_000_000)
        if commence:
            s.commence.set()
            def finir():
                if servi:
                    s.servi.set()
                s.fini.set()
            threading.Timer(apres, finir).start()
        return s

    def test_telechargement_lent_mais_en_cours(self):
        # essai Berry du 2026-12-18 : coupe a 120 s vers 40 % alors que le module telechargeait encore
        self.assertEqual(self.attendre(self.faux_serveur(apres=0.5)), 'v5.0.1-37-gf9eed47')

    def test_binaire_jamais_demande(self):
        with self.assertRaisesRegex(RuntimeError, 'pare-feu'):
            self.attendre(self.faux_serveur(commence=False))

    def test_telechargement_interrompu(self):
        with self.assertRaisesRegex(RuntimeError, 'coupe a 40 %') as e:
            self.attendre(self.faux_serveur(servi=False))
        self.assertNotIn('pare-feu', str(e.exception))

    def test_ancien_firmware_revenu(self):
        for relue in ({'version': 'v5.0.1-30-gaaaaaaa'}, {'version': 'v5.0.1'}, {}):  # {} : binaire d'avant FW_VERSION
            with self.assertRaisesRegex(RuntimeError, 'non appliquee'):
                self.flasher(relue)


if __name__ == '__main__':
    unittest.main()
