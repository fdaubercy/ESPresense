"""Table de partitions d'un module : modules/<etage>/<local>/partitions.csv, a cote du .cenv ; absente, celle de l'amont.

Conception : docs/superpowers/specs/2026-12-17-partitions-design.md. Seule source des regles (la page n'en porte aucune) :
partitions de l'amont gardees dans leur ordre, app0 et app1 de meme taille, ajouts apres spiffs, le dernier jusqu'au
bout de la flash. `spiffs` porte les reglages du module : il ne bouge que si les applications prennent sa place.
"""
import re
from dataclasses import dataclass, replace
from pathlib import Path

NOM_FICHIER = 'partitions.csv'
ENTETE = '# Name,   Type, SubType, Offset,  Size, Flags'
KO, MO = 1024, 1024 * 1024
PAS = 64 * KO
FLASHS = (4, 8, 16)  # Mo ; au-dela, ESP-IDF exige un adressage 32 bits (esp_flash_spi_init.c:418)
SOUS_TYPES = ('littlefs', 'spiffs', 'fat', 'coredump')


@dataclass(frozen=True)
class Partition:
    nom: str
    type: str
    sous_type: str
    debut: int
    taille: int


def lire_csv(texte: str) -> list:
    """Adresses et tailles en clair (0x... ou decimal) ; ni case vide, ni suffixe K ou M, ni drapeau."""
    table = []
    for ligne in texte.splitlines():
        ligne = ligne.split('#', 1)[0].strip()
        if not ligne:
            continue
        c = [x.strip() for x in ligne.split(',')]
        if len(c) < 5 or any(c[5:]):
            raise ValueError(f'ligne de partition non prise en charge : {ligne}')
        try:
            table.append(Partition(c[0], c[1], c[2], int(c[3], 0), int(c[4], 0)))
        except ValueError:
            raise ValueError(f'adresse ou taille illisible : {ligne}') from None
    return table


def texte_csv(table: list) -> str:
    return '\n'.join([ENTETE] + [f"{p.nom + ',':<10}{p.type + ',':<6}{p.sous_type + ',':<10}"
                                 f"{f'0x{p.debut:X},':<10}0x{p.taille:X}," for p in table]) + '\n'


def fin(table: list) -> int:
    return table[-1].debut + table[-1].taille


def composer(amont: list, flash_mo: int, app_ko: int, ajouts: list) -> list:
    """Table complete ; ajouts = [{"nom", "sous_type", "taille_ko"}], la taille du dernier est ignoree (il prend le
    reste). ValueError si les regles ne sont pas tenues."""
    if flash_mo not in FLASHS:
        raise ValueError(f'flash de {", ".join(map(str, FLASHS))} Mo seulement')
    app0, app1, eeprom, spiffs = amont[2:]
    app = app_ko * KO
    if app < app0.taille or app % PAS:
        raise ValueError(f'applications : {app0.taille // KO} Ko au moins, par pas de 64 Ko')
    app0, app1 = replace(app0, taille=app), replace(app1, debut=app0.debut + app, taille=app)
    eeprom = replace(eeprom, debut=max(eeprom.debut, app1.debut + app))
    table = [*amont[:2], app0, app1, eeprom, replace(spiffs, debut=eeprom.debut + eeprom.taille)]
    flash, noms = flash_mo * MO, {p.nom for p in table}
    for i, a in enumerate(ajouts):
        nom, debut = a['nom'], fin(table)
        taille = flash - debut if i == len(ajouts) - 1 else a['taille_ko'] * KO
        if not re.fullmatch(r'[A-Za-z0-9_]{1,16}', nom) or nom in noms:
            raise ValueError(f'nom invalide ou deja pris : {nom!r} (lettres, chiffres et _, 16 au plus)')
        if a['sous_type'] not in SOUS_TYPES:
            raise ValueError(f'{nom} : sous-type parmi {", ".join(SOUS_TYPES)}')
        if debut + PAS > flash:
            raise ValueError(f'{nom} : plus de place dans {flash_mo} Mo')
        if taille < PAS or taille % PAS:
            raise ValueError(f'{nom} : 64 Ko au moins, par pas de 64 Ko')
        noms.add(nom)
        table.append(Partition(nom, 'data', a['sous_type'], debut, taille))
    if fin(table) > flash:
        raise ValueError(f'la table depasse la flash de {flash_mo} Mo')
    if fin(table) < flash:
        raise ValueError(f'{(flash - fin(table)) // KO} Ko sans partition : en ajouter une')
    return table


def bornes(amont: list, flash_mo: int, app_ko: int, ajouts: list) -> tuple:
    """(plus grande taille d'application, [plus grande taille de chaque ajout]) en Ko, les autres tailles gardees."""
    flash, pas, fixes = flash_mo * MO // KO, PAS // KO, sum(a['taille_ko'] for a in ajouts[:-1])
    entete = (amont[2].debut + amont[4].taille + amont[5].taille) // KO  # avant app0, puis eeprom et spiffs
    app_max = (flash - fixes - (pas if ajouts else 0) - entete) // 2 // pas * pas
    reste = flash - max(fin(amont) // KO, entete + 2 * app_ko) - fixes
    return app_max, [reste + a['taille_ko'] - pas for a in ajouts[:-1]] + ([reste] if ajouts else [])


def decomposer(amont: list, table: list) -> dict:
    """Inverse de composer : {"flash_mo", "app_ko", "ajouts"} ; ValueError si la table n'a pas cette forme."""
    if len(table) < len(amont):
        raise ValueError('partitions de l amont manquantes')
    forme = {'flash_mo': fin(table) // MO, 'app_ko': table[2].taille // KO,
             'ajouts': [{'nom': p.nom, 'sous_type': p.sous_type, 'taille_ko': p.taille // KO}
                        for p in table[len(amont):]]}
    if composer(amont, **forme) != table:
        raise ValueError('table retouchee a la main : la refaire dans la page Partitions')
    return forme


def table_module(dossier: Path, amont_csv: Path) -> list | None:
    """Table du module, verifiee ; None s'il garde celle de l'amont."""
    chemin = Path(dossier) / NOM_FICHIER
    if not chemin.is_file():
        return None
    try:
        table = lire_csv(chemin.read_text(encoding='utf-8'))
        decomposer(lire_csv(Path(amont_csv).read_text(encoding='utf-8')), table)
    except ValueError as e:
        raise ValueError(f'{NOM_FICHIER} : {e}') from None
    return table
