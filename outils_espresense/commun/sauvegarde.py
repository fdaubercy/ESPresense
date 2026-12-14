"""Sauvegarde des reglages d'un module : lus en HTTP, valeurs sensibles remplacees par @secret:, rangees dans le depot."""
import json
from datetime import datetime, timedelta
from pathlib import Path

from .cenv import Cenv
from .idf import DEPOT
from .module_http import lire_modele, lire_reglages
from .secrets import charger_valeurs, masquer

ORIGINES = ('manuelle', 'avant-flash', 'avant-reglage')
GARDER_AUTO = 5
JOURS_MAX = 90
FORMAT = '%Y%m%d-%H%M%S'


def nom_sauvegarde(origine: str, quand: datetime) -> str:
    if origine not in ORIGINES:
        raise ValueError(f'origine inconnue : {origine} (attendu : {", ".join(ORIGINES)})')
    return f'{quand.strftime(FORMAT)}_{origine}.json'


def sauvegarder(cenv: Cenv, origine: str, secrets: dict | None = None, quand: datetime | None = None) -> Path:
    if secrets is None:
        secrets = charger_valeurs(DEPOT / 'secrets' / 'valeurs.ini')
    # tout lire avant d'ecrire : un module injoignable ne laisse aucun fichier
    etat = masquer({'reglages': lire_reglages(cenv.adresse), 'modele': lire_modele(cenv.adresse)}, secrets)
    dossier = cenv.chemin.parent / 'sauvegardes'
    dossier.mkdir(exist_ok=True)
    quand = quand or datetime.now()
    while True:  # deux sauvegardes dans la meme seconde : la seconde suivante, jamais d'ecrasement
        chemin = dossier / nom_sauvegarde(origine, quand)
        try:
            with open(chemin, 'x', encoding='utf-8') as f:
                f.write(json.dumps(etat, indent=2, ensure_ascii=False) + '\n')
            return chemin
        except FileExistsError:
            quand += timedelta(seconds=1)


def purger(dossier: Path, maintenant: datetime) -> list:
    """Supprime une sauvegarde automatique seulement si elle est hors des 5 plus recentes ET a plus de 90 jours."""
    autos = []
    for f in dossier.glob('*_*.json'):
        horodatage, _, origine = f.stem.partition('_')
        if origine in ORIGINES and origine != 'manuelle':
            try:
                autos.append((datetime.strptime(horodatage, FORMAT), f))
            except ValueError:  # nom pose a la main, hors format : jamais purge
                pass
    autos.sort(reverse=True)
    supprimees = [f for quand, f in autos[GARDER_AUTO:] if maintenant - quand > timedelta(days=JOURS_MAX)]
    for f in supprimees:
        f.unlink()
    return supprimees
