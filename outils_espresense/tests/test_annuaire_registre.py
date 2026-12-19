import tempfile, unittest
from pathlib import Path

from outils_espresense.annuaire import registre
from outils_espresense.tests.test_cenv import MODULE, ecrit

ENV = 'esp32s3-rdc-cuisine'


class TestRegistre(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.racine = Path(self.tmp.name)
        ecrit(self.racine, f'modules/rdc/cuisine/{ENV}.cenv', MODULE.format(base='esp32s3'))
        ecrit(self.racine, 'modules/base/esp32s3-base.cenv', MODULE.format(base='esp32s3'))

    def tearDown(self):
        self.tmp.cleanup()

    def test_modules_exclut_les_modeles(self):
        self.assertEqual(registre.modules(self.racine), [{'env': ENV, 'etage': 'rdc', 'local': 'cuisine'}])

    def test_commande_regle_mdp(self):
        cmd = registre.commande(self.racine, ENV, 'regle', 'mdp')
        self.assertTrue(cmd[2].endswith('module.py'))
        self.assertEqual(cmd[-3:], [ENV, 'regle', '--mdp'])

    def test_commande_flash_trois_voies(self):
        self.assertEqual(registre.commande(self.racine, ENV, 'flash', 'premier')[-1], '--premier')
        self.assertEqual(registre.commande(self.racine, ENV, 'flash', 'cable')[-1], '--cable')
        self.assertEqual(registre.commande(self.racine, ENV, 'flash', False)[-2:], [ENV, 'flash'])

    def test_journal_compile(self):
        attendu = self.racine / 'build' / ENV / 'build_outil.log'
        self.assertEqual(registre.journal(self.racine, ENV, 'compile'), attendu)
        self.assertEqual(registre.journal(self.racine, ENV, 'flash'), attendu)  # le flash par URL compile d'abord
        self.assertIsNone(registre.journal(self.racine, ENV, 'regle'))

    def test_journal_flash_par_cable(self):
        # flasher_cable ne compile pas : idf.py ecrit flash_outil.log
        for option in ('cable', 'premier'):
            self.assertEqual(registre.journal(self.racine, ENV, 'flash', option),
                             self.racine / 'build' / ENV / 'flash_outil.log')

    def test_refuse_env_inconnu(self):
        with self.assertRaisesRegex(ValueError, 'env'):
            registre.commande(self.racine, 'esp32-cave-inconnu', 'compile', False)

    def test_refuse_modele_de_base(self):
        with self.assertRaisesRegex(ValueError, 'env'):
            registre.commande(self.racine, 'esp32s3-base', 'compile', False)

    def test_refuse_action_inconnue(self):
        with self.assertRaisesRegex(ValueError, 'action'):
            registre.commande(self.racine, ENV, 'efface', False)

    def test_refuse_option_sur_compile(self):
        with self.assertRaisesRegex(ValueError, 'option'):
            registre.commande(self.racine, ENV, 'compile', 'cable')

    def test_refuse_option_hors_liste(self):
        for action, option in (('regle', 'oui'), ('regle', True), ('regle', 'cable'), ('flash', 'mdp'),
                               ('flash', '--oui'), ('flash', ['cable'])):
            with self.subTest(action=action, option=option), self.assertRaisesRegex(ValueError, 'option'):
                registre.commande(self.racine, ENV, action, option)

    def test_refuse_env_non_texte(self):
        for env in ([], {}, 3):
            with self.assertRaisesRegex(ValueError, 'env'):
                registre.commande(self.racine, env, 'compile', False)
        with self.assertRaisesRegex(ValueError, 'action'):
            registre.commande(self.racine, ENV, ['regle'], False)

    def test_refuse_texte_libre(self):
        with self.assertRaisesRegex(ValueError, 'env'):
            registre.commande(self.racine, 'x & del', 'compile', False)


if __name__ == '__main__':
    unittest.main()
