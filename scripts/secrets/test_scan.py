# Banc de scan.py : depot git temporaire, aucune vraie valeur secrete. Lancer : python scripts/secrets/test_scan.py
import os, subprocess, sys, tempfile, unittest

SCAN = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scan.py')
FAUX = 'motdepasse-de-test-42'


def git(depot, *a):
    subprocess.run(['git', '-C', depot, *a], check=True, capture_output=True)


class TestScan(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = self.tmp.name
        git(self.d, 'init', '-q')
        os.makedirs(os.path.join(self.d, 'secrets'))
        self.ecrit('secrets/valeurs.ini', f'[valeurs]\nmqtt_pass = {FAUX}\nmqtt_port = 1883\nvide =\n')
        self.ecrit('.gitattributes', 'secrets/** filter=git-crypt diff=git-crypt -text\n')

    def tearDown(self):
        self.tmp.cleanup()

    def ecrit(self, chemin, texte):
        with open(os.path.join(self.d, chemin), 'w', encoding='utf-8') as f:
            f.write(texte)

    def scan(self, *args):
        env = dict(os.environ, SCAN_DEPOT=self.d, SCAN_SANS_VOISIN='1', PYTHONIOENCODING='utf-8')
        r = subprocess.run([sys.executable, SCAN, *args], capture_output=True, text=True, encoding='utf-8', env=env)
        return r.returncode, r.stdout

    def test_fichier_propre(self):
        self.ecrit('a.txt', 'rien a voir\n')
        git(self.d, 'add', 'a.txt')
        self.assertEqual(self.scan('--index')[0], 0)

    def test_valeur_connue_refusee_sans_affichage(self):
        self.ecrit('a.txt', f'url = mqtt://x:{FAUX}@h\n')
        git(self.d, 'add', 'a.txt')
        code, sortie = self.scan('--index')
        self.assertEqual(code, 1)
        self.assertIn('a.txt:1 : valeur secrète connue', sortie)
        self.assertNotIn(FAUX, sortie)

    def test_valeur_courte_ignoree(self):
        self.ecrit('a.txt', 'port 1883\n')
        git(self.d, 'add', 'a.txt')
        self.assertEqual(self.scan('--index')[0], 0)

    def test_secret_non_chiffre_dans_index(self):
        # le depot temporaire n'a pas le filtre git-crypt configure : le blob indexe reste en clair
        git(self.d, 'add', 'secrets/valeurs.ini')
        code, sortie = self.scan('--index')
        self.assertEqual(code, 1)
        self.assertIn('secrets/valeurs.ini : NON CHIFFRÉ', sortie)
        self.assertNotIn(FAUX, sortie)

    def test_motif_cle_google(self):
        self.ecrit('a.txt', 'cle AIza' + 'B' * 35 + '\n')
        git(self.d, 'add', 'a.txt')
        self.assertEqual(self.scan('--index')[0], 1)


if __name__ == '__main__':
    r = unittest.main(exit=False, verbosity=1).result
    print('VERT' if r.wasSuccessful() else 'ROUGE')
    sys.exit(0 if r.wasSuccessful() else 1)
