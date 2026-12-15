"""Listes fermees du configurateur, prises dans le depot : modeles, lieux, cles du firmware, noms de secrets.

Les valeurs des secrets ne sortent jamais d'ici : seuls leurs noms vont a la page.
"""
import re
from pathlib import Path

from outils_espresense.annuaire import registre
from outils_espresense.commun.secrets import CLES_SENSIBLES, charger_valeurs

LIEUX = ('rdc', 'etage2', 'bureau', 'cave', 'garage', 'jardin')  # CLAUDE.md du depot ; seul endroit a completer
# Declarations des reglages dans main/*.cpp : Settings::checkbox("auto_update", DEFAUT, "Libelle")
DECLARATION = re.compile(r'\b(string|pstring|integer|floating|checkbox|dropdown)\(\s*"([\w-]+)"(?:\s*,[^,]*,\s*"([^"]*)")?')


def modeles(racine: Path) -> list:
    return sorted(p.stem[:-len('-base')] for p in (Path(racine) / 'modules' / 'base').glob('*-base.cenv'))


def cles_firmware(racine: Path) -> dict:
    cles = {}
    for cpp in sorted((Path(racine) / 'main').glob('*.cpp')):
        for type_, cle, libelle in DECLARATION.findall(cpp.read_text(encoding='utf-8', errors='replace')):
            cles.setdefault(cle, {'type': type_, 'libelle': libelle})
    return cles


def noms_secrets(ini: Path) -> list | None:
    """Noms de secrets/valeurs.ini ; None si le fichier est illisible (depot verrouille)."""
    try:
        return sorted(charger_valeurs(ini)) if Path(ini).is_file() else None
    except KeyError:
        return None


def listes(racine: Path, ini: Path) -> dict:
    noms = noms_secrets(ini)
    return {'modeles': modeles(racine), 'lieux': list(LIEUX), 'cles': cles_firmware(racine), 'secrets': noms or [],
            'sensibles': sorted(CLES_SENSIBLES), 'modules': registre.modules(racine), 'verrouille': noms is None}
