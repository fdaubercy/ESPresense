"""Bancs des regles de la table de partitions (commun/partitions.py), sur la vraie table de l'amont."""
import tempfile, unittest
from pathlib import Path

from outils_espresense.commun.partitions import (Partition, bornes, composer, decomposer, fin, lire_csv, table_module,
                                                 texte_csv)

RACINE = Path(__file__).resolve().parents[2]
AMONT_CSV = RACINE / 'partitions_singleapp.csv'
AMONT = lire_csv(AMONT_CSV.read_text(encoding='utf-8'))
FICHIERS = [{'nom': 'fichiers', 'sous_type': 'littlefs', 'taille_ko': 64}]


def par_nom(table):
    return {p.nom: p for p in table}


class TestCsv(unittest.TestCase):
    def test_amont_lue(self):
        self.assertEqual([p.nom for p in AMONT], ['nvs', 'otadata', 'app0', 'app1', 'eeprom', 'spiffs'])
        self.assertEqual(par_nom(AMONT)['eeprom'], Partition('eeprom', 'data', '0x99', 0x3F0000, 0x1000))
        self.assertEqual(fin(AMONT), 0x400000)

    def test_aller_retour(self):
        self.assertEqual(lire_csv(texte_csv(AMONT)), AMONT)

    def test_lignes_refusees(self):
        for ligne in ('a,data,nvs,0x9000', 'a,data,nvs,,0x5000,', 'a,data,nvs,0x9000,20K,',
                      'a,data,nvs,0x9000,0x5000,encrypted'):
            with self.subTest(ligne), self.assertRaises(ValueError):
                lire_csv(ligne)


class TestComposer(unittest.TestCase):
    def test_table_de_l_amont(self):
        self.assertEqual(composer(AMONT, 4, 1920, []), AMONT)

    def test_16_mo(self):
        t = composer(AMONT, 16, 1920, FICHIERS)
        self.assertEqual(t[:6], AMONT)
        self.assertEqual(t[6], Partition('fichiers', 'data', 'littlefs', 0x400000, 12288 * 1024))
        self.assertEqual(fin(t), 0x1000000)

    def test_derniere_prend_le_reste(self):
        t = composer(AMONT, 8, 1920, [{'nom': 'a', 'sous_type': 'fat', 'taille_ko': 128}, FICHIERS[0]])
        self.assertEqual([(p.nom, p.debut, p.taille) for p in t[6:]],
                         [('a', 0x400000, 0x20000), ('fichiers', 0x420000, 0x3E0000)])

    def test_spiffs_ne_bouge_pas_jusqu_a_1984(self):
        t = par_nom(composer(AMONT, 16, 1984, FICHIERS))
        self.assertEqual((t['app1'].debut, t['app1'].taille), (0x200000, 0x1F0000))
        self.assertEqual((t['eeprom'], t['spiffs']), (par_nom(AMONT)['eeprom'], par_nom(AMONT)['spiffs']))

    def test_spiffs_suit_au_dela(self):
        t = par_nom(composer(AMONT, 16, 2048, FICHIERS))
        self.assertEqual([t[n].debut for n in ('eeprom', 'spiffs', 'fichiers')], [0x410000, 0x411000, 0x420000])

    def test_refus(self):
        a = FICHIERS[0]
        cas = {'application trop petite': (16, 1856, [a]), 'pas de 64 Ko': (16, 1921, [a]), '32 Mo': (32, 1920, [a]),
               '16 Mo sans ajout': (16, 1920, []), 'ajout sans place': (4, 1920, [a]),
               'applications trop grandes': (4, 2048, []), 'nom pris': (16, 1920, [{**a, 'nom': 'spiffs'}]),
               'nom invalide': (16, 1920, [{**a, 'nom': 'é,x'}]), 'nom trop long': (16, 1920, [{**a, 'nom': 'x' * 17}]),
               'sous-type': (16, 1920, [{**a, 'sous_type': 'ota_0'}]),
               'taille nulle': (16, 1920, [{**a, 'nom': 'b', 'taille_ko': 0}, a]),
               'plus de place': (16, 1920, [{**a, 'nom': 'b', 'taille_ko': 12288}, a])}
        for nom, args in cas.items():
            with self.subTest(nom), self.assertRaises(ValueError):
                composer(AMONT, *args)

    def test_decomposer(self):
        for flash, app, ajouts in ((4, 1920, []), (4, 1984, []), (16, 2048, FICHIERS),
                                   (8, 1920, [{'nom': 'a', 'sous_type': 'coredump', 'taille_ko': 64}, FICHIERS[0]])):
            with self.subTest((flash, app)):
                t = composer(AMONT, flash, app, ajouts)
                d = decomposer(AMONT, t)
                self.assertEqual((d['flash_mo'], d['app_ko'], len(d['ajouts'])), (flash, app, len(ajouts)))
                self.assertEqual(composer(AMONT, **d), t)

    def test_bornes(self):
        # (plus grande taille d'application, plus grande taille de chaque ajout) ; chaque borne doit etre acceptee
        self.assertEqual(bornes(AMONT, 4, 1920, []), (1984, []))
        a = {'nom': 'a', 'sous_type': 'fat', 'taille_ko': 128}
        app_max, (a_max, _) = bornes(AMONT, 16, 1920, [a, FICHIERS[0]])
        self.assertEqual((app_max, a_max), (8000, 12224))
        composer(AMONT, 16, app_max, [a, FICHIERS[0]])
        composer(AMONT, 16, 1920, [{**a, 'taille_ko': a_max}, FICHIERS[0]])
        for app, taille in ((app_max + 64, 128), (1920, a_max + 64)):
            with self.assertRaises(ValueError):
                composer(AMONT, 16, app, [{**a, 'taille_ko': taille}, FICHIERS[0]])


class TestTableModule(unittest.TestCase):
    def lire(self, texte):
        with tempfile.TemporaryDirectory() as d:
            if texte is not None:
                (Path(d) / 'partitions.csv').write_text(texte, encoding='utf-8')
            return table_module(Path(d), AMONT_CSV)

    def test_absente(self):
        self.assertIsNone(self.lire(None))

    def test_presente(self):
        t = composer(AMONT, 16, 1920, FICHIERS)
        self.assertEqual(self.lire(texte_csv(t)), t)

    def test_retouchee_a_la_main(self):
        bon = texte_csv(composer(AMONT, 16, 1920, FICHIERS))
        for avant, apres in (('0x3F1000', '0x3E1000'), ('spiffs,   data', 'reglages, data'), ('0xC00000', '0xB00000')):
            with self.subTest(avant), self.assertRaisesRegex(ValueError, 'partitions.csv'):
                self.assertIn(avant, bon)
                self.lire(bon.replace(avant, apres))
        with self.assertRaisesRegex(ValueError, 'partitions.csv'):
            self.lire('')


if __name__ == '__main__':
    unittest.main()
