import unittest

from outils_espresense.commun.improv import envoyer_wifi, lire_trames, trame_etat, trame_wifi

# main/SerialImprovPackets.cpp : BuildStateResponse(0x04, false), 11 octets (test/test_native_improv)
ETAT_PROVISIONNE = b'IMPROV\x01\x01\x01\x04' + bytes([(sum(b'IMPROV') + 1 + 1 + 1 + 4) & 0xFF])


def rpc_url(url: bytes) -> bytes:
    # BuildRPCResponse(0x02, url, true)
    p = b'IMPROV\x01\x04' + bytes([3 + len(url), 0x02, 1 + len(url), len(url)]) + url
    return p + bytes([sum(p) & 0xFF])


class TestImprov(unittest.TestCase):
    def test_entete_et_somme(self):
        t = trame_etat()
        self.assertEqual(t[:6], b'IMPROV')
        self.assertEqual(t[6], 1)       # version
        self.assertEqual(t[7], 0x03)    # RPC_Command
        self.assertEqual(t[9], 0x02)    # Request_State
        self.assertEqual(t[-1], sum(t[:-1]) & 0xFF)

    def test_trame_wifi_longueurs(self):
        t = trame_wifi('ssid-test', 'mot-de-passe')
        self.assertEqual(t[8], 2 + 1 + 9 + 1 + 12)  # commande, longueur des donnees, puis les deux champs
        self.assertEqual(t[9], 0x01)    # Command_Wifi
        self.assertEqual(t[10], 1 + 9 + 1 + 12)
        self.assertEqual(t[11], 9)
        self.assertEqual(t[12:21], b'ssid-test')
        self.assertEqual(t[21], 12)
        self.assertEqual(t[22:34], b'mot-de-passe')
        self.assertEqual(len(t), 9 + t[8] + 1)  # le firmware lit la somme a l'octet 9 + longueur
        self.assertEqual(t[-1], sum(t[:-1]) & 0xFF)
        with self.assertRaises(ValueError):
            trame_wifi('', 'x')
        with self.assertRaises(ValueError):  # rpcData du firmware : 128 octets
            trame_wifi('s' * 32, 'm' * 100)

    def test_lit_etat_provisionne(self):
        flux = b'[Improv] RPC response 2\r\n' + ETAT_PROVISIONNE + b'\n' + rpc_url(b'http://10.0.0.42')
        self.assertEqual(lire_trames(flux), [{'type': 0x01, 'etat': 0x04},
                                             {'type': 0x04, 'commande': 0x02, 'textes': ['http://10.0.0.42']}])

    def test_trame_tronquee_ignoree(self):
        p = b'IMPROV\x01\x04\x05\x02\x09\x05ab'  # longueurs internes plus grandes que les donnees
        self.assertEqual(lire_trames(p + bytes([sum(p) & 0xFF])), [])

    def test_somme_fausse_ignoree(self):
        self.assertEqual(lire_trames(ETAT_PROVISIONNE[:-1] + b'\x00'), [])


ETAT_PROVISIONNEMENT = b'IMPROV\x01\x01\x01\x03' + bytes([(sum(b'IMPROV') + 1 + 1 + 1 + 3) & 0xFF])


class FauxPort:
    """Port serie scripte : `flux` est servi par morceaux de `morceau` octets ; `reponse` part a chaque demande d'etat."""

    def __init__(self, flux=b'', reponse=b'', meurt_apres_wifi=False, morceau=100):
        self.flux, self.reponse, self.meurt, self.morceau, self.ecrit = flux, reponse, meurt_apres_wifi, morceau, []

    @property
    def in_waiting(self):
        if self.meurt and self.ecrit:
            raise OSError('port disparu')  # SerialException derive d'OSError
        return min(len(self.flux), self.morceau)

    def read(self, n):
        lu, self.flux = self.flux[:n], self.flux[n:]
        return lu

    def write(self, octets):
        if self.meurt and self.ecrit:
            raise OSError('port disparu')
        self.ecrit.append(octets)
        if octets == trame_etat():
            self.flux += self.reponse

    def close(self):
        pass


class TestEnvoyerWifi(unittest.TestCase):
    def test_usb_natif_port_perdu_au_redemarrage(self):
        # carte -cdc : le port disparait avant que l'etat 0x03 soit lu ; c'est le redemarrage, pas une panne
        ports = [FauxPort(meurt_apres_wifi=True), FauxPort(reponse=ETAT_PROVISIONNE + rpc_url(b'http://10.0.0.42'))]
        url = envoyer_wifi('COM9', 'ssid-test', 'mot-de-passe', 10, ouvrir=lambda port: ports.pop(0))
        self.assertEqual(url, 'http://10.0.0.42')

    def test_long_journal_de_demarrage(self):
        # plusieurs Ko de journal ; la reponse RPC tombe a cheval sur deux lectures
        journal = b'[boot] ' * 600
        port = FauxPort(flux=ETAT_PROVISIONNEMENT + journal,
                        reponse=b'x' * 250 + ETAT_PROVISIONNE + rpc_url(b'http://10.0.0.42'), morceau=256)
        self.assertEqual(envoyer_wifi('COM9', 'ssid-test', 'mot-de-passe', 10, ouvrir=lambda p: port),
                         'http://10.0.0.42')


if __name__ == '__main__':
    unittest.main()
