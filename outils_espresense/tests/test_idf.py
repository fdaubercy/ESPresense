import tempfile, unittest
from pathlib import Path
from unittest import mock

from outils_espresense.commun import idf
from outils_espresense.commun.cenv import Cenv
from outils_espresense.commun.idf import (commande_build, commande_module, compiler, fork_defs, garder_variable,
                                          sans_msys)
from outils_espresense.commun.partitions import composer, lire_csv, texte_csv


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


class TestTableDuModule(unittest.TestCase):
    ENV = 'esp32s3-rdc-cuisine'

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.depot = Path(self.tmp.name)
        amont = (idf.DEPOT / 'partitions_singleapp.csv').read_text(encoding='utf-8')
        (self.depot / 'partitions_singleapp.csv').write_text(amont, encoding='utf-8')
        self.amont = lire_csv(amont)
        self.dossier = self.depot / 'modules' / 'rdc' / 'cuisine'
        self.dossier.mkdir(parents=True)
        self.cenv = Cenv(self.ENV, self.dossier / f'{self.ENV}.cenv', 'esp32s3', 'COM99', 'rdc', 'cuisine', '', {}, {},
                         {})
        for p in (mock.patch.object(idf, 'DEPOT', self.depot), mock.patch.object(idf, 'version_fork', lambda: 'v1')):
            p.start()
            self.addCleanup(p.stop)

    def table(self, app_ko=1920):
        t = composer(self.amont, 16, app_ko, [{'nom': 'fichiers', 'sous_type': 'littlefs', 'taille_ko': 64}])
        (self.dossier / 'partitions.csv').write_text(texte_csv(t), encoding='utf-8')

    def test_sans_table_rien_ne_change(self):
        self.assertEqual(commande_module(self.cenv), commande_build(self.ENV, 'esp32s3', []))
        self.assertFalse((self.depot / 'build').exists())

    def test_table_de_16_mo(self):
        # sdkconfig a part : ESP-IDF garderait sinon la taille de flash du build precedent, sans erreur
        self.table()
        cmd, _ = commande_module(self.cenv)
        dossier = Path('build') / self.ENV
        fragment = dossier / 'partitions.sdkconfig'
        self.assertEqual(valeur(cmd, '-DSDKCONFIG='), [str(dossier / 'sdkconfig-16Mo')])
        self.assertEqual(valeur(cmd, '-DSDKCONFIG_DEFAULTS='), [f'sdkconfig.defaults;{fragment.as_posix()}'])
        self.assertEqual((self.depot / fragment).read_text(encoding='utf-8'),
                         'CONFIG_ESPTOOLPY_FLASHSIZE_16MB=y\n'
                         'CONFIG_PARTITION_TABLE_CUSTOM_FILENAME="modules/rdc/cuisine/partitions.csv"\n')
        self.assertEqual(cmd[-1], 'build')

    def test_table_supprimee(self):
        self.table()
        commande_module(self.cenv)
        (self.dossier / 'partitions.csv').unlink()
        self.assertEqual(commande_module(self.cenv), commande_build(self.ENV, 'esp32s3', []))

    def test_binaire_compare_a_app0_de_la_table(self):
        binaire = self.depot / 'build' / self.ENV / 'espresense.bin'
        binaire.parent.mkdir(parents=True)
        binaire.write_bytes(bytes(1921 * 1024))
        with mock.patch.object(idf, 'idf_py'):
            with self.assertRaisesRegex(RuntimeError, '1920 Ko'):
                compiler(self.cenv)
            self.table(app_ko=1984)
            self.assertEqual(compiler(self.cenv), binaire)


if __name__ == '__main__':
    unittest.main()
