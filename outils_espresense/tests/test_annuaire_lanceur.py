import os, subprocess, sys, tempfile, time, unittest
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

    def test_repond_sans_invite_refuse(self):
        self.l.lance(py(f"import time; time.sleep(1); input('Appliquer ? {MARQUEUR}')"))
        with self.assertRaises(ValueError):  # reponse avant l'invite : refusee, pas mise en tampon
            self.l.repond(True)
        self.assertTrue(attendre(lambda: self.l.etat()['attend']))
        self.l.repond(False)
        with self.assertRaises(ValueError):  # double clic : la seconde reponse est refusee
            self.l.repond(True)

    def test_arrete_pendant_confirmation(self):
        self.l.lance(py(f"input('Appliquer ? {MARQUEUR}')"))
        self.assertTrue(attendre(lambda: self.l.etat()['attend']))
        self.l.arrete()
        e = self.l.etat()
        self.assertFalse(e['en_cours'] or e['attend'])

    def test_console_sans_caractere_coupe(self):
        # 80001 octets : la fenetre de 64 Ko commence au milieu d'un é
        self.l.lance(py("import sys; sys.stdout.write('é' * 40000 + 'x')"))
        self.assertTrue(self.fini())
        self.assertNotIn('\ufffd', self.l.etat()['console'])

    def orphelin(self):
        """Commande qui lance un petit-enfant de 60 s puis meurt : rend le PID du petit-enfant."""
        self.l.lance(py("import subprocess, sys; p = subprocess.Popen([sys.executable, '-c', 'import time; "
                        "time.sleep(60)']); print('petit', p.pid)"))
        self.assertTrue(attendre(lambda: 'petit' in self.l.etat()['console']))
        self.assertTrue(attendre(lambda: self.l._proc.poll() is not None))
        return int(self.l.etat()['console'].split()[-1])

    def test_arrete_petit_enfant_orphelin(self):
        petit = self.orphelin()
        self.assertTrue(self.l.etat()['en_cours'])  # module.py mort, mais son petit-enfant tient encore le port
        self.l.arrete()
        self.assertFalse(self.l.etat()['en_cours'])
        self.assertTrue(attendre(lambda: not pid_vivant(petit), 5))

    def test_fermer_tue_le_job(self):
        petit = self.orphelin()
        self.l.fermer()
        self.assertTrue(attendre(lambda: not pid_vivant(petit), 5))

    def test_etat_montre_le_journal(self):
        journal = Path(self.tmp.name) / 'build_outil.log'
        journal.write_text('ancien build', encoding='utf-8')
        os.utime(journal, (time.time() - 60, time.time() - 60))
        code = f"import time; time.sleep(0.5); open(r'{journal}', 'w', encoding='utf-8').write('[12/1227] Building C object'); time.sleep(30)"
        self.l.lance(py(code), journal=journal)
        self.assertEqual(self.l.etat()['journal'], '')  # journal d'un build precedent : pas montre
        self.assertTrue(attendre(lambda: '[12/1227]' in self.l.etat()['journal']))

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
