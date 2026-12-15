import contextlib, http.client, io, json, os, socket, sys, tempfile, threading, time, unittest
from pathlib import Path
from unittest import mock

from outils_espresense.annuaire import acces as ac, presence, registre, serveur
from outils_espresense.annuaire.acces import Acces
from outils_espresense.annuaire.lanceur import Lanceur
from outils_espresense.tests.test_cenv import MODULE, ecrit

ENV = 'esp32s3-rdc-cuisine'


def port_libre():
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        return s.getsockname()[1]


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = Path(self.tmp.name)
        ecrit(d, f'modules/rdc/cuisine/{ENV}.cenv', MODULE.format(base='esp32s3'))
        self.lanceur = Lanceur(d / 'donnees')
        self.acces = Acces(port_libre(), local=True)
        self.srv = serveur.cree(self.acces.port, self.lanceur, self.acces, racine=d)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    def tearDown(self):
        self.lanceur.fermer()
        self.srv.shutdown()
        self.srv.server_close()
        self.tmp.cleanup()

    def requete(self, methode, chemin, corps=None, **entetes):
        c = http.client.HTTPConnection('127.0.0.1', self.acces.port, timeout=10)
        entetes.setdefault('Host', f'127.0.0.1:{self.acces.port}')
        if methode == 'POST':
            entetes.setdefault('X-Annuaire', '1')
            entetes.setdefault('Content-Type', 'application/json')
        c.request(methode, chemin, body=None if corps is None else json.dumps(corps), headers=entetes)
        r = c.getresponse()
        rendu = r.status, r.read(), dict(r.getheaders())
        c.close()
        return rendu


class TestServeur(Base):
    def test_page_servie(self):
        code, corps, _ = self.requete('GET', '/')
        self.assertEqual(code, 200)
        self.assertIn(b'<html', corps)

    def test_etat_et_modules(self):
        code, corps, _ = self.requete('GET', '/etat')
        self.assertEqual((code, json.loads(corps)['annuaire']), (200, 'espresense'))
        code, corps, _ = self.requete('GET', '/modules')
        self.assertEqual(json.loads(corps), [{'env': ENV, 'etage': 'rdc', 'local': 'cuisine'}])

    def test_host_etranger_403(self):
        self.assertEqual(self.requete('GET', '/etat', Host=f'attaquant.example:{self.acces.port}')[0], 403)

    def test_post_sans_en_tete_403(self):
        self.assertEqual(self.requete('POST', '/arrete', {}, **{'X-Annuaire': ''})[0], 403)

    def test_post_origine_etrangere_403(self):
        self.assertEqual(self.requete('POST', '/arrete', {}, Origin='http://attaquant.example')[0], 403)

    def test_post_origine_locale_200(self):
        self.assertEqual(self.requete('POST', '/arrete', {}, Origin=f'http://127.0.0.1:{self.acces.port}')[0], 200)

    def test_json_trop_imbrique_400(self):
        c = http.client.HTTPConnection('127.0.0.1', self.acces.port, timeout=10)
        c.request('POST', '/lance', body='[' * 4000, headers={'Host': f'127.0.0.1:{self.acces.port}', 'X-Annuaire': '1',
                                                            'Content-Type': 'application/json'})
        self.assertEqual(c.getresponse().status, 400)
        c.close()

    def test_lance_parametre_refuse_400(self):
        code, corps, _ = self.requete('POST', '/lance', {'env': ENV, 'action': 'efface', 'option': False})
        self.assertEqual(code, 400)
        self.assertIn('action', json.loads(corps)['erreur'])

    def test_corps_trop_gros_413(self):
        self.assertEqual(self.requete('POST', '/lance', {'env': 'x' * 5000})[0], 413)

    def test_corps_reel_trop_gros_413(self):
        for _ in range(3):  # le RST d'un corps non vide n'efface la reponse que de temps en temps
            self.assertEqual(self.requete('POST', '/lance', {'env': 'x' * 2_000_000})[0], 413)

    def test_page_interdite_en_iframe(self):
        _, _, entetes = self.requete('GET', '/')
        self.assertEqual(entetes['X-Frame-Options'], 'DENY')
        self.assertIn("frame-ancestors 'none'", entetes['Content-Security-Policy'])

    def test_lance_env_non_texte_400(self):
        self.assertEqual(self.requete('POST', '/lance', {'env': [], 'action': 'compile'})[0], 400)

    def test_content_length_geant_413(self):
        c = http.client.HTTPConnection('127.0.0.1', self.acces.port, timeout=10)
        c.putrequest('POST', '/lance', skip_host=True)
        for k, v in (('Host', f'127.0.0.1:{self.acces.port}'), ('X-Annuaire', '1'), ('Content-Length', '9' * 5000)):
            c.putheader(k, v)
        c.endheaders()
        self.assertEqual(c.getresponse().status, 413)
        c.close()

    def test_lance_origine_etrangere_rien_lance(self):
        corps = {'env': ENV, 'action': 'compile', 'option': False}
        self.assertEqual(self.requete('POST', '/lance', corps, Origin='http://attaquant.example')[0], 403)
        self.assertEqual(self.requete('POST', '/lance', corps, **{'X-Annuaire': ''})[0], 403)
        self.assertEqual((self.lanceur.etat()['commande'], self.lanceur.etat()['en_cours']), ('', False))

    def test_lance_occupe_409(self):
        self.lanceur.lance([sys.executable, '-c', 'import time; time.sleep(30)'])
        self.assertEqual(self.requete('POST', '/lance', {'env': ENV, 'action': 'compile', 'option': False})[0], 409)


