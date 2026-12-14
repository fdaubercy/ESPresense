import tempfile, unittest
from pathlib import Path

from outils_espresense.commun.cenv import lire_cenv, trouver_cenv

RACINE = Path(__file__).resolve().parents[2]


def ecrit(dossier, rel, texte):
    p = Path(dossier) / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(texte, encoding='utf-8')
    return p


MODULE = """[module]
base    = {base}   ; commentaire
port    = COM9
etage   = rdc
local   = cuisine
adresse =
[compilation]
[reglages]
room = Cuisine
[wifi]
ssid = @secret:wifi_maison_ssid
mdp  = @secret:wifi_maison_pass
"""


class TestCenv(unittest.TestCase):
    def test_lit_modele_esp32s3(self):
        c = lire_cenv(RACINE / 'modules/base/esp32s3-base.cenv')
        self.assertEqual(c.env, 'esp32s3-base')
        self.assertEqual(c.base, 'esp32s3')
        self.assertEqual(c.reglages['auto_update'], 'false')
        self.assertEqual(c.wifi['ssid'], '@secret:wifi_maison_ssid')

    def test_lit_module(self):
        with tempfile.TemporaryDirectory() as d:
            c = lire_cenv(ecrit(d, 'modules/rdc/cuisine/esp32s3-rdc-cuisine.cenv', MODULE.format(base='esp32s3')))
            self.assertEqual((c.env, c.port, c.etage, c.local, c.adresse), ('esp32s3-rdc-cuisine', 'COM9', 'rdc', 'cuisine', ''))
            self.assertEqual(c.reglages, {'room': 'Cuisine'})

    def test_refuse_base_incoherente(self):
        with tempfile.TemporaryDirectory() as d:
            p = ecrit(d, 'modules/rdc/cuisine/esp32s3-rdc-cuisine.cenv', MODULE.format(base='esp32'))
            with self.assertRaises(ValueError) as e:
                lire_cenv(p)
            self.assertIn('esp32s3-rdc-cuisine', str(e.exception))
            self.assertIn('esp32', str(e.exception))

    def test_refuse_section_manquante(self):
        with tempfile.TemporaryDirectory() as d:
            p = ecrit(d, 'modules/rdc/cuisine/esp32-rdc-cuisine.cenv', '[reglages]\nroom = x\n')
            with self.assertRaises(ValueError):
                lire_cenv(p)

    def test_trouve_par_env(self):
        with tempfile.TemporaryDirectory() as d:
            p = ecrit(d, 'modules/rdc/cuisine/esp32s3-rdc-cuisine.cenv', MODULE.format(base='esp32s3'))
            self.assertEqual(trouver_cenv('esp32s3-rdc-cuisine', Path(d)), p)
            with self.assertRaises(FileNotFoundError):
                trouver_cenv('esp32-cave-absent', Path(d))
            for motif in ('esp32s3-*', 'esp32s3-rdc-cuisin?', 'esp32s3-rdc-[c]uisine', '../cuisine/esp32s3-rdc-cuisine'):
                with self.assertRaises(ValueError):  # sinon un motif glob prendrait un autre module
                    trouver_cenv(motif, Path(d))

    def test_refuse_cle_en_double(self):
        with tempfile.TemporaryDirectory() as d:
            p = ecrit(d, 'modules/rdc/cuisine/esp32s3-rdc-cuisine.cenv',
                      MODULE.format(base='esp32s3').replace('room = Cuisine', 'room = Cuisine\nroom = Salon'))
            with self.assertRaises(ValueError) as e:  # configparser.DuplicateOptionError sinon : trace Python
                lire_cenv(p)
            self.assertIn('room', str(e.exception))
            p.write_text(MODULE.format(base='esp32s3') + '[wifi]\n', encoding='utf-8')
            with self.assertRaises(ValueError):  # DuplicateSectionError
                lire_cenv(p)


if __name__ == '__main__':
    unittest.main()
