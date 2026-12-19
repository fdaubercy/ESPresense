import json, socket, time, unittest
from urllib.parse import parse_qsl

from outils_espresense.commun.module_http import (ModuleCoupe, ModuleInjoignable, appliquer_modele, ecrire, essayer_modele,
                                                  lire_modele, lire_reglages)
from outils_espresense.tests.faux_module import FauxModule


class TestModuleHttp(unittest.TestCase):
    def setUp(self):
        self.m = FauxModule()

    def tearDown(self):
        self.m.arreter()

    def test_lit_trois_pages(self):
        r = lire_reglages(self.m.adresse)
        self.assertEqual(set(r), {'main', 'extras', 'hardware'})
        self.assertEqual(r['main']['room'], 'Cuisine')

    def test_lit_modele(self):
        self.assertEqual(lire_modele(self.m.adresse)['chip'], 'esp32s3')

    def test_essai_ne_fait_que_dry(self):
        changes = essayer_modele(self.m.adresse, {'room': 'Salon'})
        self.assertEqual(changes, [{'key': 'room', 'from': 'Cuisine', 'to': 'Salon'}])
        methode, chemin, corps = self.m.requetes[-1]
        self.assertEqual((methode, chemin), ('POST', '/json/template?dry'))
        self.assertEqual(json.loads(corps), {'chip': 'esp32s3', 'settings': {'room': 'Salon'}})

    def test_applique_rend_le_redemarrage(self):
        self.assertTrue(appliquer_modele(self.m.adresse, {'room': 'Salon'}))
        self.assertEqual(self.m.requetes[-1][1], '/json/template')

    def test_applique_coupe_par_le_redemarrage(self):
        for mode in ('coupe', 'muet'):  # le firmware redemarre avant ou pendant sa reponse
            with self.subTest(mode=mode):
                self.m.redemarrage = mode
                self.assertTrue(appliquer_modele(self.m.adresse, {'room': f'Salon-{mode}'}))

    def test_ecrit_seulement_les_cles(self):
        ecrire(self.m.adresse, 'main', {'mqtt_pass': 'x y&z'})
        methode, chemin, corps = self.m.requetes[-1]
        self.assertEqual((methode, chemin), ('POST', '/wifi/main'))
        self.assertEqual(dict(parse_qsl(corps.decode())), {'mqtt_pass': 'x y&z'})

    def test_injoignable(self):
        s = socket.socket(); s.bind(('127.0.0.1', 0)); port = s.getsockname()[1]; s.close()
        debut = time.monotonic()
        with self.assertRaises(ModuleInjoignable) as e:
            lire_modele(f'127.0.0.1:{port}')
        self.assertNotIsInstance(e.exception, ModuleCoupe)
        with self.assertRaises(ModuleInjoignable):  # module absent : jamais pris pour un redemarrage
            appliquer_modele(f'127.0.0.1:{port}', {'room': 'Salon'})
        self.assertLess(time.monotonic() - debut, 6)


if __name__ == '__main__':
    unittest.main()
