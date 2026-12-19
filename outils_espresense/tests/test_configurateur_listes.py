import json, tempfile, unittest
from pathlib import Path

from outils_espresense.configurateur.listes import LIEUX, cles_firmware, listes, modeles

RACINE = Path(__file__).resolve().parents[2]


class TestListes(unittest.TestCase):
    def test_modeles_du_depot(self):
        self.assertEqual(modeles(RACINE), ['esp32', 'esp32s3', 'esp32s3-cdc'])

    def test_lieux(self):
        self.assertEqual(LIEUX, ('rdc', 'etage2', 'bureau', 'cave', 'garage', 'jardin'))

    def test_cles_du_firmware(self):
        cles = cles_firmware(RACINE)
        self.assertEqual(cles['room']['type'], 'string')
        self.assertEqual(cles['mqtt_pass']['type'], 'pstring')
        self.assertEqual(cles['auto_update']['type'], 'checkbox')
        self.assertEqual(cles['max_dist']['type'], 'floating')
        self.assertEqual(cles['requery_ms']['type'], 'integer')
        self.assertEqual(cles['leds']['type'], 'json')
        self.assertEqual(cles['auto_update']['libelle'], 'Automatically update')
        self.assertGreaterEqual(len(cles), 40)

    def test_declarations_completes(self):
        cles = cles_firmware(RACINE)
        self.assertEqual(cles['batt_gauge'], {'type': 'dropdown', 'libelle': 'Battery gauge chip', 'min': None,
                                              'max': None, 'options': ['AXP192', 'BQ27220']})
        self.assertEqual(cles['batt_type']['libelle'], 'Battery type')
        self.assertEqual((cles['requery_ms']['min'], cles['requery_ms']['max'], cles['requery_ms']['libelle']),
                         (30, 3600, 'Requery interval in seconds'))
        self.assertEqual((cles['max_dist']['min'], cles['max_dist']['max']), (0, 100))
        self.assertEqual((cles['ref_rssi']['min'], cles['ref_rssi']['max']), (-100, 100))
        self.assertEqual((cles['wifi_timeout']['min'], cles['wifi_timeout']['libelle'][:7]), (None, 'Seconds'))
        self.assertEqual((cles['eth']['options'], cles['eth']['libelle']), (None, 'Ethernet Type'))
        self.assertEqual(cles['room']['options'], None)
        self.assertNotIn('disabled', cles)  # std::string("disabled") de DHT.cpp n'est pas un reglage

    def test_noms_sans_valeurs(self):
        with tempfile.TemporaryDirectory() as d:
            ini = Path(d) / 'valeurs.ini'
            ini.write_text('[valeurs]\nmqtt_pass = valeur-tres-secrete\nwifi_maison_ssid = reseau-secret\n', encoding='utf-8')
            l = listes(RACINE, ini)
            texte = json.dumps(l, ensure_ascii=False)
            self.assertEqual(l['secrets'], ['mqtt_pass', 'wifi_maison_ssid'])
            self.assertFalse(l['verrouille'])
            self.assertNotIn('valeur-tres-secrete', texte)
            self.assertNotIn('reseau-secret', texte)
            self.assertEqual(l['modeles'], modeles(RACINE))
            self.assertEqual(l['lieux'], list(LIEUX))
            self.assertIn('esp32s3-rdc-cuisine', [m['env'] for m in l['modules']])

    def test_depot_verrouille(self):
        with tempfile.TemporaryDirectory() as d:
            l = listes(RACINE, Path(d) / 'absent.ini')
            self.assertEqual(l['secrets'], [])
            self.assertTrue(l['verrouille'])


if __name__ == '__main__':
    unittest.main()
