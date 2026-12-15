import tempfile, unittest
from unittest import mock
from pathlib import Path

from outils_espresense.commun.cenv import lire_cenv
from outils_espresense.configurateur.ecriture import differentiel, ecrire, empreinte, lire, rendre, verifier

RACINE = Path(__file__).resolve().parents[2]
MODELE = RACINE / 'modules' / 'base' / 'esp32s3-base.cenv'
CUISINE = RACINE / 'modules' / 'rdc' / 'cuisine' / 'esp32s3-rdc-cuisine.cenv'


def sections_de(chemin: Path) -> dict:
    c = lire_cenv(chemin)
    return {'module': [('base', c.base), ('port', c.port), ('etage', c.etage), ('local', c.local)],
            'compilation': list(c.compilation.items()), 'reglages': list(c.reglages.items()),
            'wifi': list(c.wifi.items())}


def ligne(texte: str, debut: str) -> str:
    return next(l for l in texte.splitlines() if l.startswith(debut))


class TestEcriture(unittest.TestCase):
    def test_remplace_en_gardant_le_commentaire(self):
        avant = lire(MODELE)
        s = sections_de(MODELE)
        s['reglages'] = [(k, 'Salon' if k == 'room' else v) for k, v in s['reglages']]
        apres = rendre(avant, s)
        room = ligne(apres, 'room')
        self.assertIn('= Salon', room)
        self.assertIn('; nom de la piece', room)
        self.assertEqual(ligne(apres, 'room').index(';'), ligne(avant, 'room').index(';'))  # colonne gardee
        self.assertEqual(apres.splitlines()[:4], avant.splitlines()[:4])  # en-tete intact
        self.assertEqual(len(apres.splitlines()), len(avant.splitlines()))

    def test_garde_les_fins_de_ligne(self):
        avant = lire(MODELE)
        self.assertIn('\r\n', avant)  # copie de travail Windows (autocrlf)
        s = sections_de(MODELE)
        s['reglages'].append(('max_dist', '5'))
        apres = rendre(avant, s)
        self.assertEqual(apres.count('\n'), apres.count('\r\n'))
        unix = rendre(avant.replace('\r\n', '\n'), s)
        self.assertNotIn('\r', unix)

    def test_ajoute_et_retire(self):
        texte = ('[module]\nbase = esp32s3\nport =\netage = rdc\nlocal = salon\nadresse = @secret:adresse_x ; rempli\n'
                 '\n[compilation]\nA = 1\nB = 2\n\n[reglages]\nroom = Salon\n\n[wifi]\nssid = @secret:s\nmdp = @secret:m\n')
        s = {'module': [('base', 'esp32s3'), ('port', 'COM3'), ('etage', 'rdc'), ('local', 'salon')],
             'compilation': [('B', '2')], 'reglages': [('room', 'Salon'), ('max_dist', '5')],
             'wifi': [('ssid', '@secret:s'), ('mdp', '@secret:m')]}
        apres = rendre(texte, s)
        self.assertIn('adresse = @secret:adresse_x ; rempli\n', apres)
        self.assertIn('port = COM3\n', apres)
        self.assertNotIn('A = 1', apres)
        self.assertIn('[reglages]\nroom = Salon\nmax_dist = 5\n\n[wifi]', apres)

    def test_rien_a_changer(self):
        for chemin in (MODELE, CUISINE):
            with self.subTest(chemin=chemin.name):
                avant = lire(chemin)
                self.assertEqual(rendre(avant, sections_de(chemin)), avant)
                self.assertEqual(differentiel(avant, avant, 'a', 'b'), '')

    def test_verifier_relit_par_lire_cenv(self):
        verifier(lire(CUISINE), 'esp32s3-rdc-cuisine')
        with self.assertRaises(ValueError):
            verifier(lire(CUISINE), 'esp32-rdc-cuisine')  # env qui ne commence pas par sa base
        with self.assertRaises(ValueError):
            verifier(lire(CUISINE).replace('[wifi]', '[autre]'), 'esp32s3-rdc-cuisine')

    def test_ecrire_nouveau_dossier_et_renommage(self):
        with tempfile.TemporaryDirectory() as d:
            neuf = Path(d) / 'modules' / 'rdc' / 'salon' / 'esp32s3-rdc-salon.cenv'
            texte = lire(MODELE)
            ecrire(neuf, texte, None)
            self.assertEqual(lire(neuf), texte)
            (neuf.parent / 'journal.md').write_text('journal', encoding='utf-8')
            autre = neuf.with_name('esp32-rdc-salon.cenv')
            ecrire(autre, texte, neuf)
            self.assertFalse(neuf.exists())
            self.assertEqual(lire(autre), texte)
            self.assertEqual((neuf.parent / 'journal.md').read_text(encoding='utf-8'), 'journal')
            self.assertEqual(sorted(p.name for p in neuf.parent.iterdir()), ['esp32-rdc-salon.cenv', 'journal.md'])

    def test_replace_en_echec_sans_tmp(self):
        with tempfile.TemporaryDirectory() as d:
            chemin = Path(d) / 'esp32s3-rdc-salon.cenv'
            chemin.write_text('avant', encoding='utf-8')
            with mock.patch('os.replace', side_effect=PermissionError('verrouille')):
                with self.assertRaises(OSError):
                    ecrire(chemin, 'apres', None)
            self.assertEqual(sorted(p.name for p in Path(d).iterdir()), ['esp32s3-rdc-salon.cenv'])
            self.assertEqual(chemin.read_text(encoding='utf-8'), 'avant')

    def test_ancien_verrouille_rend_l_etat_d_origine(self):
        with tempfile.TemporaryDirectory() as d:
            ancien = Path(d) / 'esp32s3-rdc-salon.cenv'
            ancien.write_text('avant', encoding='utf-8')
            vrai = Path.unlink

            def unlink(self, *a, **k):
                if self == ancien:
                    raise PermissionError('verrouille')
                return vrai(self, *a, **k)
            with mock.patch.object(Path, 'unlink', autospec=True, side_effect=unlink):
                with self.assertRaises(OSError):
                    ecrire(ancien.with_name('esp32-rdc-salon.cenv'), 'apres', ancien)
            self.assertEqual(sorted(p.name for p in Path(d).iterdir()), ['esp32s3-rdc-salon.cenv'])
            self.assertEqual(ancien.read_text(encoding='utf-8'), 'avant')

    def test_differentiel(self):
        diff = differentiel('room = A\nport =\n', 'room = B\nport =\n', 'modules/x.cenv', 'modules/y.cenv')
        self.assertIn('--- modules/x.cenv', diff)
        self.assertIn('+++ modules/y.cenv', diff)
        self.assertIn('-room = A', diff)
        self.assertIn('+room = B', diff)
        self.assertNotIn('\r', differentiel('a\r\n', 'b\r\n', 'x', 'y'))

    def test_empreinte(self):
        self.assertEqual(empreinte('a'), empreinte('a'))
        self.assertNotEqual(empreinte('a\n'), empreinte('a\r\n'))
        self.assertEqual(len(empreinte('')), 64)


if __name__ == '__main__':
    unittest.main()