class TestDistant(Base):
    """Client d'un autre appareil : est_local remplace (le banc ne dispose que de la boucle locale)."""

    def setUp(self):
        super().setUp()
        p = mock.patch.object(ac, 'est_local', return_value=False)
        p.start()
        self.addCleanup(p.stop)

    def test_distant_sans_jeton_403(self):
        self.assertEqual(self.requete('GET', '/etat', Host=f'192.168.0.2:{self.acces.port}')[0], 403)

    def test_distant_jeton_faux_403(self):
        self.assertEqual(self.requete('GET', '/?jeton=faux')[0], 403)

    def test_distant_jeton_pose_cookie_303(self):
        code, _, entetes = self.requete('GET', f'/?jeton={self.acces.jeton}&x=1')
        self.assertEqual(code, 303)
        self.assertEqual(entetes['Location'], '/?x=1')
        self.assertIn('HttpOnly', entetes['Set-Cookie'])
        self.assertIn('SameSite=Strict', entetes['Set-Cookie'])

    def test_distant_cookie_ouvre(self):
        cookie = f'{self.acces.cookie}={self.acces.jeton}'
        self.assertEqual(self.requete('GET', '/etat', Cookie=cookie)[0], 200)
        self.assertEqual(self.requete('GET', '/etat', Cookie=f'{self.acces.cookie}=faux')[0], 403)

    def test_distant_post_origine_de_son_hote(self):
        cookie, hote = f'{self.acces.cookie}={self.acces.jeton}', f'192.168.0.2:{self.acces.port}'
        self.assertEqual(self.requete('POST', '/arrete', {}, Cookie=cookie, Host=hote, Origin=f'http://{hote}')[0], 200)
        self.assertEqual(self.requete('POST', '/arrete', {}, Cookie=cookie, Host=hote,
                                      Origin='http://attaquant.example')[0], 403)

    def test_post_distant_avec_corps_403(self):
        for _ in range(3):
            self.assertEqual(self.requete('POST', '/lance', {'env': 'x' * 4000}, Host=f'192.168.0.2:{self.acces.port}')[0], 403)

    def test_distant_sans_jeton_rien_lance(self):
        corps = {'env': ENV, 'action': 'compile', 'option': False}
        self.assertEqual(self.requete('POST', '/lance', corps, Host=f'192.168.0.2:{self.acces.port}')[0], 403)
        self.assertEqual((self.lanceur.etat()['commande'], self.lanceur.etat()['en_cours']), ('', False))

    def test_distant_etat_sans_liens_reseau(self):
        cookie = f'{self.acces.cookie}={self.acces.jeton}'
        self.assertEqual(json.loads(self.requete('GET', '/etat', Cookie=cookie)[1])['liens_reseau'], [])


