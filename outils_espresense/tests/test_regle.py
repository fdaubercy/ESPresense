import json, tempfile, unittest
from datetime import datetime
from pathlib import Path

from outils_espresense.commun.cenv import Cenv
from outils_espresense.module import journaliser, regler
from outils_espresense.tests.faux_module import FauxModule

SECRETS = {'mqtt_host': 'broker-maison.lan', 'mqtt_pass': 'mdp-mqtt-test'}
REGLAGES = {'room': 'Cuisine2', 'mqtt_host': '@secret:mqtt_host', 'mqtt_user': 'espresense',
            'mqtt_pass': '@secret:mqtt_pass'}


class TestRegle(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.m = FauxModule()  # room Cuisine, broker-test.lan
        self.cenv = Cenv('esp32s3-rdc-cuisine', Path(self.tmp.name) / 'esp32s3-rdc-cuisine.cenv', 'esp32s3', 'COM9',
                         'rdc', 'cuisine', self.m.adresse, {}, dict(REGLAGES), {})
        self.affiche = []

    def tearDown(self):
        self.m.arreter()
        self.tmp.cleanup()

    def confirmer(self, reponse):
        def f(texte):
            self.affiche.append(texte)
            return reponse
        return f

    def posts(self):
        return [(chemin, corps) for methode, chemin, corps in self.m.requetes if methode == 'POST']

    def test_dry_puis_ecrit(self):
        regler(self.cenv, SECRETS, self.confirmer(False))
        self.assertEqual([c for c, _ in self.posts()], ['/json/template?dry'])  # refus : rien d'ecrit
        regler(self.cenv, SECRETS, self.confirmer(True))
        self.assertEqual([c for c, _ in self.posts()][1:], ['/json/template?dry', '/json/template'])
        self.assertIn('room : Cuisine -> Cuisine2', self.affiche[0])
        self.assertIn('@secret:mqtt_host', self.affiche[0])
        self.assertNotIn('broker-maison.lan', ''.join(self.affiche))
        # sauvegarde avant-reglage, apres la confirmation seulement
        self.assertEqual(len(list((Path(self.tmp.name) / 'sauvegardes').glob('*_avant-reglage.json'))), 1)

    def test_mots_de_passe_a_part(self):
        regler(self.cenv, SECRETS, self.confirmer(True), mdp=True)
        posts = self.posts()
        for chemin, corps in posts:
            if chemin.startswith('/json/template'):
                envoye = json.loads(corps)['settings']
                self.assertNotIn('mqtt_user', envoye)
                self.assertNotIn('mqtt_pass', envoye)
        self.assertIn(('/wifi/main', b'mqtt_user=espresense&mqtt_pass=mdp-mqtt-test'), posts)
        self.assertNotIn('mdp-mqtt-test', ''.join(self.affiche))
        # sans --mdp : jamais envoyes (le module les renvoie masques, on ne sait pas s'ils ont change)
        self.m.requetes.clear()
        regler(self.cenv, SECRETS, self.confirmer(True))
        self.assertNotIn('/wifi/main', [c for c, _ in self.posts()])

    def test_rien_a_faire(self):
        self.cenv.reglages = {'room': 'Cuisine', 'mqtt_user': 'espresense'}
        self.assertEqual(regler(self.cenv, SECRETS, self.confirmer(True)), 'rien a changer')
        self.assertEqual([c for c, _ in self.posts()], ['/json/template?dry'])
        self.assertEqual(self.affiche, [])

    def test_types_du_firmware(self):
        # configparser ne rend que des chaines : auto_update = false doit partir en booleen JSON
        from outils_espresense.commun.cenv import lire_cenv
        base = lire_cenv(Path('modules/base/esp32s3-base.cenv'))
        self.cenv.reglages = base.reglages  # room vide dans le modele : ni envoyee ni videe sur le module
        regler(self.cenv, SECRETS, self.confirmer(True))
        envoye = json.loads([c for m, ch, c in self.m.requetes if ch == '/json/template?dry'][0])['settings']
        self.assertIs(envoye['auto_update'], False)
        self.assertNotIn('room', envoye)
        self.assertIn('auto_update : True -> False', self.affiche[0])

    def test_reglage_json(self):
        # leds lu en chaine dans le .cenv : le firmware refuse une chaine (SettingsTemplate.h:169)
        self.cenv.reglages = {'leds': '[{"type":"grb","pin":48,"count":1,"control":"status"}]'}
        regler(self.cenv, SECRETS, self.confirmer(True))
        modele = json.loads([c for m, ch, c in self.m.requetes if ch == '/json/template?dry'][0])
        self.assertEqual(modele['chip'], 'esp32s3')  # une broche change : sans chip le firmware refuse
        envoye = modele['settings']
        self.assertEqual(envoye['leds'], [{'type': 'grb', 'pin': 48, 'count': 1, 'control': 'status'}])
        self.cenv.reglages = {'leds': '[{"type":"grb"'}
        with self.assertRaisesRegex(ValueError, 'leds : JSON invalide'):
            regler(self.cenv, SECRETS, self.confirmer(True))

    def test_cles_vides_ignorees(self):
        # ref_rssi vide : le firmware refuse "" pour un nombre (settingFromJson : expected an integer)
        self.cenv.reglages = {'room': '', 'ref_rssi': '', 'mqtt_user': 'espresense'}
        self.assertEqual(regler(self.cenv, SECRETS, self.confirmer(True)), 'rien a changer')
        self.assertEqual(self.m.pages['main']['room'], 'Cuisine')

    def test_redemarrage_coupe_pendant_la_reponse(self):
        # mots de passe seuls : redemarrage demande ; le vrai module redemarre parfois avant de repondre
        self.m.redemarrage = 'coupe'
        self.cenv.reglages = {'room': 'Cuisine', 'mqtt_user': 'espresense', 'mqtt_pass': '@secret:mqtt_pass'}
        self.assertEqual(regler(self.cenv, SECRETS, self.confirmer(True), mdp=True),
                         '0 reglage(s) change(s), mots de passe envoyes')
        self.assertIn('/restart', [c for c, _ in self.posts()])

    def test_journal_sans_secret(self):
        journaliser(self.cenv.chemin, 'regle', 'broker-maison.lan joint', SECRETS, datetime(2026, 12, 14, 9, 5))
        journaliser(self.cenv.chemin, 'compile', '1551264 octets', SECRETS, datetime(2026, 12, 14, 9, 6))
        texte = (Path(self.tmp.name) / 'journal.md').read_text(encoding='utf-8')
        self.assertEqual(texte, '- 2026-12-14 09:05 | regle | @secret:mqtt_host joint\n'
                                '- 2026-12-14 09:06 | compile | 1551264 octets\n')


if __name__ == '__main__':
    unittest.main()
