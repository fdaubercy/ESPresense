"""Bancs du relais du journal TCP (6053) vers syslog UDP : trames, decoupage, coupures, recepteur absent."""
import contextlib, io, socket, threading, time, unittest

from outils_espresense.syslog.relais import LIGNE_MAX, Relais, decouper, severite, trame
from outils_espresense.tests.faux_journal import FauxJournal

ENV = 'esp32s3-rdc-cuisine'


class TestFonctions(unittest.TestCase):
    def test_severite(self):
        for ligne, attendu in (('E (12) wifi: x', 3), ('[ERROR] No DS sensors found', 3), ('W (12) wifi: x', 4),
                               ('I (12) wifi: x', 6), ('D (12) wifi: x', 7), ('V (12) wifi: x', 7),
                               ('Erreur sans prefixe', 6), ('120 New | x', 6)):
            self.assertEqual(severite(ligne), attendu, ligne)

    def test_trame(self):
        self.assertEqual(trame(ENV, 'E (12) wifi: é'),
                         b'<131>1 - esp32s3-rdc-cuisine espresense - - - E (12) wifi: \xc3\xa9')

    def test_decouper(self):
        self.assertEqual(decouper(b'un\r\n\r\ndeux\nres'), (['un', 'deux'], b'res'))
        lignes, reste = decouper(b'caf\xc3')
        self.assertEqual((lignes, reste), ([], b'caf\xc3'))
        self.assertEqual(decouper(reste + b'\xa9\n'), (['café'], b''))
        self.assertEqual(decouper(b'a\xffb\n'), (['a�b'], b''))

    def test_decouper_sans_fin_de_ligne(self):
        self.assertEqual(decouper(b'x' * LIGNE_MAX), ([], b'x' * LIGNE_MAX))
        self.assertEqual(decouper(b'x' * (LIGNE_MAX + 1)), (['x' * (LIGNE_MAX + 1) + ' [coupe]'], b''))


class TestRelais(unittest.TestCase):
    def setUp(self):
        self.faux = FauxJournal()
        self.addCleanup(self.faux.fermer)
        self.udp = self.recepteur()
        self.arret = threading.Event()
        self.sortie = io.StringIO()
        r = contextlib.redirect_stdout(self.sortie)
        r.__enter__()
        self.addCleanup(r.__exit__, None, None, None)

    def recepteur(self, port=0):
        u = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        u.bind(('127.0.0.1', port))
        u.settimeout(5)
        self.addCleanup(u.close)
        return u

    def lancer(self, adresse=lambda: '127.0.0.1', port=None, attente=0.2):
        self.relais = Relais(ENV, adresse, self.udp.getsockname(), port or self.faux.port, attente)
        self.fil = threading.Thread(target=self.relais.boucler, args=(self.arret,), daemon=True)
        self.fil.start()
        self.addCleanup(self.fil.join, 5)
        self.addCleanup(self.arret.set)

    def attendre(self, condition, delai=5):
        fin = time.monotonic() + delai
        while not condition() and time.monotonic() < fin:
            time.sleep(0.01)
        self.assertTrue(condition(), self.relais.etat())

    def connecte(self, n=1):
        self.attendre(lambda: self.faux.connexions >= n and self.relais.etat()['etat'] == 'connecte')

    def test_relaye(self):
        self.lancer()
        self.connecte()
        self.faux.ecrire(b'12 New | a\r\nE (1) wi')
        self.faux.ecrire(b'fi: perte\r\n')
        self.assertEqual([self.udp.recv(2000) for _ in range(2)],
                         [trame(ENV, '12 New | a'), trame(ENV, 'E (1) wifi: perte')])
        self.attendre(lambda: self.relais.etat()['lignes'] == 2)
        e = self.relais.etat()
        self.assertEqual((e['env'], e['etat'], e['recepteur']), (ENV, 'connecte', True))
        self.assertIsNotNone(e['derniere'])
        self.assertNotIn('New', self.sortie.getvalue())

    def test_reconnexion(self):
        self.lancer()
        self.connecte()
        self.faux.ecrire(b'fin sans saut')
        self.faux.couper()
        self.assertEqual(self.udp.recv(2000), trame(ENV, 'fin sans saut'))
        self.connecte(2)
        self.faux.ecrire(b'revenu\n')
        self.assertEqual(self.udp.recv(2000), trame(ENV, 'revenu'))
        self.assertIn('coupe', self.sortie.getvalue())

    def test_pas_de_bataille(self):
        self.lancer(attente=1.5)
        self.connecte()
        autre = socket.create_connection(('127.0.0.1', self.faux.port))
        self.addCleanup(autre.close)
        self.attendre(lambda: self.relais.etat()['etat'] == 'coupe')
        time.sleep(0.7)
        self.assertEqual(self.faux.connexions, 2)  # le relais et l'autre lecteur : pas encore revenu
        self.attendre(lambda: self.faux.connexions == 3)

    def test_injoignable(self):
        self.faux.fermer()
        essais = []
        self.lancer(adresse=lambda: essais.append(1) or '127.0.0.1')
        self.attendre(lambda: len(essais) >= 3, delai=15)  # un refus local prend 2 s sous Windows
        self.assertEqual(self.relais.etat()['etat'], 'injoignable')
        self.assertEqual(self.sortie.getvalue().count('injoignable'), 1)  # un message par changement, pas par essai
        self.assertNotIn('127.0.0.1', self.sortie.getvalue())

    def test_sans_adresse_puis_connue(self):
        adresses = {}
        self.lancer(adresse=lambda: adresses['ip'])
        self.attendre(lambda: self.relais.etat()['etat'] == 'sans adresse')
        adresses['ip'] = '127.0.0.1'
        self.connecte()

    def test_recepteur_absent_puis_revenu(self):
        port = self.udp.getsockname()[1]
        self.lancer()
        self.connecte()
        self.udp.close()
        for _ in range(3):
            self.faux.ecrire(b'perdue\n')
            time.sleep(0.05)
        self.attendre(lambda: self.relais.etat()['recepteur'] is False)
        self.assertEqual(self.relais.etat()['lignes'], 0)
        self.assertEqual(self.sortie.getvalue().count('serveur syslog absent'), 1)
        u = self.recepteur(port)
        self.faux.ecrire(b'recue\n')
        self.assertEqual(u.recv(2000), trame(ENV, 'recue'))
        self.attendre(lambda: self.relais.etat()['recepteur'] and self.relais.etat()['lignes'] == 1)

    def test_arret(self):
        self.lancer(attente=60)
        self.connecte()
        self.arret.set()
        self.fil.join(2)
        self.assertFalse(self.fil.is_alive())


if __name__ == '__main__':
    unittest.main()
