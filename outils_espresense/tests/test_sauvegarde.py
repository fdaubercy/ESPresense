import json, tempfile, unittest
from datetime import datetime, timedelta
from pathlib import Path

from outils_espresense.commun.cenv import Cenv
from outils_espresense.commun.sauvegarde import nom_sauvegarde, purger, sauvegarder
from outils_espresense.tests.faux_module import FauxModule

MAINTENANT = datetime(2026, 12, 14, 12, 0, 0)


def creer(dossier: Path, quand: datetime, origine: str) -> Path:
    f = dossier / nom_sauvegarde(origine, quand)
    f.write_text('{}', encoding='utf-8')
    return f


class TestSauvegarde(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dossier = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_nom(self):
        self.assertEqual(nom_sauvegarde('avant-flash', datetime(2026, 12, 14, 9, 5, 7)),
                         '20261214-090507_avant-flash.json')
        with self.assertRaises(ValueError):
            nom_sauvegarde('autre', MAINTENANT)

    def test_aucun_secret_ecrit(self):
        m = FauxModule()  # renvoie le SSID et le broker en clair
        try:
            cenv = Cenv('esp32s3-rdc-cuisine', self.dossier / 'esp32s3-rdc-cuisine.cenv', 'esp32s3', 'COM9', 'rdc',
                        'cuisine', m.adresse, {}, {}, {})
            secrets = {'wifi_maison_ssid': 'reseau-de-test', 'mqtt_host': 'broker-test.lan'}
            f = sauvegarder(cenv, 'manuelle', secrets, MAINTENANT)
        finally:
            m.arreter()
        texte = f.read_text(encoding='utf-8')
        self.assertEqual(f.parent, self.dossier / 'sauvegardes')
        self.assertNotIn('reseau-de-test', texte)
        self.assertNotIn('broker-test.lan', texte)
        lu = json.loads(texte)
        self.assertEqual(lu['reglages']['main']['wifi-ssid'], '@secret:wifi_maison_ssid')
        self.assertEqual(lu['reglages']['main']['room'], 'Cuisine')
        self.assertEqual(lu['modele']['chip'], 'esp32s3')
        self.assertNotIn('irk-de-test', texte)  # IRK d'un telephone : permettrait de le suivre (depot public)

    def test_meme_seconde_sans_ecrasement(self):
        m = FauxModule()
        try:
            cenv = Cenv('esp32s3-rdc-cuisine', self.dossier / 'esp32s3-rdc-cuisine.cenv', 'esp32s3', 'COM9', 'rdc',
                        'cuisine', m.adresse, {}, {}, {})
            f1 = sauvegarder(cenv, 'avant-reglage', {}, MAINTENANT)
            f2 = sauvegarder(cenv, 'avant-reglage', {}, MAINTENANT)
        finally:
            m.arreter()
        self.assertNotEqual(f1, f2)
        self.assertEqual(f2.name, nom_sauvegarde('avant-reglage', MAINTENANT + timedelta(seconds=1)))  # purgeable
        self.assertTrue(f1.exists() and f2.exists())

    def test_purge_ignore_les_noms_poses_a_la_main(self):
        poses = [self.dossier / n for n in ('copie_avant-flash.json', 'avant-test_manuelle.json', 'notes.json')]
        for f in poses:
            f.write_text('{}', encoding='utf-8')
        for i in range(8):
            creer(self.dossier, MAINTENANT - timedelta(days=200 + i), 'avant-flash')
        self.assertEqual(len(purger(self.dossier, MAINTENANT)), 3)
        self.assertTrue(all(f.exists() for f in poses))

    def test_purge_garde_manuelles(self):
        vieille = creer(self.dossier, MAINTENANT - timedelta(days=400), 'manuelle')
        for i in range(8):
            creer(self.dossier, MAINTENANT - timedelta(days=200 + i), 'avant-flash')
        purger(self.dossier, MAINTENANT)
        self.assertTrue(vieille.exists())

    def test_purge_garde_5(self):
        # 2 recentes + 6 de plus de 90 jours : on garde les 5 plus recentes ; une recente n'est jamais purgee
        recentes = [creer(self.dossier, MAINTENANT - timedelta(days=i), 'avant-reglage') for i in (1, 2)]
        vieilles = [creer(self.dossier, MAINTENANT - timedelta(days=100 + i), 'avant-flash') for i in range(6)]
        supprimees = purger(self.dossier, MAINTENANT)
        self.assertEqual(sorted(supprimees), sorted(vieilles[3:]))
        self.assertTrue(all(f.exists() for f in recentes + vieilles[:3]))
        self.assertFalse(any(f.exists() for f in vieilles[3:]))


if __name__ == '__main__':
    unittest.main()
