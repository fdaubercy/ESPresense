import subprocess, sys, tempfile, time, unittest
from pathlib import Path

from outils_espresense.annuaire.lanceur import MARQUEUR, Lanceur, Occupe


def py(code):
    return [sys.executable, '-u', '-c', code]


def attendre(condition, delai=10.0):
    fin = time.monotonic() + delai
    while time.monotonic() < fin:
        if condition():
            return True
        time.sleep(0.05)
    return False


def pid_vivant(pid):
    sortie = subprocess.run(['tasklist', '/FI', f'PID eq {pid}', '/NH'], capture_output=True, text=True).stdout
    return str(pid) in sortie


class TestLanceur(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.l = Lanceur(Path(self.tmp.name))

    def tearDown(self):
        self.l.fermer()
        self.tmp.cleanup()

    def fini(self):
        return attendre(lambda: not self.l.etat()['en_cours'])

    def test_console_et_code(self):
        self.l.lance(py("print('bonjour é'); raise SystemExit(3)"))
        self.assertTrue(self.fini())
        e = self.l.etat()
        self.assertIn('bonjour é', e['console'])
        self.assertEqual(e['code'], 3)

    def test_une_seule_commande(self):
        self.l.lance(py('import time; time.sleep(30)'))
        with self.assertRaises(Occupe):
            self.l.lance(py('pass'))

    def test_nouvelle_commande_apres_la_fin(self):
        self.l.lance(py("print('un')"))
        self.assertTrue(self.fini())
        self.l.lance(py("print('deux')"))
        self.assertTrue(self.fini())
        self.assertNotIn('un', self.l.etat()['console'])

    def test_reponse_par_entree_standard(self):
        self.l.lance(py(f"print('room : a -> b'); r = input('Appliquer ? {MARQUEUR}'); print('recu', r)"))
        self.assertTrue(attendre(lambda: self.l.etat()['attend']))
        self.assertIn('room : a -> b', self.l.etat()['console'])
        self.l.repond(True)
        self.assertFalse(self.l.etat()['attend'])  # plus de boutons pendant que la commande lit la reponse
        self.assertTrue(self.fini())
        self.assertIn('recu o', self.l.etat()['console'])
        self.assertEqual(self.l.etat()['code'], 0)

    def test_repond_sans_commande(self):
        with self.assertRaises(ValueError):
            self.l.repond(False)

    def test_arrete_tout_l_arbre(self):
        enfant = "import subprocess, sys, time; p = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)']); " \
                 "print('petit', p.pid); time.sleep(60)"
        self.l.lance(py(enfant))
        self.assertTrue(attendre(lambda: 'petit' in self.l.etat()['console']))
        petit = int(self.l.etat()['console'].split()[-1])
        self.l.arrete()
        self.assertFalse(self.l.etat()['en_cours'])
        self.assertTrue(attendre(lambda: not pid_vivant(petit), 5))


if __name__ == '__main__':
    unittest.main()
