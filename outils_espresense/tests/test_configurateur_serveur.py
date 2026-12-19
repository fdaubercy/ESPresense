import contextlib, http.client, io, json, shutil, socket, tempfile, threading, unittest
from pathlib import Path

from outils_espresense.annuaire import registre
from outils_espresense.commun.cenv import lire_cenv
from outils_espresense.configurateur import serveur
from outils_espresense.configurateur.ecriture import lire

RACINE = Path(__file__).resolve().parents[2]
CUISINE = 'esp32s3-rdc-cuisine'
INI = '[valeurs]\nmqtt_host = hote-de-test\nmqtt_pass = valeur-tres-secrete\nwifi_maison_ssid = reseau-de-test\n' \
      'wifi_maison_pass = mdp-wifi-de-test\ncount_ids_cuisine = id-de-test\n'


def port_libre():
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        return s.getsockname()[1]


def nouveau(local='salon', **module):
    return {'origine': None, 'empreinte': None,
            'module': {'base': 'esp32s3', 'etage': 'rdc', 'local': local, 'port': '', **module},
            'compilation': [], 'reglages': [['room', 'Salon'], ['mqtt_host', '@secret:mqtt_host'],
                                            ['mqtt_user', 'espresense'], ['mqtt_pass', '@secret:mqtt_pass'],
                                            ['auto_update', 'false']],
            'wifi': {'ssid': '@secret:wifi_maison_ssid', 'mdp': '@secret:wifi_maison_pass'}}


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.racine = Path(cls.tmp.name)
        shutil.copytree(RACINE / 'main', cls.racine / 'main', ignore=lambda d, n: [x for x in n if not x.endswith('.cpp')])

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def setUp(self):
        shutil.rmtree(self.racine / 'modules', ignore_errors=True)
        shutil.copytree(RACINE / 'modules' / 'base', self.racine / 'modules' / 'base')
        cuisine = self.racine / 'modules' / 'rdc' / 'cuisine'
        cuisine.mkdir(parents=True)
        shutil.copy(RACINE / 'modules' / 'rdc' / 'cuisine' / f'{CUISINE}.cenv', cuisine)
        self.ini = self.racine / 'valeurs.ini'
        self.ini.write_text(INI, encoding='utf-8')
        self.port = port_libre()
        self.srv = serveur.cree(self.port, self.racine, self.ini)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    def tearDown(self):
        self.srv.shutdown()
        self.srv.server_close()

    def requete(self, methode, chemin, corps=None, **entetes):
        c = http.client.HTTPConnection('127.0.0.1', self.port, timeout=10)
        entetes.setdefault('Host', f'127.0.0.1:{self.port}')
        if methode == 'POST':
            entetes.setdefault('X-Annuaire', '1')
            entetes.setdefault('Content-Type', 'application/json')
        c.request(methode, chemin, body=None if corps is None else json.dumps(corps), headers=entetes)
        r = c.getresponse()
        rendu = r.status, r.read(), dict(r.getheaders())
        c.close()
        return rendu

    def json(self, methode, chemin, corps=None, **entetes):
        code, brut, _ = self.requete(methode, chemin, corps, **entetes)
        return code, json.loads(brut)

    def fichiers(self):
        return sorted(p.relative_to(self.racine).as_posix() for p in (self.racine / 'modules').rglob('*') if p.is_file())


