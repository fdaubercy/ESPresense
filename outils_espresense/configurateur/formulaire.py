"""Validation du formulaire du configurateur : seule source des regles (la page n'en porte aucune).

Requete : {"origine": env|null, "module": {base, etage, local, port}, "compilation": [[nom, valeur]],
"reglages": [[cle, valeur]], "wifi": {ssid, mdp}}. Les valeurs vont telles quelles dans un .cenv public : ni retour a
la ligne ni « ; » (commentaire INI, separateur de FORK_DEFS), jamais un secret en clair.
"""
import json
import re
from pathlib import Path

from outils_espresense.commun.cenv import lire_cenv, trouver_cenv
from outils_espresense.commun.secrets import CLES_SENSIBLES, PREFIXE
from outils_espresense.configurateur.listes import LIEUX, cles_firmware, modeles

LONGUEUR_MAX = 200
DEFINE = re.compile(r'[A-Z_][A-Z0-9_]*')


def _texte(v, sensible: bool, noms: set, connues: list) -> str | None:
    """Message d'erreur de la valeur, ou None. Le message ne recopie jamais la valeur."""
    if not isinstance(v, str):
        return 'texte attendu'
    if not v.isprintable():  # splitlines coupe aussi sur \x0b, \x85, \u2028... : le .cenv se corromprait
        return 'ni retour a la ligne ni caractere de controle'
    if ';' in v:
        return 'pas de « ; » (commentaire INI, separateur de FORK_DEFS)'
    if len(v) > LONGUEUR_MAX:
        return f'{LONGUEUR_MAX} caracteres au plus'
    if any(c in v for c in connues):
        return f'valeur secrete en clair : choisir son nom {PREFIXE}<nom>'
    v = v.strip()
    if v.startswith(PREFIXE):
        return None if v[len(PREFIXE):] in noms else 'secret inconnu de secrets/valeurs.ini'  # sans recopier v
    return f'choisir un nom {PREFIXE}<nom> (depot public)' if sensible else None


def _type(v: str, decl: dict) -> str | None:
    """Type, bornes et index declares dans main/ (listes.cles_firmware)."""
    v, type_ = v.strip(), decl['type']
    if v.startswith(PREFIXE) or not v:
        return None
    if type_ == 'json':  # leds, inputs, outputs, power : le firmware refuse autre chose (SettingsTemplate.h:167)
        try:
            return None if isinstance(json.loads(v), (list, dict)) else 'liste [...] ou objet {...} JSON attendu'
        except ValueError:
            return 'JSON invalide'
    if type_ == 'checkbox' and v not in ('true', 'false'):
        return 'true ou false'
    if type_ in ('integer', 'dropdown') and not re.fullmatch(r'-?[0-9]+', v):  # dropdown : index (Settings.cpp, toInt)
        return 'nombre entier attendu' if type_ == 'integer' else 'index de la liste attendu (0, 1, 2...)'
    if type_ == 'floating' and not re.fullmatch(r'-?[0-9]+(\.[0-9]+)?', v):  # ni nan, ni inf, ni 1_000
        return 'nombre attendu (ex. 5.5)'
    if decl.get('min') is not None and not decl['min'] <= float(v) <= decl['max']:
        return f"entre {decl['min']} et {decl['max']}"
    if decl.get('options') is not None and not 0 <= int(v) < len(decl['options']):
        return 'index de 0 a ' + str(len(decl['options']) - 1) + ' (' + ', '.join(decl['options']) + ')'
    return None


def _paires(lignes, section: str, erreurs: list) -> list:
    if not isinstance(lignes, list):
        erreurs.append({'champ': section, 'message': 'liste de paires attendue'})
        return []
    paires = []
    for i, p in enumerate(lignes):
        if isinstance(p, list) and len(p) == 2 and all(isinstance(x, str) for x in p):
            paires.append((i, p[0].strip(), p[1]))
        else:
            erreurs.append({'champ': f'{section}.{i}', 'message': 'paire [nom, valeur] de textes attendue'})
    return paires


def valider(d: dict, racine: Path, noms: set, connues: list) -> tuple:
    """-> (env, sections, erreurs) ; sections = {"module": [(cle, valeur)], "compilation", "reglages", "wifi"}."""
    erreurs = []

    def faute(champ, message):
        erreurs.append({'champ': champ, 'message': message})

    if not isinstance(d, dict) or not all(isinstance(d.get(s), dict) for s in ('module', 'wifi')):
        return '', {}, [{'champ': 'requete', 'message': 'objets module et wifi attendus'}]
    m = {k: d['module'].get(k, '') for k in ('base', 'port', 'etage', 'local')}
    for k, v in m.items():
        if not isinstance(v, str):
            faute(f'module.{k}', 'texte attendu')
            m[k] = ''
        m[k] = m[k].strip()
    if m['base'] not in modeles(racine):
        faute('module.base', 'base sans modele dans modules/base/')
    if m['etage'] not in LIEUX:
        faute('module.etage', f'lieu parmi {", ".join(LIEUX)}')
    if not re.fullmatch(r'[a-z0-9]+', m['local']):
        faute('module.local', 'minuscules sans accent et chiffres seulement (ex. cuisine)')
    if m['port'] and not re.fullmatch(r'COM[1-9][0-9]*', m['port']):
        faute('module.port', 'vide ou COM<n>')
    env = f"{m['base']}-{m['etage']}-{m['local']}"

    origine = d.get('origine')
    if origine is not None:
        try:
            avant = lire_cenv(trouver_cenv(origine, racine)) if isinstance(origine, str) else None
        except (ValueError, FileNotFoundError):
            avant = None
        if avant is None:
            faute('origine', 'module introuvable')
        else:  # le dossier porte journal.md et sauvegardes/ : seule la base (la carte) peut changer
            for k in ('etage', 'local'):
                if m[k] != getattr(avant, k):
                    faute(f'module.{k}', f'fige pour un module existant ({getattr(avant, k)})')

    compilation, vus = [], set()
    for i, nom, val in _paires(d.get('compilation', []), 'compilation', erreurs):
        message = ('nom de define en MAJUSCULES_ET_SOULIGNES' if not DEFINE.fullmatch(nom) else
                   'define en double' if nom in vus else _texte(val, False, noms, connues) or
                   ('ni [ ni ] ni \\ : FORK_DEFS est une liste CMake' if any(c in val for c in '[]\\') else None))
        if message:
            faute(f'compilation.{i}', message)
        vus.add(nom)
        compilation.append((nom, val.strip()))

    cles, reglages, vus = cles_firmware(racine), [], set()
    for i, cle, val in _paires(d.get('reglages', []), 'reglages', erreurs):
        message = ('cle inconnue du firmware (main/)' if cle not in cles else 'cle en double' if cle in vus else
                   _texte(val, cle in CLES_SENSIBLES, noms, connues) or _type(val, cles[cle]))
        if message:
            faute(f'reglages.{i}', message)
        vus.add(cle)
        reglages.append((cle, val.strip()))

    wifi = []
    for k in ('ssid', 'mdp'):
        message = _texte(d['wifi'].get(k, ''), True, noms, connues)
        if message:
            faute(f'wifi.{k}', message)
        wifi.append((k, d['wifi'][k].strip() if isinstance(d['wifi'].get(k), str) else ''))

    sections = {'module': list(m.items()), 'compilation': compilation, 'reglages': reglages, 'wifi': wifi}
    return env, sections, erreurs
