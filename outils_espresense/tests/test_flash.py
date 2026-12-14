import tempfile, unittest, urllib.error, urllib.request
from pathlib import Path

from outils_espresense.commun.flash import ServeurUnique, annoncer_url, ecrire_adresse, ip_dans_journal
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


if __name__ == '__main__':
    unittest.main()
