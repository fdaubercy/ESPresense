"""Tuile Module : l'annuaire lance le vrai module.py et lui repond par l'entree standard."""
import contextlib, io, sys, tempfile, time, unittest
from pathlib import Path
from unittest import mock

from outils_espresense import module
from outils_espresense.annuaire.lanceur import MARQUEUR, Lanceur
from outils_espresense.tests.faux_module import FauxModule
from outils_espresense.tests.test_cenv import RACINE, ecrit

ENV = 'esp32s3-rdc-cuisine'
# module.py dans un sous-processus, avec DEPOT et INI dans le dossier temporaire du banc
ENFANT = ("import sys; from pathlib import Path; from unittest import mock; from outils_espresense import module; "
          "d = Path(sys.argv[1]); p = mock.patch.object(module, 'DEPOT', d); p.start(); "
          "q = mock.patch.object(module, 'INI', d / 'secrets' / 'valeurs.ini'); q.start(); "
          f"sys.exit(module.main(['{ENV}', 'regle']))")


def attendre(condition, delai=20.0):
    fin = time.monotonic() + delai
    while time.monotonic() < fin:
        if condition():
            return True
        time.sleep(0.05)
    return False


class TestTuileModule(unittest.TestCase):
    def test_marqueur_egal_invite_de_module(self):
        invites = []
        with contextlib.redirect_stdout(io.StringIO()), \
                mock.patch('builtins.input', side_effect=lambda invite: invites.append(invite) or 'n'):
            module.demander('room : a -> b')
        self.assertTrue(invites[0].endswith(MARQUEUR))


class TestRegleParLeLanceur(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        self.m = FauxModule()  # room Cuisine
        modele = (RACINE / 'modules/base/esp32s3-base.cenv').read_text(encoding='utf-8')
        modele = modele.replace('adresse =', f'adresse = {self.m.adresse}', 1).replace('room        =', 'room = Cuisine2', 1)
        ecrit(self.d, f'modules/rdc/cuisine/{ENV}.cenv', modele)
        ecrit(self.d, 'secrets/valeurs.ini', '[valeurs]\nmqtt_host = broker-test.lan\nmqtt_pass = mdp-mqtt-test\n')
        self.l = Lanceur(self.d / 'donnees')

    def tearDown(self):
        self.l.fermer()
        self.m.arreter()
        self.tmp.cleanup()

    def ecritures(self):
        return [c for methode, c, _ in self.m.requetes if methode == 'POST' and c != '/json/template?dry']

    def regle(self, oui):
        self.l.lance([sys.executable, '-u', '-c', ENFANT, str(self.d)])
        self.assertTrue(attendre(lambda: self.l.etat()['attend']), self.l.etat()['console'])
        self.assertIn('room : Cuisine -> Cuisine2', self.l.etat()['console'])
        self.assertEqual(self.ecritures(), [])  # differentiel affiche avant toute ecriture
        self.l.repond(oui)
        self.assertTrue(attendre(lambda: not self.l.etat()['en_cours']))
        self.assertEqual(self.l.etat()['code'], 0, self.l.etat()['console'])

    def test_annuler_puis_appliquer(self):
        self.regle(False)
        self.assertIn('annule', self.l.etat()['console'])
        self.assertEqual(self.ecritures(), [])
        self.regle(True)
        self.assertIn('/json/template', self.ecritures())
        self.assertNotIn('broker-test.lan', self.l.etat()['console'])


if __name__ == '__main__':
    unittest.main()
