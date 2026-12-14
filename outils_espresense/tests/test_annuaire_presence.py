import json, os, subprocess, sys, tempfile, unittest
from pathlib import Path

from outils_espresense.annuaire import presence


class TestPresence(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def fiche(self, pid, debut):
        (self.d / '7999.json').write_text(json.dumps({'nom': 'faux', 'port': 7999, 'pid': pid, 'debut': debut}),
                                          encoding='utf-8')

    def test_fiche_vivante(self):
        f = presence.ecrire_fiche(self.d, 'faux', 7999)
        self.assertEqual(f.name, '7999.json')
        fiches = presence.lire_fiches(self.d)
        self.assertEqual(fiches['faux']['pid'], os.getpid())
        self.assertTrue(presence.fiche_vivante(fiches['faux']))

    def test_pid_mort_supprime(self):
        p = subprocess.Popen([sys.executable, '-c', 'pass'])
        p.wait()
        self.fiche(p.pid, '2099-01-01T00:00:00')
        self.assertEqual(presence.lire_fiches(self.d), {})
        self.assertFalse((self.d / '7999.json').exists())

    def test_pid_reutilise_refuse(self):
        self.fiche(os.getpid(), '2000-01-01T00:00:00')  # ce processus est ne bien apres la fiche : ce n'est pas le sien
        self.assertFalse(presence.fiche_vivante(presence.lire_fiches(self.d)['faux']))

    def test_fiche_illisible_ignoree(self):
        (self.d / '7998.json').write_text('{pas du json', encoding='utf-8')
        self.assertEqual(presence.lire_fiches(self.d), {})


if __name__ == '__main__':
    unittest.main()
