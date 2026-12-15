"""Bancs du contenu des etiquettes QR : MAC lue dans la sortie d'arp, lignes et manques selon ce que le module rend.

Part du vrai .cenv de la cuisine (lecture seule) ; /json du faux module = celui du firmware (serializeInfo,
main/HttpWebServer.cpp:68 : room, board, firm ; ver seulement avec -DFW_VERSION). IP et MAC factices.
"""
import dataclasses
import unittest
from pathlib import Path

from outils_espresense.commun.cenv import lire_cenv
from outils_espresense.commun.module_http import ModuleInjoignable
from outils_espresense.etiquettes.contenu import etiquette, mac_arp

CENV = lire_cenv(Path(__file__).resolve().parents[2] / 'modules' / 'rdc' / 'cuisine' / 'esp32s3-rdc-cuisine.cenv')
SECRETS = {'adresse_esp32s3-rdc-cuisine': '192.168.100.200'}
# sortie de `arp -a` de Windows en francais (cp850 decode avec errors='replace')
ARP = ('\r\nInterface�: 192.168.100.3 --- 0x18\r\n'
       '  Adresse Internet      Adresse physique      Type\r\n'
       '  192.168.100.200       aa-bb-cc-dd-ee-ff     dynamique\r\n'
       '  192.168.100.20        11-22-33-44-55-66     dynamique\r\n')
JSON_REEL = {'room': 'Cuisine', 'board': 'esp32s3', 'firm': 'esp32s3-rdc-cuisine'}


def json_de(rendu):
    def lire(ip):
        assert ip == '192.168.100.200', ip
        return rendu
    return lire


def jamais(ip):
    raise AssertionError('arp appele alors que le module ne repond pas')


class TestMacArp(unittest.TestCase):
    def test_mac_arp(self):
        self.assertEqual(mac_arp(ARP, '192.168.100.200'), 'AA:BB:CC:DD:EE:FF')
        self.assertEqual(mac_arp(ARP, '192.168.100.20'), '11:22:33:44:55:66')
        self.assertIsNone(mac_arp(ARP, '192.168.100.2'))  # sous-chaine de .20 et .200 : pas de MAC empruntee
        self.assertIsNone(mac_arp('Aucune entr�e ARP trouv�e.\r\n', '192.168.100.200'))
        self.assertIsNone(mac_arp('', '192.168.100.200'))
        # entree invalide (resolution ARP en cours) : jamais de MAC inventee ; une entree valide plus loin compte
        invalide = '  192.168.100.200       00-00-00-00-00-00     invalide\r\n'
        self.assertIsNone(mac_arp(invalide, '192.168.100.200'))
        self.assertEqual(mac_arp(invalide + ARP, '192.168.100.200'), 'AA:BB:CC:DD:EE:FF')
        self.assertIsNone(mac_arp('  192.168.100.200       ff-ff-ff-ff-ff-ff     statique\r\n', '192.168.100.200'))


class TestEtiquette(unittest.TestCase):
    def test_complet(self):
        e = etiquette(CENV, SECRETS, json_de({**JSON_REEL, 'ver': 'v4.1.0'}), lambda ip: ARP)
        self.assertEqual(e['env'], 'esp32s3-rdc-cuisine')
        self.assertEqual(e['lignes'], [['Module', 'esp32s3-rdc-cuisine'], ['Piece', 'Cuisine'],
                                       ['IP', '192.168.100.200'], ['MAC', 'AA:BB:CC:DD:EE:FF'], ['Version', 'v4.1.0']])
        self.assertEqual(e['texte'], 'Module : esp32s3-rdc-cuisine\nPiece : Cuisine\nIP : 192.168.100.200\n'
                                     'MAC : AA:BB:CC:DD:EE:FF\nVersion : v4.1.0')
        self.assertEqual(e['manque'], [])

    def test_piece_du_module(self):
        e = etiquette(CENV, SECRETS, json_de({**JSON_REEL, 'room': 'Salon'}), lambda ip: ARP)
        self.assertIn(['Piece', 'Salon'], e['lignes'])  # le module dit ou il est, pas le .cenv

    def test_sans_version(self):
        e = etiquette(CENV, SECRETS, json_de(JSON_REEL), lambda ip: ARP)
        self.assertEqual([l[0] for l in e['lignes']], ['Module', 'Piece', 'IP', 'MAC'])
        self.assertEqual(len(e['manque']), 1)
        self.assertIn('FW_VERSION', e['manque'][0])

    def test_sans_mac(self):
        e = etiquette(CENV, SECRETS, json_de(JSON_REEL), lambda ip: '')
        self.assertNotIn('MAC', [l[0] for l in e['lignes']])
        self.assertTrue(any('ARP' in m for m in e['manque']))

    def test_injoignable(self):
        def muet(ip):
            raise ModuleInjoignable(f'{ip} injoignable')
        e = etiquette(CENV, SECRETS, muet, jamais)
        self.assertEqual(e['lignes'], [['Module', 'esp32s3-rdc-cuisine'], ['Piece', 'Cuisine'],
                                       ['IP', '192.168.100.200']])
        self.assertTrue(any('injoignable' in m for m in e['manque']))

    def test_occupe(self):
        def occupe(ip):  # /json rend 429 quand il sert deja une requete : _requete leve RuntimeError
            raise RuntimeError(f'{ip}/json : HTTP 429 Too Many Requests')
        e = etiquette(CENV, SECRETS, occupe, jamais)
        self.assertEqual([l[0] for l in e['lignes']], ['Module', 'Piece', 'IP'])

    def test_reponse_inattendue(self):
        # {} (corps vide) ou pas un objet (un autre appareil a repris l'IP) : ce n'est pas le module, donc pas sa MAC
        for rendu in ({}, [], 'bonjour', 3, None):
            e = etiquette(CENV, SECRETS, json_de(rendu), jamais)
            self.assertEqual([l[0] for l in e['lignes']], ['Module', 'Piece', 'IP'], rendu)
            self.assertTrue(any('inattendue' in m for m in e['manque']), rendu)

    def test_sans_piece(self):
        c = dataclasses.replace(CENV, reglages={})
        e = etiquette(c, SECRETS, json_de({'room': '', 'firm': 'x', 'ver': 'v1'}), lambda ip: ARP)
        self.assertNotIn('Piece', [l[0] for l in e['lignes']])
        self.assertTrue(any('piece' in m for m in e['manque']))

    def test_sans_adresse(self):
        e = etiquette(dataclasses.replace(CENV, adresse=''), SECRETS, jamais, jamais)
        self.assertEqual(e['lignes'], [['Module', 'esp32s3-rdc-cuisine'], ['Piece', 'Cuisine']])
        self.assertEqual(len(e['manque']), 1)

    def test_verrouille(self):
        e = etiquette(CENV, None, jamais, jamais)
        self.assertNotIn('IP', [l[0] for l in e['lignes']])
        self.assertTrue(any('verrouille' in m for m in e['manque']))

    def test_secret_absent(self):
        e = etiquette(CENV, {}, jamais, jamais)
        self.assertNotIn('IP', [l[0] for l in e['lignes']])
        self.assertEqual(len(e['manque']), 1)


if __name__ == '__main__':
    unittest.main()
