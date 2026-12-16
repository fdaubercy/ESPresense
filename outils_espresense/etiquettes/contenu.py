"""Contenu de l'etiquette QR d'un module : ce que le depot, secrets/valeurs.ini, le module et la table ARP en disent.

IP et MAC ne quittent jamais la memoire : ni fichier, ni journal (depot public). Une valeur inconnue est omise et sa
raison va dans `manque`, jamais devinee.
"""
import re
import subprocess

from outils_espresense.commun.cenv import Cenv
from outils_espresense.commun.module_http import ModuleInjoignable, lire_info
from outils_espresense.commun.secrets import resoudre

MAC = r'[0-9a-f]{2}(?:[-:][0-9a-f]{2}){5}'


def mac_arp(sortie: str, ip: str) -> str | None:
    """MAC de la ligne qui commence par l'IP exacte ; une IP hors du sous-reseau n'a pas de ligne (pas celle du routeur).
    Les entrees 00-00-... (invalide, resolution en cours) et ff-ff-... ne sont pas des MAC du module."""
    for m in re.finditer(rf'^\s*{re.escape(ip)}\s+({MAC})\b', sortie, re.M | re.I):
        mac = m.group(1).replace('-', ':').upper()
        if mac not in ('00:00:00:00:00:00', 'FF:FF:FF:FF:FF:FF'):
            return mac
    return None


def lire_arp(ip: str) -> str:
    try:  # console Windows en cp850 : decodage tolerant, seule la regex de MAC compte
        r = subprocess.run(['arp', '-a', ip], capture_output=True, timeout=5)
    except (OSError, subprocess.SubprocessError):
        return ''
    return r.stdout.decode('cp850', errors='replace')


def etiquette(cenv: Cenv, secrets: dict | None, lire_json=lire_info, arp=lire_arp) -> dict:
    """{"env", "lignes": [[libelle, valeur]], "texte", "manque": [str]} ; secrets None = depot verrouille."""
    manque, ip, info = [], None, {}
    if not cenv.adresse:
        manque.append("adresse inconnue : module pas encore flashe par l'outil (ni IP, ni MAC, ni version)")
    elif secrets is None:
        manque.append('depot verrouille (secrets/valeurs.ini illisible) : ni IP, ni MAC, ni version')
    else:
        try:
            ip = resoudre({'adresse': cenv.adresse}, secrets)['adresse']
        except KeyError:
            manque.append("secret de l'adresse absent de secrets/valeurs.ini : ni IP, ni MAC, ni version")
    if ip:
        try:
            info = lire_json(ip)
            if not isinstance(info, dict) or not info:
                info = {}
                manque.append('reponse inattendue a cette adresse (autre appareil ?) : piece du .cenv, ni MAC ni version')
        except (ModuleInjoignable, RuntimeError):  # RuntimeError : reponse HTTP d'erreur (429 quand /json est occupe)
            manque.append('module injoignable ou occupe : piece du .cenv, ni MAC ni version')
    mac = mac_arp(arp(ip), ip) if ip and info else None  # entree ARP fraiche seulement apres une reponse du module
    if info and not mac:
        manque.append('MAC absente de la table ARP de ce PC')
    if info and not info.get('ver'):
        manque.append('version non publiee : firmware compile sans FW_VERSION, a recompiler et flasher')
    piece = info.get('room') or cenv.reglages.get('room', '')
    if not piece:
        manque.append('piece inconnue : room vide dans le module et dans le .cenv')
    valeurs = [('Module', cenv.env), ('Piece', piece), ('IP', ip),
               ('MAC', mac), ('Version', info.get('ver'))]
    lignes = [[libelle, str(v).strip()] for libelle, v in valeurs if v and str(v).strip()]
    return {'env': cenv.env, 'lignes': lignes, 'texte': '\n'.join(f'{l} : {v}' for l, v in lignes), 'manque': manque}
