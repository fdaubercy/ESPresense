"""Dialogue HTTP avec un module ESPresense (routes de main/Settings.cpp et main/HttpWebServer.cpp)."""
import json
import urllib.error
import urllib.request
from urllib.parse import urlencode

PAGES = ('main', 'extras', 'hardware')
DELAI = 5  # secondes


class ModuleInjoignable(Exception):
    pass


def _requete(adresse: str, chemin: str, corps: bytes | None = None, type_corps: str | None = None):
    req = urllib.request.Request(f'http://{adresse}{chemin}', data=corps, method='POST' if corps is not None else 'GET')
    if type_corps:
        req.add_header('Content-Type', type_corps)
    try:
        with urllib.request.urlopen(req, timeout=DELAI) as r:
            return json.loads(r.read() or b'{}')
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'{adresse}{chemin} : HTTP {e.code} {e.read()[:200].decode(errors="replace")}') from None
    except (urllib.error.URLError, OSError) as e:
        raise ModuleInjoignable(f'{adresse} injoignable ({getattr(e, "reason", e)})') from None


def lire_reglages(adresse: str) -> dict:
    return {p: _requete(adresse, f'/wifi/{p}').get('values', {}) for p in PAGES}


def lire_modele(adresse: str) -> dict:
    return _requete(adresse, '/json/template')


def _poster_modele(adresse: str, reglages: dict, dry: bool) -> dict:
    corps = json.dumps({'settings': reglages}).encode()
    return _requete(adresse, '/json/template' + ('?dry' if dry else ''), corps, 'application/json')


def essayer_modele(adresse: str, reglages: dict) -> list:
    return _poster_modele(adresse, reglages, True).get('changes', [])


def appliquer_modele(adresse: str, reglages: dict) -> bool:
    return bool(_poster_modele(adresse, reglages, False).get('restart'))


def ecrire(adresse: str, page: str, cles: dict) -> None:
    _requete(adresse, f'/wifi/{page}', urlencode(cles).encode(), 'application/x-www-form-urlencoded')
