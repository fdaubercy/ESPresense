import unittest
from pathlib import Path

from outils_espresense.commun.idf import commande_build, fork_defs, garder_variable, sans_msys


def valeur(cmd, option):
    return [a[len(option):] for a in cmd if a.startswith(option)]


class TestIdf(unittest.TestCase):
    def test_cible_s3(self):
        cmd, env = commande_build('esp32s3-rdc-cuisine', 'esp32s3', [])
        self.assertEqual(env['IDF_TARGET'], 'esp32s3')
        self.assertEqual(valeur(cmd, '-DSDKCONFIG_DEFAULTS='), ['sdkconfig.defaults'])
        self.assertEqual(cmd[:2], ['-B', str(Path('build') / 'esp32s3-rdc-cuisine')])
        self.assertEqual(cmd[-1], 'build')

    def test_cible_esp32(self):
        self.assertEqual(commande_build('esp32-cave-x', 'esp32', [])[1]['IDF_TARGET'], 'esp32')

    def test_cible_cdc(self):
        cmd, env = commande_build('esp32s3-cdc-rdc-salon', 'esp32s3-cdc', [])
        self.assertEqual(env['IDF_TARGET'], 'esp32s3')
        self.assertEqual(valeur(cmd, '-DSDKCONFIG_DEFAULTS='), ['sdkconfig.defaults;sdkconfig.cdc'])

    def test_cible_verbose(self):
        cmd, _ = commande_build('esp32-verbose-x', 'esp32-verbose', [])
        self.assertEqual(valeur(cmd, '-DSDKCONFIG_DEFAULTS='), ['sdkconfig.defaults;sdkconfig.verbose'])

    def test_fork_defs(self):
        cmd, _ = commande_build('esp32s3-rdc-cuisine', 'esp32s3', ['QR_TEXTE="x"', 'A=1'])
        self.assertEqual(valeur(cmd, '-DFORK_DEFS='), ['QR_TEXTE="x";A=1'])

    def test_sans_fork_defs_vide_le_cache(self):
        cmd, _ = commande_build('esp32s3-rdc-cuisine', 'esp32s3', [])
        self.assertEqual(valeur(cmd, '-DFORK_DEFS='), [''])

    def test_fw_env_est_le_module(self):
        cmd, _ = commande_build('esp32s3-rdc-cuisine', 'esp32s3', [])
        self.assertEqual(valeur(cmd, '-DFW_ENV='), ['esp32s3-rdc-cuisine'])
        self.assertEqual(valeur(cmd, '-DSDKCONFIG='), [str(Path('build') / 'esp32s3-rdc-cuisine' / 'sdkconfig')])

    def test_version_publiee(self):
        # sans -DFW_VERSION le module ne publie aucune version ; 31 caracteres au plus (SerialImprov.cpp:242)
        cmd, _ = commande_build('esp32s3-rdc-cuisine', 'esp32s3', [])
        (version,) = valeur(cmd, '-DFW_VERSION=')
        self.assertRegex(version, r'^[\w.-]{7,31}$')
        self.assertEqual(cmd[-1], 'build')

    def test_fork_defs_depuis_compilation(self):
        self.assertEqual(fork_defs({'QR_TEXTE': '"Cuisine"', 'B': '2'}), ['QR_TEXTE="Cuisine"', 'B=2'])

    def test_fork_defs_refuse_point_virgule(self):
        with self.assertRaises(ValueError):
            fork_defs({'A': 'x;y'})

    def test_cache_sans_cles_api(self):
        self.assertTrue(garder_variable('PATH'))
        self.assertTrue(garder_variable('IDF_PATH'))
        self.assertTrue(garder_variable('IDF_PYTHON_ENV_PATH'))
        self.assertFalse(garder_variable('GEMINI_API_KEY'))
        self.assertFalse(garder_variable('USERNAME'))

    def test_sans_msys(self):
        # export.ps1 et idf.py refusent de tourner si MSYSTEM vient de Git Bash
        env = sans_msys({'MSYSTEM': 'MINGW64', 'PATH': 'p'})
        self.assertEqual(env, {'PATH': 'p'})


if __name__ == '__main__':
    unittest.main()
