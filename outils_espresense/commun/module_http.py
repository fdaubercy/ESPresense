"""Dialogue HTTP avec un module ESPresense (routes de main/Settings.cpp et main/HttpWebServer.cpp)."""
import http.client
import json
import urllib.error
import urllib.request
from urllib.parse import urlencode

PAGES = ('main', 'extras', 'hardware')
DELAI = 5  # secondes


class ModuleInjoignable(Exception):
    pass


class ModuleCoupe(ModuleInjoignable):
    """Requete arrivee, reponse coupee : le module a redemarre en repondant."""


def _requete(adresse: str, chemin: str, corps: bytes | None = None, type_corps: str | None = None):
    req = urllib.request.Request(f'http://{adresse}{chemin}', data=corps, method='POST' if corps is not None else 'GET')
    if type_corps:
        req.add_header('Content-Type', type_corps)
    try:
        with urllib.request.urlopen(req, timeout=DELAI) as r:
            return json.loads(r.read() or b'{}')
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'{adresse}{chemin} : HTTP {e.code} {e.read()[:200].decode(errors="replace")}') from None
    except urllib.error.URLError as e:  # connexion refusee ou sans reponse : la requete n'est pas arrivee
        raise ModuleInjoignable(f'{adresse} injoignable ({getattr(e, "reason", e)})') from None
    except (OSError, http.client.HTTPException, ValueError) as e:  # apres l'envoi : urllib n'enveloppe pas getresponse
        raise ModuleCoupe(f'{adresse} : reponse coupee ({e})') from None


def lire_reglages(adresse: str) -> dict:
    return {p: _requete(adresse, f'/wifi/{p}').get('values', {}) for p in PAGES}


def lire_types(adresse: str) -> dict:
    """Une valeur typee par cle (valeurs, sinon defauts) : le firmware type son JSON (Settings.cpp, jsonNumeric)."""
    types = {}
    for p in PAGES:
        r = _requete(adresse, f'/wifi/{p}')
        types.update({**r.get('defaults', {}), **r.get('values', {})})
    return types


def typer(valeurs: dict, types: dict) -> dict:
    """Chaines du .cenv -> types attendus par POST /json/template (settingFromJson refuse "false" pour un booleen)."""
    sortie = {}
    for k, v in valeurs.items():
        ref = types.get(k)
        if isinstance(v, str) and isinstance(ref, bool):
            if v.strip().lower() not in ('true', 'false', '1', '0'):
                raise ValueError(f'{k} : booleen attendu (true/false), lu {v!r}')
            v = v.strip().lower() in ('true', '1')
        elif isinstance(v, str) and isinstance(ref, int):
            v = int(v)
        elif isinstance(v, str) and isinstance(ref, float):
            v = float(v)
        elif isinstance(v, str) and isinstance(ref, (list, dict)):  # leds, inputs, outputs, power (Settings.cpp:68)
            try:
                v = json.loads(v)
            except json.JSONDecodeError as e:
                raise ValueError(f'{k} : JSON invalide ({e.msg}, colonne {e.colno})') from None
        sortie[k] = v
    return sortie


def lire_info(adresse: str) -> dict:
    """room, board, firm (et ver si le binaire a -DFW_VERSION) : serializeInfo, main/HttpWebServer.cpp."""
    return _requete(adresse, '/json')


def lire_modele(adresse: str) -> dict:
    return _requete(adresse, '/json/template')


def _poster_modele(adresse: str, reglages: dict, dry: bool) -> dict:
    # chip exige des qu'une broche change (SettingsTemplate.h:8-12) : celle du module, qui la verifie de toute facon
    corps = json.dumps({'chip': lire_modele(adresse).get('chip'), 'settings': reglages}).encode()
    return _requete(adresse, '/json/template' + ('?dry' if dry else ''), corps, 'application/json')


def essayer_modele(adresse: str, reglages: dict) -> list:
    return _poster_modele(adresse, reglages, True).get('changes', [])


def appliquer_modele(adresse: str, reglages: dict) -> bool:
    try:
        return bool(_poster_modele(adresse, reglages, False).get('restart'))
    except ModuleCoupe:  # POST reel avec changements : le firmware redemarre aussitot (HttpWebServer.cpp:178-180)
        return True


def ecrire(adresse: str, page: str, cles: dict) -> None:
    _requete(adresse, f'/wifi/{page}', urlencode(cles).encode(), 'application/x-www-form-urlencoded')