class TestServeur(Base):
    def test_page_servie_sans_iframe(self):
        code, corps, entetes = self.requete('GET', '/')
        self.assertEqual(code, 200)
        self.assertIn(b'<html', corps)
        self.assertEqual(entetes['X-Frame-Options'], 'DENY')

    def test_host_etranger_403(self):
        self.assertEqual(self.requete('GET', '/listes', Host=f'attaquant.example:{self.port}')[0], 403)

    def test_post_sans_en_tete_403(self):
        avant = self.fichiers()
        self.assertEqual(self.requete('POST', '/ecris', nouveau(), **{'X-Annuaire': ''})[0], 403)
        self.assertEqual(self.fichiers(), avant)

    def test_post_origine_etrangere_403(self):
        avant = self.fichiers()
        self.assertEqual(self.requete('POST', '/ecris', nouveau(), Origin='http://attaquant.example')[0], 403)
        self.assertEqual(self.fichiers(), avant)

    def test_json_trop_imbrique_400(self):
        c = http.client.HTTPConnection('127.0.0.1', self.port, timeout=10)
        c.request('POST', '/essai', body='[' * 15000, headers={'Host': f'127.0.0.1:{self.port}', 'X-Annuaire': '1',
                                                             'Content-Type': 'application/json'})
        self.assertEqual(c.getresponse().status, 400)
        c.close()

    def test_listes(self):
        code, l = self.json('GET', '/listes')
        self.assertEqual(code, 200)
        self.assertEqual(l['modeles'], ['esp32', 'esp32s3', 'esp32s3-cdc'])
        self.assertIn('wifi_maison_pass', l['secrets'])
        self.assertIn('mqtt_pass', l['sensibles'])
        self.assertNotIn('mqtt_user', l['sensibles'])
        self.assertNotIn(b'valeur-tres-secrete', self.requete('GET', '/listes')[1])

    def test_cenv_existant(self):
        code, c = self.json('GET', f'/cenv?env={CUISINE}')
        self.assertEqual(code, 200)
        self.assertEqual(c['module']['local'], 'cuisine')
        self.assertIn(['room', 'Cuisine'], c['reglages'])
        self.assertEqual(len(c['empreinte']), 64)
        self.assertEqual(self.requete('GET', '/cenv?env=inconnu')[0], 404)
        self.assertEqual(self.requete('GET', '/cenv?env=../x')[0], 400)

    def test_cenv_modele(self):
        code, c = self.json('GET', '/cenv?base=esp32s3')
        self.assertEqual(code, 200)
        self.assertEqual((c['module']['base'], c['module']['local']), ('esp32s3', ''))
        self.assertIn(['auto_update', 'false'], c['reglages'])
        self.assertIsNone(c['empreinte'])
        self.assertEqual(self.requete('GET', '/cenv?base=../x')[0], 400)

    def test_essai_nouveau_module(self):
        avant = self.fichiers()
        code, p = self.json('POST', '/essai', nouveau())
        self.assertEqual((code, p['erreurs']), (200, []))
        self.assertEqual(p['chemin'], 'modules/rdc/salon/esp32s3-rdc-salon.cenv')
        self.assertIn('--- modules/base/esp32s3-base.cenv', p['diff'])
        self.assertIn('+room        = Salon', p['diff'])
        self.assertEqual(self.fichiers(), avant)

    def test_ecris_nouveau_module(self):
        code, _ = self.json('POST', '/ecris', nouveau())
        self.assertEqual(code, 200)
        c = lire_cenv(self.racine / 'modules' / 'rdc' / 'salon' / 'esp32s3-rdc-salon.cenv')
        self.assertEqual((c.env, c.reglages['room']), ('esp32s3-rdc-salon', 'Salon'))

    def test_ecris_erreurs_400(self):
        avant = self.fichiers()
        code, p = self.json('POST', '/ecris', nouveau(local='Salon'))
        self.assertEqual(code, 400)
        self.assertIn('module.local', {e['champ'] for e in p['erreurs']})
        self.assertEqual(self.fichiers(), avant)

    def test_modifie_existant_et_empreinte_changee_409(self):
        _, c = self.json('GET', f'/cenv?env={CUISINE}')
        d = {'origine': CUISINE, 'empreinte': c['empreinte'], 'module': c['module'], 'compilation': c['compilation'],
             'reglages': [[k, 'Cuisine bis' if k == 'room' else v] for k, v in c['reglages']], 'wifi': c['wifi']}
        chemin = self.racine / 'modules' / 'rdc' / 'cuisine' / f'{CUISINE}.cenv'
        modifie = lire(chemin) + '; edite a la main\n'
        chemin.write_text(modifie, encoding='utf-8', newline='')
        self.assertEqual(self.requete('POST', '/ecris', d)[0], 409)
        self.assertEqual(lire(chemin), modifie)
        d['empreinte'] = self.json('GET', f'/cenv?env={CUISINE}')[1]['empreinte']
        self.assertEqual(self.requete('POST', '/ecris', d)[0], 200)
        self.assertEqual(lire_cenv(chemin).reglages['room'], 'Cuisine bis')
        self.assertIn('; edite a la main', lire(chemin))

    def test_cible_existante_409(self):
        avant = lire(self.racine / 'modules' / 'rdc' / 'cuisine' / f'{CUISINE}.cenv')
        code, p = self.json('POST', '/ecris', nouveau(local='cuisine'))
        self.assertEqual(code, 409)
        code, p = self.json('POST', '/ecris', nouveau(local='cuisine', base='esp32'))  # dossier deja pris
        self.assertEqual(code, 409)
        self.assertEqual(lire(self.racine / 'modules' / 'rdc' / 'cuisine' / f'{CUISINE}.cenv'), avant)
        self.assertEqual(len(list((self.racine / 'modules' / 'rdc' / 'cuisine').glob('*.cenv'))), 1)

    def test_verrouille_409(self):
        self.ini.unlink()
        avant = self.fichiers()
        code, p = self.json('POST', '/ecris', nouveau())
        self.assertEqual(code, 409)
        self.assertEqual(self.fichiers(), avant)

    def test_ecrire_desactive_a_la_frappe(self):
        # le bouton ne doit pas partir sur un differentiel que la page n'a pas encore affiche
        page = serveur.PAGE.read_text(encoding='utf-8')
        debut = page.index('function essai(')
        self.assertIn('$("ecrire").disabled = true;', page[debut:page.index('minuteur = setTimeout', debut)])

    def test_page_sans_innerHTML(self):
        self.assertNotIn('innerHTML', serveur.PAGE.read_text(encoding='utf-8'))

    def test_port_pris_code_1(self):
        sortie = io.StringIO()
        with socket.socket() as s:
            s.bind(('127.0.0.1', 0))
            with contextlib.redirect_stdout(sortie), contextlib.redirect_stderr(sortie):
                code = serveur.main(['--port', str(s.getsockname()[1])])
        self.assertEqual(code, 1)
        self.assertNotIn('Traceback', sortie.getvalue())
        self.assertEqual(len(sortie.getvalue().strip().splitlines()), 1)

    def test_nom_egal_outil_page(self):
        o = next(o for o in registre.OUTILS_PAGE if o.id == 'configurateur')
        self.assertEqual((o.nom, o.port, o.module), (serveur.NOM, serveur.PORT, 'outils_espresense.configurateur'))


if __name__ == '__main__':
    unittest.main()
