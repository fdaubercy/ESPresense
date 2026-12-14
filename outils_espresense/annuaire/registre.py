"""Registre de l'annuaire : modules du depot et ligne de commande de l'outil de module.

commande() est la seule porte entre la page et un sous-processus : chaque valeur est prise dans une liste fermee
(env trouve sous modules/, action de module.ACTIONS, option propre a l'action), jamais un texte libre.
"""
import sys
from pathlib import Path

from outils_espresense.module import ACTIONS

OPTIONS = {'flash': '--premier', 'regle': '--mdp'}


def modules(racine: Path) -> list:
    """Modules du depot (modules/<etage>/<local>/<env>.cenv) ; les modeles de modules/base/ sont un niveau plus haut."""
    return [{'env': c.stem, 'etage': c.parent.parent.name, 'local': c.parent.name}
            for c in sorted(Path(racine).glob('modules/*/*/*.cenv'))]


def commande(racine: Path, env: str, action: str, option: bool) -> list:
    if env not in {m['env'] for m in modules(racine)}:
        raise ValueError(f'env inconnu : {env!r}')
    if action not in ACTIONS:
        raise ValueError(f'action inconnue : {action!r}')
    if not isinstance(option, bool) or (option and action not in OPTIONS):
        raise ValueError(f'option refusee pour {action}')
    return [sys.executable, '-u', str(Path(racine) / 'outils_espresense' / 'module.py'), env, action] + \
        ([OPTIONS[action]] if option else [])
