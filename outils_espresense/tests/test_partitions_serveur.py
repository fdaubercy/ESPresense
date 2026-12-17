"""Bancs de la page des partitions (port 8650) : depot temporaire bati sur la vraie table de l'amont."""
import http.client, json, shutil, socket, tempfile, threading, unittest
from pathlib import Path

from outils_espresense.annuaire import registre
from outils_espresense.commun.partitions import lire_csv, table_module
from outils_espresense.partitions import serveur
from outils_espresense.tests.test_cenv import MODULE, ecrit

RACINE = Path(__file__).resolve().parents[2]
ENV = 'esp32s3-rdc-cuisine'
FICHIERS = {'nom': 'fichiers', 'sous_type': 'littlefs', 'taille_ko': 64}


def port_libre():
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        return s.getsockname()[1]


class TestServeur(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.racine = Path(self.tmp.name)
        shutil.copy(RACINE / 'partitions_singleapp.csv', self.racine)
        self.csv = ecrit(self.racine, f'modules/rdc/cuisine/{ENV}.cenv', MODULE.format(base='esp32s3')).parent / \
            'partitions.csv'
        self.port = port_libre()
        self.srv = serveur.cree(self.port, self.racine)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    def tearDown(self):
        self.srv.shutdown()
        self.srv.server_close()
        self.tmp.cleanup()

    def requete(self, methode, chemin, corps=None, **entetes):
        c = http.client.HTTPConnection('127.0.0.1', self.port, timeout=10)
        entetes = {'Host': f'127.0.0.1:{self.port}', **({'X-Annuaire': '1'} if methode == 'POST' else {}), **entetes}
        c.request(methode, chemin, None if corps is None else json.dumps(corps), entetes)
        r = c.getresponse()
        rendu = r.status, r.read(), dict(r.getheaders())
        c.close()
        return rendu

    def json(self, *args, **entetes):
        code, brut, _ = self.requete(*args, **entetes)
        return code, json.loads(brut)

    def essai(self, chemin='/essai', flash=16, app=1920, ajouts=(FICHIERS,), **plus):
        return self.json('POST', chemin, {'env': ENV, 'flash_mo': flash, 'app_ko': app, 'ajouts': list(ajouts), **plus})

    def ecrire(self, **forme):
        _, t = self.json('GET', f'/table?env={ENV}')
        return self.essai('/ecris', empreinte=t['empreinte'], **forme)

    def test_page_et_modules(self):
        code, corps, entetes = self.requete('GET', '/')
        self.assertEqual((code, entetes['X-Frame-Options']), (200, 'DENY'))
        self.assertIn(b'<html', corps)
        self.assertEqual(self.json('GET', '/modules'), (200, [{'env': ENV, 'etage': 'rdc', 'local': 'cuisine'}]))

    def test_module_sans_table(self):
        code, t = self.json('GET', f'/table?env={ENV}')
        self.assertEqual((code, t['amont'], t['forme'], t['erreur']),
                         (200, True, {'flash_mo': 4, 'app_ko': 1920, 'ajouts': []}, None))
        self.assertEqual(self.json('GET', '/table?env=esp32-cave-x')[0], 404)
        self.assertEqual(self.json('GET', '/table?env=..%2Fx')[0], 400)

    def test_essai_n_ecrit_rien(self):
        code, r = self.essai()
        self.assertEqual((code, r['erreur'], r['action'], r['alertes']), (200, None, 'ecrire', []))
        self.assertEqual(r['table'][-1], {'nom': 'fichiers', 'sous_type': 'littlefs', 'debut': 0x400000,
                                          'taille': 0xC00000})
        self.assertIn('+fichiers, data, littlefs, 0x400000, 0xC00000,', r['diff'])
        self.assertEqual((r['app_min'], r['app_max'], r['ajouts_max']), (1920, 8064, [12288]))
        self.assertFalse(self.csv.exists())

    def test_ecrit_modifie_puis_supprime(self):
        self.assertEqual(self.ecrire()[0], 200)
        self.assertEqual(table_module(self.csv.parent, self.racine / 'partitions_singleapp.csv')[-1].nom, 'fichiers')
        self.assertFalse(self.json('GET', f'/table?env={ENV}')[1]['amont'])
        self.assertEqual(self.essai()[1]['action'], 'rien')
        self.assertEqual(self.ecrire(app=1984)[0], 200)
        self.assertEqual(lire_csv(self.csv.read_text(encoding='utf-8'))[2].taille, 1984 * 1024)
        code, r = self.ecrire(flash=4, ajouts=())
        self.assertEqual((code, r['action']), (200, 'supprimer'))
        self.assertFalse(self.csv.exists())

    def test_empreinte_perimee(self):
        _, t = self.json('GET', f'/table?env={ENV}')
        self.ecrire()
        avant = self.csv.read_bytes()
        self.assertEqual(self.essai('/ecris', app=1984, empreinte=t['empreinte'])[0], 409)
        self.assertEqual(self.essai('/ecris', app=1984)[0], 409)
        self.assertEqual(self.csv.read_bytes(), avant)

    def test_regle_non_tenue(self):
        code, r = self.essai(app=1856)
        self.assertEqual((code, r['table'], r['action']), (200, [], 'rien'))
        self.assertIn('1920', r['erreur'])
        self.assertEqual(self.ecrire(app=1856)[0], 400)
        self.assertFalse(self.csv.exists())

    def test_requete_mal_typee(self):
        for plus in ({'flash': '16'}, {'flash': True}, {'app': 1920.5}, {'ajouts': ['x']}, {'app': None},
                     {'ajouts': [{**FICHIERS, 'nom': 3}]}, {'ajouts': [{**FICHIERS, 'taille_ko': '64'}]},
                     {'ajouts': [FICHIERS] * 50}):
            with self.subTest(plus):
                self.assertEqual(self.essai(**plus)[0], 400)
        self.assertEqual(self.json('POST', '/essai', {'env': 3})[0], 400)

    def test_alerte_quand_spiffs_bouge(self):
        _, r = self.essai(app=2048)
        self.assertEqual(len(r['alertes']), 1)
        self.assertIn('flash --cable » refusera', r['alertes'][0])
        self.ecrire(app=2048)  # ecrite mais peut-etre pas encore flashee : l'alerte reste
        self.assertEqual(len(self.essai(app=2048)[1]['alertes']), 1)
        self.assertEqual(len(self.essai()[1]['alertes']), 1)  # retour a la place d'origine : il bouge aussi

    def test_minimum_releve_par_le_binaire(self):
        binaire = self.racine / 'build' / ENV / 'espresense.bin'
        binaire.parent.mkdir(parents=True)
        binaire.write_bytes(bytes(1921 * 1024))
        _, r = self.essai()
        self.assertEqual(r['app_min'], 1984)
        self.assertIn('1921', r['erreur'])
        self.assertIsNone(self.essai(app=1984)[1]['erreur'])
        self.assertIsNone(self.essai(flash=4, ajouts=())[1]['erreur'])  # revenir a l'amont reste possible

    def test_table_retouchee_a_la_main(self):
        self.csv.write_text('n,importe,quoi,0x0,0x1,\n', encoding='utf-8')
        _, t = self.json('GET', f'/table?env={ENV}')
        self.assertIn('partitions.csv', t['erreur'])
        self.assertEqual(t['forme']['flash_mo'], 4)
        self.assertEqual(self.ecrire()[0], 200)  # la page la remplace, le diff montre l'ancien texte
        self.csv.write_text('n,importe,quoi,0x0,0x1,\n', encoding='utf-8')
        self.assertIn('-n,importe', self.essai()[1]['diff'])

    def test_table_hors_utf8(self):
        self.csv.write_bytes(b'\xff\xfe\x00')
        code, t = self.json('GET', f'/table?env={ENV}')
        self.assertEqual((code, t['amont']), (200, False))
        self.assertIn('partitions.csv', t['erreur'])
        self.assertEqual(self.ecrire()[0], 200)

    def test_etranger_refuse(self):
        self.assertEqual(self.requete('GET', '/', Host='exemple.fr')[0], 403)
        self.assertEqual(self.requete('POST', '/essai', {}, Origin='http://exemple.fr')[0], 403)
        self.assertEqual(self.requete('POST', '/ecris', {}, **{'X-Annuaire': '0'})[0], 403)

    def test_tuile_de_l_annuaire(self):
        (o,) = [o for o in registre.OUTILS_PAGE if o.id == 'partitions']
        self.assertEqual((o.nom, o.port, o.module), (serveur.NOM, serveur.PORT, 'outils_espresense.partitions'))


if __name__ == '__main__':
    unittest.main()
