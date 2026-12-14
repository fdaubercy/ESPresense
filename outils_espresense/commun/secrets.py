"""Secrets des modules : resolution des @secret:<nom> et masquage de ce qui sort d'un module.

Les valeurs vivent dans secrets/valeurs.ini (chiffre par git-crypt). Aucune fonction ici n'affiche une valeur.
"""
import configparser
from pathlib import Path

PREFIXE = '@secret:'
MASQUE_FIRMWARE = '***###***'  # main/Settings.cpp : mot de passe renvoye masque
# Reglages dont la valeur ne doit jamais etre ecrite en clair dans une sauvegarde ou un journal.
# known_irks / known_macs : identifiants de telephones, ils permettent de les suivre (depot public)
CLES_SENSIBLES = frozenset({'wifi-ssid', 'mqtt_host', 'mqtt_pass', 'wifi-password', 'ap-password', 'known_irks',
                            'known_macs'})
# Reglages de type mot de passe (pstring) du firmware : masques en lecture, exclus des modeles, envoyes a part.
CLES_MOT_DE_PASSE = frozenset({'mqtt_user', 'mqtt_pass', 'wifi-password', 'ap-password'})
LONGUEUR_MIN = 6  # meme seuil que scripts/secrets/scan.py : en dessous, trop de faux positifs


def charger_valeurs(chemin: Path) -> dict:
    lu = configparser.ConfigParser(interpolation=None)
    lu.read(chemin, encoding='utf-8')
    if not lu.has_section('valeurs'):
        raise KeyError(f'{Path(chemin).name} : section [valeurs] absente (depot verrouille ? git-crypt unlock)')
    return {k: v.strip() for k, v in lu['valeurs'].items()}



def ecrire_valeur(chemin: Path, nom: str, valeur: str) -> None:
    """Range nom = valeur dans [valeurs] (ligne remplacee, sinon ajoutee en fin) sans toucher aux commentaires."""
    lignes = Path(chemin).read_text(encoding='utf-8').splitlines(keepends=True)
    for i, ligne in enumerate(lignes):
        if ligne.split('=', 1)[0].strip() == nom and '=' in ligne:
            lignes[i] = f'{nom} = {valeur}\n'
            break
    else:  # valeurs.ini n'a qu'une section, [valeurs] : la fin du fichier est dedans
        if lignes and not lignes[-1].endswith('\n'):
            lignes[-1] += '\n'
        lignes.append(f'{nom} = {valeur}\n')
    Path(chemin).write_text(''.join(lignes), encoding='utf-8')


def resoudre(valeurs: dict, secrets: dict) -> dict:
    sortie = {}
    for cle, v in valeurs.items():
        if isinstance(v, str) and v.startswith(PREFIXE):
            nom = v[len(PREFIXE):]
            if not secrets.get(nom):
                raise KeyError(f'secret {nom!r} absent ou vide dans secrets/valeurs.ini (demande par {cle})')
            v = secrets[nom]
        sortie[cle] = v
    return sortie


def masquer(etat, secrets: dict, cles_sensibles: frozenset = CLES_SENSIBLES, cle=None):
    if isinstance(etat, dict):
        return {k: masquer(v, secrets, cles_sensibles, k) for k, v in etat.items()}
    if isinstance(etat, list):
        return [masquer(v, secrets, cles_sensibles, cle) for v in etat]
    if not isinstance(etat, str) or not etat or etat == MASQUE_FIRMWARE:
        return etat
    texte = etat
    # les plus longues d'abord : une valeur qui en contient une autre est remplacee entiere
    for nom, v in sorted(secrets.items(), key=lambda kv: -len(kv[1])):
        if len(v) >= LONGUEUR_MIN and v in texte:
            texte = texte.replace(v, PREFIXE + nom)
    if texte == etat and cle in cles_sensibles:
        return PREFIXE + '?'
    return texte
