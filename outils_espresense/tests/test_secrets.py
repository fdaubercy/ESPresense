import tempfile, unittest
from pathlib import Path
from unittest import mock

from outils_espresense.commun.secrets import (CLES_MOT_DE_PASSE, CLES_SENSIBLES, charger_valeurs, ecrire_valeur, masquer,
                                              resoudre)

SECRETS = {'mqtt_pass': 'mdp-mqtt-de-test', 'wifi_maison_ssid': 'reseau-de-test', 'mqtt_host': 'broker-test.lan'}


class TestSecrets(unittest.TestCase):
    def test_charge_valeurs(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'valeurs.ini'
            p.write_text('[valeurs]\nmqtt_pass = abc\nvide =\n', encoding='utf-8')
            self.assertEqual(charger_valeurs(p), {'mqtt_pass': 'abc', 'vide': ''})

    def test_valeurs_illisibles_sans_fuite(self):
        # le message de configparser recopie la ligne fautive : ce serait un secret affiche
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'valeurs.ini'
            p.write_text('[valeurs]\nligne-secrete-sans-egal\n', encoding='utf-8')
            with self.assertRaises(KeyError) as e:
                charger_valeurs(p)
            self.assertNotIn('ligne-secrete', str(e.exception))
            p.write_text('[valeurs]\nmqtt_pass = abc\nmqtt_pass = abc\n', encoding='utf-8')
            with self.assertRaises(KeyError):
                charger_valeurs(p)

    def test_depot_verrouille(self):
        # valeurs.ini chiffre par git-crypt : binaire, pas de l'UTF-8 (UnicodeDecodeError, pas configparser.Error)
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'valeurs.ini'
            p.write_bytes(b'\x00GITCRYPT\x00\x8f\xd3\xff\x10\xc0\xaf' * 8)
            with self.assertRaises(KeyError):
                charger_valeurs(p)

    def test_ecrit_comme_configparser_lit(self):
        # configparser accepte « cle: valeur » et met les cles en minuscules : la ligne existante est remplacee
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'valeurs.ini'
            p.write_text('[valeurs]\n; Adresse_M = commentaire garde\nAdresse_M: 10.0.0.1\nautre = 10.0.0.1:80\n',
                         encoding='utf-8')
            ecrire_valeur(p, 'adresse_m', '10.0.0.42')
            self.assertEqual(p.read_text(encoding='utf-8'),
                             '[valeurs]\n; Adresse_M = commentaire garde\nadresse_m = 10.0.0.42\nautre = 10.0.0.1:80\n')
            self.assertEqual(charger_valeurs(p), {'adresse_m': '10.0.0.42', 'autre': '10.0.0.1:80'})
            self.assertEqual([f.name for f in Path(d).iterdir()], ['valeurs.ini'])  # pas de fichier temporaire laisse

    def test_ecriture_coupee_garde_le_fichier(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'valeurs.ini'
            p.write_text('[valeurs]\nmqtt_pass = abc\n', encoding='utf-8')
            with mock.patch('outils_espresense.commun.secrets.os.replace', side_effect=OSError('coupure')):
                with self.assertRaises(OSError):
                    ecrire_valeur(p, 'adresse_m', '10.0.0.42')
            self.assertEqual(p.read_text(encoding='utf-8'), '[valeurs]\nmqtt_pass = abc\n')

    def test_resout_reference(self):
        self.assertEqual(resoudre({'mqtt_pass': '@secret:mqtt_pass', 'room': 'Cuisine'}, SECRETS),
                         {'mqtt_pass': 'mdp-mqtt-de-test', 'room': 'Cuisine'})

    def test_secret_absent(self):
        with self.assertRaises(KeyError) as e:
            resoudre({'x': '@secret:inconnu'}, SECRETS)
        self.assertIn('inconnu', str(e.exception))
        for v in SECRETS.values():
            self.assertNotIn(v, str(e.exception))

    def test_secret_vide_refuse(self):
        with self.assertRaises(KeyError):
            resoudre({'x': '@secret:vide'}, {'vide': ''})

    def test_masque_valeur_connue(self):
        self.assertEqual(masquer({'n_importe': 'broker-test.lan'}, SECRETS, CLES_SENSIBLES), {'n_importe': '@secret:mqtt_host'})

    def test_masque_valeur_dans_une_url(self):
        self.assertEqual(masquer({'url': 'mqtt://broker-test.lan:1883'}, SECRETS, CLES_SENSIBLES),
                         {'url': 'mqtt://@secret:mqtt_host:1883'})

    def test_masque_cle_sensible_inconnue(self):
        self.assertEqual(masquer({'wifi-ssid': 'autre-reseau'}, SECRETS, CLES_SENSIBLES), {'wifi-ssid': '@secret:?'})

    def test_masque_garde_valeur_masquee(self):
        self.assertEqual(masquer({'mqtt_pass': '***###***'}, SECRETS, CLES_SENSIBLES), {'mqtt_pass': '***###***'})

    def test_masque_recursif(self):
        etat = {'values': {'wifi-ssid': 'reseau-de-test', 'room': 'Cuisine'}, 'liste': ['mdp-mqtt-de-test', 3]}
        self.assertEqual(masquer(etat, SECRETS, CLES_SENSIBLES),
                         {'values': {'wifi-ssid': '@secret:wifi_maison_ssid', 'room': 'Cuisine'}, 'liste': ['@secret:mqtt_pass', 3]})

    def test_mots_de_passe_du_firmware(self):
        self.assertTrue({'mqtt_user', 'mqtt_pass', 'wifi-password', 'ap-password'} <= CLES_MOT_DE_PASSE)
        self.assertNotIn('mqtt_user', CLES_SENSIBLES)


if __name__ == '__main__':
    unittest.main()
