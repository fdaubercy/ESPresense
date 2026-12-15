"""Bancs du verdict de lisibilite (repris de Tasmota, test_etiquettes_qr_verdict.py) et de la copie de la bibliotheque QR.

Valeurs attendues calculees a la main, jamais tirees du module : H v10 = 119 octets, 57 modules ; 25 mm / (57 + 8).
"""
import hashlib
import unittest
from pathlib import Path

from outils_espresense.etiquettes import verdict as v

LIB = Path(v.__file__).with_name('lib') / 'qr-code-styling.min.js'
SHA256_LIB = '429de523c7563fc0647e618f5a8ea567d5a16412a13ef5d6a082b4502f5a54f9'  # objet git, fins de ligne LF
TEXTE_TYPE = ('Module : esp32s3-rdc-cuisine\nPiece : Cuisine\nIP : 192.168.100.200\nMAC : AA:BB:CC:DD:EE:FF\n'
              'Version : v4.1.0-20261215')


class TestVerdict(unittest.TestCase):
    def test_bornes(self):
        self.assertEqual(v.version(14, 'M'), 1)
        self.assertEqual(v.version(15, 'M'), 2)
        self.assertEqual(v.version(7, 'H'), 1)
        self.assertEqual(v.version(2331, 'M'), 40)
        self.assertIsNone(v.version(2332, 'M'))
        self.assertEqual(len(v.CAPACITE['M']), 40)
        self.assertEqual(len(v.CAPACITE['H']), 40)

    def test_niveaux(self):
        r = v.verdict(100, 25, 'H')  # H v10 (98 < 100 <= 119) -> 57 modules ; 25/65 = 0,385
        self.assertEqual((r['version'], r['modules'], r['module_mm'], r['niveau']), (10, 57, 0.385, 'trop_dense'))
        self.assertEqual((v.verdict(50, 20)['modules'], v.verdict(50, 20)['niveau']), (33, 'lisible'))  # essai reel
        self.assertEqual(v.verdict(50, 15)['niveau'], 'trop_dense')
        self.assertEqual((v.verdict(20, 15)['modules'], v.verdict(20, 15)['niveau']), (25, 'lisible'))  # 0,45 mm
        self.assertEqual(v.verdict(20, 14)['niveau'], 'limite')  # 0,42 mm
        self.assertEqual(v.verdict(20, 10)['niveau'], 'trop_dense')
        self.assertEqual(v.verdict(3000, 25)['niveau'], 'trop_long')

    def test_texte_type(self):
        octets = len(TEXTE_TYPE.encode('utf-8'))
        self.assertEqual(octets, 115)
        self.assertEqual((v.verdict(octets, 20)['version'], v.verdict(octets, 20)['niveau']), (7, 'trop_dense'))
        self.assertEqual(v.verdict(octets, 25)['niveau'], 'lisible')  # d'ou la taille par defaut de 25 mm

    def test_lib_intacte(self):
        octets = LIB.read_bytes().replace(b'\r\n', b'\n')  # copie de travail en CRLF possible (autocrlf)
        self.assertEqual(hashlib.sha256(octets).hexdigest(), SHA256_LIB)
        self.assertTrue(LIB.with_name('LICENSE-qr-code-styling.txt').is_file())


if __name__ == '__main__':
    unittest.main()
