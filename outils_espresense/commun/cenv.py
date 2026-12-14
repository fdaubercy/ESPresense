"""Lecture du fichier .cenv d'un module ESPresense (format : docs/superpowers/specs/2026-12-13-squelette-depot-design.md)."""
import configparser
from dataclasses import dataclass
from pathlib import Path

SECTIONS = ('module', 'compilation', 'reglages', 'wifi')


@dataclass
class Cenv:
    env: str
    chemin: Path
    base: str
    port: str
    etage: str
    local: str
    adresse: str
    compilation: dict
    reglages: dict
    wifi: dict


def lire_cenv(chemin: Path) -> Cenv:
    chemin = Path(chemin)
    lu = configparser.ConfigParser(inline_comment_prefixes=(';',), interpolation=None)
    lu.optionxform = str  # type: ignore[method-assign]  # garder la casse des defines de [compilation]
    lu.read(chemin, encoding='utf-8')
    manque = [s for s in SECTIONS if not lu.has_section(s)]
    if manque:
        raise ValueError(f'{chemin.name} : section(s) manquante(s) {", ".join(manque)}')
    m = lu['module']
    env, base = chemin.stem, m.get('base', '').strip()
    modele = chemin.parent.name == 'base' and env == f'{base}-base'
    if not base or not (modele or env.startswith(base + '-')):
        raise ValueError(f"{chemin.name} : l'env {env} ne commence pas par sa base {base!r}")
    return Cenv(env=env, chemin=chemin, base=base, port=m.get('port', '').strip(), etage=m.get('etage', '').strip(),
                local=m.get('local', '').strip(), adresse=m.get('adresse', '').strip(),
                compilation=dict(lu['compilation']), reglages=dict(lu['reglages']), wifi=dict(lu['wifi']))


def trouver_cenv(env: str, racine: Path) -> Path:
    trouves = list(Path(racine).glob(f'modules/*/*/{env}.cenv'))
    if not trouves:
        raise FileNotFoundError(f'aucun modules/<etage>/<local>/{env}.cenv sous {racine}')
    return trouves[0]
