"""Listes fermees du configurateur, prises dans le depot : modeles, lieux, cles du firmware, noms de secrets.

Les valeurs des secrets ne sortent jamais d'ici : seuls leurs noms vont a la page.
"""
import re
from pathlib import Path

from outils_espresense.annuaire import registre
from outils_espresense.commun.secrets import CLES_SENSIBLES, charger_valeurs

LIEUX = ('rdc', 'etage2', 'bureau', 'cave', 'garage', 'jardin')  # CLAUDE.md du depot ; seul endroit a completer
# Declarations des reglages dans main/*.cpp : Settings::integer("requery_ms", 30, 3600, DEFAUT, "Libelle"),
# Settings::dropdown("batt_gauge", {"AXP192", "BQ27220"}, 0, "Libelle") ; le libelle est le dernier argument
DECLARATION = re.compile(r'(?<!std::)\b(string|pstring|integer|floating|checkbox|dropdown|json)\(\s*"([\w-]+)"')
ENTIER = re.compile(r'-?[0-9]+')


def modeles(racine: Path) -> list:
    return sorted(p.stem[:-len('-base')] for p in (Path(racine) / 'modules' / 'base').glob('*-base.cenv'))


def _arguments(texte: str, i: int) -> list:
    """Arguments de premier niveau qui suivent le nom, jusqu'a la parenthese fermante de l'appel."""
    args, courant, profondeur, chaine = [], '', 0, False
    while i < len(texte):
        c = texte[i]
        if chaine:
            if c == '\\':
                c += texte[i + 1:i + 2]
                i += 1
            elif c == '"':
                chaine = False
        elif c == '"':
            chaine = True
        elif c in '({':
            profondeur += 1
        elif c in ')}':
            if profondeur == 0:
                break
            profondeur -= 1
        elif c == ',' and profondeur == 0:
            args.append(courant.strip())
            courant, c = '', ''
        courant += c
        i += 1
    return args[1:] + [courant.strip()] if args else []


def cles_firmware(racine: Path) -> dict:
    """{cle: {"type", "libelle", "min", "max", "options"}} ; bornes des integer/floating a cinq arguments, options
    d'un dropdown ecrites en liste {"...", "..."} (index envoye au module), None sinon."""
    cles = {}
    for cpp in sorted((Path(racine) / 'main').glob('*.cpp')):
        texte = cpp.read_text(encoding='utf-8', errors='replace')
        for m in DECLARATION.finditer(texte):
            type_, cle, args = m.group(1), m.group(2), _arguments(texte, m.end())
            libelle = args[-1][1:-1] if args and re.fullmatch(r'"[^"]*"', args[-1]) else ''
            bornes = type_ in ('integer', 'floating') and len(args) == 4 and all(ENTIER.fullmatch(a) for a in args[:2])
            options = re.findall(r'"([^"]*)"', args[0]) if type_ == 'dropdown' and args and args[0].startswith('{') else None
            cles.setdefault(cle, {'type': type_, 'libelle': libelle, 'min': int(args[0]) if bornes else None,
                                  'max': int(args[1]) if bornes else None, 'options': options})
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
