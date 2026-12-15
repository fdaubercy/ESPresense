import unittest
from pathlib import Path

from outils_espresense.configurateur.formulaire import valider

RACINE = Path(__file__).resolve().parents[2]
NOMS = {'mqtt_host', 'mqtt_pass', 'wifi_maison_ssid', 'wifi_maison_pass'}
CONNUES = ['valeur-tres-secrete']


def requete(**sur):
    d = {'origine': None, 'empreinte': None,
         'module': {'base': 'esp32s3', 'etage': 'rdc', 'local': 'salon', 'port': 'COM9'},
         'compilation': [],
         'reglages': [['room', 'Salon'], ['mqtt_host', '@secret:mqtt_host'], ['mqtt_user', 'espresense'],
                      ['mqtt_pass', '@secret:mqtt_pass'], ['auto_update', 'false']],
         'wifi': {'ssid': '@secret:wifi_maison_ssid', 'mdp': '@secret:wifi_maison_pass'}}
    for cle, val in sur.items():
        if isinstance(val, dict) and isinstance(d.get(cle), dict):
            d[cle] = {**d[cle], **val}
        else:
            d[cle] = val
    return d


def champs(erreurs):
    return {e['champ'] for e in erreurs}


class TestFormulaire(unittest.TestCase):
    def test_env_calcule(self):
        env, sections, erreurs = valider(requete(), RACINE, NOMS, CONNUES)
        self.assertEqual(erreurs, [])
        self.assertEqual(env, 'esp32s3-rdc-salon')
        self.assertEqual(sections['module'], [('base', 'esp32s3'), ('port', 'COM9'), ('etage', 'rdc'), ('local', 'salon')])
        self.assertEqual(sections['reglages'][0], ('room', 'Salon'))
        self.assertEqual(sections['wifi'], [('ssid', '@secret:wifi_maison_ssid'), ('mdp', '@secret:wifi_maison_pass')])

    def test_refuse_base_lieu_local(self):
        for module, champ in [({'base': 'esp99'}, 'module.base'), ({'etage': 'grenier'}, 'module.etage'),
                              ({'local': 'Salon'}, 'module.local'), ({'local': 'a-b'}, 'module.local'),
                              ({'local': ''}, 'module.local')]:
            with self.subTest(module=module):
                _, _, erreurs = valider(requete(module=module), RACINE, NOMS, CONNUES)
                self.assertIn(champ, champs(erreurs))

    def test_refuse_port(self):
        _, _, erreurs = valider(requete(module={'port': '/dev/ttyUSB0'}), RACINE, NOMS, CONNUES)
        self.assertIn('module.port', champs(erreurs))
        _, _, erreurs = valider(requete(module={'port': ''}), RACINE, NOMS, CONNUES)
        self.assertEqual(erreurs, [])

    def test_refuse_injection(self):
        for valeur in ['x\n[wifi]', 'x\rmdp = y', 'a;b', 'x' * 201]:
            with self.subTest(valeur=valeur[:10]):
                _, _, erreurs = valider(requete(reglages=[['room', valeur]]), RACINE, NOMS, CONNUES)
                self.assertIn('reglages.0', champs(erreurs))
        for nom in ['qr texte', 'qr_texte', 'A:B', '1A', '']:
            with self.subTest(nom=nom):
                _, _, erreurs = valider(requete(compilation=[[nom, '1']]), RACINE, NOMS, CONNUES)
                self.assertIn('compilation.0', champs(erreurs))
        _, _, erreurs = valider(requete(compilation=[['QR_TEXTE', '"Salon"'], ['SANS_VALEUR', '']]), RACINE, NOMS,
                                CONNUES)
        self.assertEqual(erreurs, [])

    def test_refuse_cle_inconnue_et_double(self):
        _, _, erreurs = valider(requete(reglages=[['pas_une_cle', 'x']]), RACINE, NOMS, CONNUES)
        self.assertIn('reglages.0', champs(erreurs))
        _, _, erreurs = valider(requete(reglages=[['room', 'A'], ['room', 'B']]), RACINE, NOMS, CONNUES)
        self.assertIn('reglages.1', champs(erreurs))
        _, _, erreurs = valider(requete(compilation=[['A', '1'], ['A', '2']]), RACINE, NOMS, CONNUES)
        self.assertIn('compilation.1', champs(erreurs))

    def test_sensible_exige_secret(self):
        _, _, erreurs = valider(requete(reglages=[['mqtt_pass', 'clair']]), RACINE, NOMS, CONNUES)
        self.assertIn('reglages.0', champs(erreurs))
        _, _, erreurs = valider(requete(wifi={'mdp': 'clair'}), RACINE, NOMS, CONNUES)
        self.assertIn('wifi.mdp', champs(erreurs))
        _, _, erreurs = valider(requete(wifi={'ssid': '@secret:nom_absent'}), RACINE, NOMS, CONNUES)
        self.assertIn('wifi.ssid', champs(erreurs))
        _, _, erreurs = valider(requete(reglages=[['room', '@secret:nom_absent']]), RACINE, NOMS, CONNUES)
        self.assertIn('reglages.0', champs(erreurs))
        _, _, erreurs = valider(requete(reglages=[['mqtt_user', 'espresense']]), RACINE, NOMS, CONNUES)
        self.assertEqual(erreurs, [])

    def test_secret_connu_refuse_sans_le_repeter(self):
        _, _, erreurs = valider(requete(reglages=[['room', 'x-valeur-tres-secrete-x']]), RACINE, NOMS, CONNUES)
        self.assertIn('reglages.0', champs(erreurs))
        self.assertNotIn('valeur-tres-secrete', repr(erreurs))
        _, _, erreurs = valider(requete(compilation=[['QR', 'valeur-tres-secrete']]), RACINE, NOMS, CONNUES)
        self.assertIn('compilation.0', champs(erreurs))

    def test_types(self):
        for cle, valeur in [('auto_update', 'oui'), ('requery_ms', 'x'), ('max_dist', 'loin'), ('requery_ms', '1.5')]:
            with self.subTest(cle=cle, valeur=valeur):
                _, _, erreurs = valider(requete(reglages=[[cle, valeur]]), RACINE, NOMS, CONNUES)
                self.assertIn('reglages.0', champs(erreurs))
        _, _, erreurs = valider(requete(reglages=[['auto_update', 'true'], ['requery_ms', '30000'],
                                                  ['max_dist', '5.5']]), RACINE, NOMS, CONNUES)
        self.assertEqual(erreurs, [])

    def test_forme_refusee(self):
        for d in [requete(reglages={'room': 'x'}), requete(module='x'), requete(reglages=[['room']]),
                  requete(reglages=[['room', 3]]), requete(origine=3)]:
            with self.subTest(d=str(d)[:40]):
                _, _, erreurs = valider(d, RACINE, NOMS, CONNUES)
                self.assertTrue(erreurs)

    def test_existant_etage_local_figes(self):
        base = requete(origine='esp32s3-rdc-cuisine', module={'local': 'cuisine'})
        env, _, erreurs = valider(base, RACINE, NOMS, CONNUES)
        self.assertEqual((env, erreurs), ('esp32s3-rdc-cuisine', []))
        _, _, erreurs = valider(requete(origine='esp32s3-rdc-cuisine', module={'local': 'salon'}), RACINE, NOMS, CONNUES)
        self.assertIn('module.local', champs(erreurs))
        _, _, erreurs = valider(requete(origine='esp32s3-rdc-cuisine', module={'etage': 'cave', 'local': 'cuisine'}),
                                RACINE, NOMS, CONNUES)
        self.assertIn('module.etage', champs(erreurs))
        env, _, erreurs = valider(requete(origine='esp32s3-rdc-cuisine', module={'base': 'esp32', 'local': 'cuisine'}),
                                  RACINE, NOMS, CONNUES)
        self.assertEqual((env, erreurs), ('esp32-rdc-cuisine', []))
        _, _, erreurs = valider(requete(origine='esp32s3-rdc-inconnu'), RACINE, NOMS, CONNUES)
        self.assertIn('origine', champs(erreurs))


if __name__ == '__main__':
    unittest.main()
