import tempfile, unittest
from pathlib import Path

from outils_espresense.commun.secrets import CLES_MOT_DE_PASSE, CLES_SENSIBLES, charger_valeurs, masquer, resoudre

SECRETS = {'mqtt_pass': 'mdp-mqtt-de-test', 'wifi_maison_ssid': 'reseau-de-test', 'mqtt_host': 'broker-test.lan'}


class TestSecrets(unittest.TestCase):
    def test_charge_valeurs(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'valeurs.ini'
            p.write_text('[valeurs]\nmqtt_pass = abc\nvide =\n', encoding='utf-8')
            self.assertEqual(charger_valeurs(p), {'mqtt_pass': 'abc', 'vide': ''})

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