class TestOutilPage(unittest.TestCase):
    """Genre « outil a page » : l'annuaire lance un outil qui sert sa propre page et depose sa fiche de presence."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        p = mock.patch.dict(os.environ, {'OUTILS_ESPRESENSE_DOSSIER': self.tmp.name})  # herite par l'outil lance
        p.start()
        self.addCleanup(p.stop)
        self.port_outil = port_libre()
        outil = registre.OutilPage('faux', 'Faux outil', 'aide', 'outils_espresense.tests.faux_outil', self.port_outil)
        self.acces = Acces(port_libre(), local=True)
        self.srv = serveur.cree(self.acces.port, Lanceur(Path(self.tmp.name)), self.acces, outils=[outil])
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    def tearDown(self):
        self.srv.fermer()
        self.srv.shutdown()
        self.srv.server_close()
        self.tmp.cleanup()

    requete = Base.requete

    def outil(self):
        [o] = json.loads(self.requete('GET', '/outils')[1])
        return o

    def attendre(self, etat):
        fin = time.monotonic() + 15
        while time.monotonic() < fin and self.outil()['etat'] != etat:
            time.sleep(0.1)
        return self.outil()

    def test_lance_ouvre_arrete(self):
        self.assertEqual(self.outil()['etat'], 'arrete')
        self.assertEqual(self.requete('POST', '/outil/lance', {'id': 'faux'})[0], 200)
        o = self.attendre('marche')
        self.assertEqual((o['etat'], o['lien'], o['peut_arreter']), ('marche', f'http://127.0.0.1:{self.port_outil}/', True))
        c = http.client.HTTPConnection('127.0.0.1', self.port_outil, timeout=5)
        c.request('GET', '/')
        self.assertIn(b'faux outil', c.getresponse().read())
        c.close()
        self.assertEqual(self.requete('POST', '/outil/lance', {'id': 'faux'})[0], 409)  # deja en marche
        self.assertEqual(self.requete('POST', '/outil/arrete', {'id': 'faux'})[0], 200)
        self.assertEqual(self.attendre('arrete')['etat'], 'arrete')

    def test_id_inconnu_400(self):
        self.assertEqual(self.requete('POST', '/outil/lance', {'id': 'autre'})[0], 400)
        self.assertEqual(self.requete('POST', '/outil/lance', {'id': ['faux']})[0], 400)

    def test_arret_d_un_outil_lance_ailleurs_409(self):
        presence.ecrire_fiche(presence.dossier_presence(Path(self.tmp.name)), 'Faux outil', self.port_outil)
        o = self.outil()
        self.assertEqual((o['etat'], o['lance_ailleurs'], o['peut_arreter']), ('marche', True, False))
        self.assertEqual(self.requete('POST', '/outil/arrete', {'id': 'faux'})[0], 409)


class TestMain(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        p = mock.patch.dict(os.environ, {'OUTILS_ESPRESENSE_DOSSIER': self.tmp.name})
        p.start()
        self.addCleanup(p.stop)
        self.addCleanup(self.tmp.cleanup)

    def lancer(self, *args):
        sortie = io.StringIO()
        with contextlib.redirect_stdout(sortie), mock.patch.object(serveur.webbrowser, 'open') as ouvre:
            code = serveur.main(list(args))
        return code, sortie.getvalue(), ouvre

    def test_second_lancement_ouvre_la_page(self):
        acces = Acces(port_libre(), local=True)
        lanceur = Lanceur(Path(self.tmp.name))
        srv = serveur.cree(acces.port, lanceur, acces)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            code, sortie, ouvre = self.lancer('--port', str(acces.port))
        finally:
            srv.shutdown()
            srv.server_close()
        self.assertEqual(code, 0)
        ouvre.assert_called_once_with(f'http://127.0.0.1:{acces.port}/')

    def test_port_hors_plage_sans_trace(self):
        for port in ('70000', '0'):
            erreur = io.StringIO()
            with contextlib.redirect_stderr(erreur), self.assertRaises(SystemExit) as fin:
                self.lancer('--port', port)
            self.assertEqual(fin.exception.code, 2)
            self.assertNotIn('Traceback', erreur.getvalue())

    def test_port_pris_par_un_autre_code_1(self):
        with socket.socket() as s:
            s.bind(('127.0.0.1', 0))
            code, sortie, ouvre = self.lancer('--port', str(s.getsockname()[1]))
        self.assertEqual(code, 1)
        self.assertNotIn('Traceback', sortie)
        self.assertEqual(len(sortie.strip().splitlines()), 1)
        ouvre.assert_not_called()


if __name__ == '__main__':
    unittest.main()
