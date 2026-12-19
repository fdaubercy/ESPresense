"""Registre de l'annuaire : modules du depot et ligne de commande de l'outil de module.

commande() est la seule porte entre la page et un sous-processus : chaque valeur est prise dans une liste fermee
(env trouve sous modules/, action de module.ACTIONS, option propre a l'action), jamais un texte libre.
"""
import sys
from dataclasses import dataclass
from pathlib import Path

from outils_espresense.module import ACTIONS

OPTIONS = {'flash': ('cable', 'premier'), 'regle': ('mdp',)}  # option de la page -> --<option> de module.py


@dataclass
class OutilPage:
    """Outil qui sert sa propre page sur son port, lance par python -m <module> --port <port> depuis la racine du depot,
    et qui depose sa fiche de presence (presence.ecrire_fiche) sous le nom `nom`."""
    id: str
    nom: str
    aide: str
    module: str
    port: int


# Ports hors 7000-7995 (Tasmota) et 7810-7819 (WLED), sauf 7200 : c'est l'outil de Tasmota lui-meme. nom = NOM de l'outil (fiche de presence), lie par un banc.
OUTILS_PAGE = [
    OutilPage('configurateur', "Configurateur d'env", "Creer ou modifier le .cenv d'un module",
              'outils_espresense.configurateur', 8620),
    OutilPage('etiquettes', 'Etiquettes QR', "Imprimer l'etiquette QR d'un module", 'outils_espresense.etiquettes',
              8630),
    OutilPage('partitions', 'Partitions', "Regler la table de partitions d'un module (flash par cable ensuite)",
              'outils_espresense.partitions', 8650),
    OutilPage('syslog', 'Relais syslog', 'Envoyer les journaux des modules au serveur syslog (page 7200 de Tasmota)',
              'outils_espresense.syslog', 8640),
    OutilPage('serveur-syslog', 'Serveur syslog (Tasmota)', 'Recevoir et lire les journaux (a lancer avec le relais)',
              'outils_espresense.syslog.recepteur', 7200),
]


def commande_outil(outil: OutilPage) -> list:
    return [sys.executable, '-u', '-m', outil.module, '--port', str(int(outil.port))]


def modules(racine: Path) -> list:
    """Modules du depot (modules/<etage>/<local>/<env>.cenv) ; les modeles de modules/base/ sont un niveau plus haut."""
    return [{'env': c.stem, 'etage': c.parent.parent.name, 'local': c.parent.name}
            for c in sorted(Path(racine).glob('modules/*/*/*.cenv'))]


def journal(racine: Path, env: str, action: str, option=False) -> Path | None:
    """Journal ecrit par idf.py pendant l'action (module.py n'affiche rien avant la fin d'un build de 25 min)."""
    if action == 'flash' and option:  # par cable : pas de build, idf.py flash (flash.flasher_cable)
        return Path(racine) / 'build' / env / 'flash_outil.log'
    return Path(racine) / 'build' / env / 'build_outil.log' if action in ('compile', 'flash') else None


def commande(racine: Path, env: str, action: str, option: str | bool) -> list:
    if not isinstance(env, str) or env not in {m['env'] for m in modules(racine)}:
        raise ValueError(f'env inconnu : {env!r}')
    if not isinstance(action, str) or action not in ACTIONS:
        raise ValueError(f'action inconnue : {action!r}')
    if option is not False and (not isinstance(option, str) or option not in OPTIONS.get(action, ())):
        raise ValueError(f'option refusee pour {action} : {option!r}')
    return [sys.executable, '-u', str(Path(racine) / 'outils_espresense' / 'module.py'), env, action] + \
        ([f'--{option}'] if option else [])
