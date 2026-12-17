import contextlib, io, os, tempfile, unittest
from pathlib import Path
from unittest import mock

from outils_espresense import module
from outils_espresense.tests.test_cenv import MODULE, ecrit

ENV = 'esp32s3-rdc-cuisine'


class TestMain(unittest.TestCase):
    """main() : un echec sort en « echec : ... » et dans journal.md, jamais en trace Python."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = Path(self.tmp.name)
        self.cenv = ecrit(d, f'modules/rdc/cuisine/{ENV}.cenv', MODULE.format(base='esp32s3'))
        ini = ecrit(d, 'secrets/valeurs.ini', '[valeurs]\nwifi_maison_ssid = reseau-de-test\nwifi_maison_pass = mdp-wifi-test\n')
        for p in (mock.patch.object(module, 'DEPOT', d), mock.patch.object(module, 'INI', ini)):
            p.start()
            self.addCleanup(p.stop)

    def tearDown(self):
        self.tmp.cleanup()

    def lancer(self, *args):
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            code = module.main([ENV, *args])
        return code, sortie.getvalue()

    def journal(self):
        f = self.cenv.parent / 'journal.md'
        return f.read_text(encoding='utf-8') if f.exists() else ''

    def test_port_serie_absent(self):
        # pyserial : serial.SerialException derive d'OSError
        with mock.patch.object(module.importlib.util, 'find_spec', return_value=object()), \
                mock.patch.object(module, 'envoyer_wifi', side_effect=OSError("could not open port 'COM99'")):
            code, sortie = self.lancer('wifi')
        self.assertEqual(code, 1)
        self.assertIn("echec : could not open port 'COM99'", sortie)
        self.assertIn("| wifi | echec : could not open port 'COM99'", self.journal())

    def test_esp_idf_absent(self):
        # vrai chemin de compile : environnement_idf lit export.ps1, absent ici (aucun sous-processus lance)
        with mock.patch('outils_espresense.commun.idf.IDF_EXPORT', Path(self.tmp.name) / 'absent' / 'export.ps1'):
            code, sortie = self.lancer('compile')
        self.assertEqual(code, 1)
        self.assertIn('echec :', sortie)
        self.assertIn('| compile | echec :', self.journal())

    def test_une_seule_relance(self):
        # deja relance par le Python d'ESP-IDF et toujours sans pyserial : echec, pas de nouvelle relance
        with mock.patch.object(module.importlib.util, 'find_spec', return_value=None), \
                mock.patch.dict(os.environ, {module.RELANCE: '1'}), \
                mock.patch.object(module.subprocess, 'call') as call:
            code, sortie = self.lancer('wifi')
        self.assertEqual(code, 1)
        call.assert_not_called()
        self.assertIn('pyserial absent', self.journal())

    def test_relance_pose_le_marqueur(self):
        with mock.patch.object(module.importlib.util, 'find_spec', return_value=None), \
                mock.patch.dict(os.environ), \
                mock.patch.object(module, 'environnement_idf', return_value={'IDF_PYTHON_ENV_PATH': 'venv'}), \
                mock.patch.object(module.subprocess, 'call', return_value=0) as call:
            os.environ.pop(module.RELANCE, None)
            code, _ = self.lancer('wifi')
        self.assertEqual(code, 0)
        call.assert_called_once()
        self.assertEqual(call.call_args.kwargs['env'][module.RELANCE], '1')
        self.assertEqual(self.journal(), '')  # l'outil relance journalise lui-meme

    def test_cenv_en_double_cle(self):
        self.cenv.write_text(MODULE.format(base='esp32s3').replace('room = Cuisine', 'room = Cuisine\nroom = Salon'),
                             encoding='utf-8')
        code, sortie = self.lancer('regle')
        self.assertEqual(code, 1)
        self.assertIn('echec :', sortie)
        self.assertIn("'room'", sortie)
        self.assertIn("| regle | echec : esp32s3-rdc-cuisine.cenv : ", self.journal())

    def test_flash_cable_sans_effacement(self):
        self.cenv.write_text(MODULE.format(base='esp32s3').replace('adresse =', 'adresse = 192.168.100.200'),
                             encoding='utf-8')
        with mock.patch.object(module, 'flasher_cable', return_value='192.168.100.200') as cable, \
                mock.patch.object(module, '_sauvegarde_auto') as sauvegarde:
            ordre = mock.Mock()
            ordre.attach_mock(sauvegarde, 'sauvegarde')
            ordre.attach_mock(cable, 'cable')
            code, sortie = self.lancer('flash', '--cable', '--oui')
        self.assertEqual(code, 0, sortie)
        self.assertEqual([c[0] for c in ordre.mock_calls], ['sauvegarde', 'cable'])
        self.assertEqual(cable.call_args.kwargs, {'effacer': False})
        self.assertIn('| flash | flash par cable', self.journal())

    def test_cable_et_premier_ensemble(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            self.lancer('flash', '--cable', '--premier')

    def test_env_en_motif_glob(self):
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie):
            self.assertEqual(module.main(['esp32s3-*', 'regle']), 1)
        self.assertIn('echec : nom d env invalide', sortie.getvalue())
