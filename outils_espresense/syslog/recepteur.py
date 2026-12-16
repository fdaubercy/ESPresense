"""Bouton « Serveur syslog » de l'annuaire : lance le serveur syslog du depot Tasmota voisin, sans le modifier.

python -m outils_espresense.syslog.recepteur [--port 7200]. Page limitee a ce PC (--local) : pour la lire depuis un
autre appareil, lancer le serveur depuis l'annuaire de Tasmota.
"""
import argparse
import re
import socket
import subprocess
import sys
import time
from pathlib import Path

from outils_espresense.annuaire import presence
from outils_espresense.annuaire.serveur import port_valide
from outils_espresense.commun.idf import DEPOT

PORT = 7200
NOM = 'Serveur syslog (Tasmota)'  # = OutilPage.nom de registre.OUTILS_PAGE (fiche de presence)
TASMOTA = DEPOT.parent / 'Tasmota'
SCRIPT = TASMOTA / 'outils_docs' / 'scripts_python' / 'outils_pc' / 'syslog_tasmota.py'
CONFIG = TASMOTA / 'tasmota' / 'user_config_override.h'  # peut porter des mots de passe : n'en sortir que le port


def port_syslog(config: Path = CONFIG) -> int:
    """Port UDP ecoute par le serveur syslog : SYS_LOG_PORT de Tasmota, lu comme lui (lit_config_syslog), sinon 514."""
    try:
        texte = config.read_text(encoding='utf-8', errors='replace')
    except OSError:
        return 514
    m = re.search(r'^\s*#define\s+SYS_LOG_PORT\s+"?(\d+)', texte, re.M)
    return int(m[1]) if m and 0 < int(m[1]) < 65536 else 514


def page_ouverte(port: int) -> bool:
    with socket.socket() as s:
        s.settimeout(0.5)
        return s.connect_ex(('127.0.0.1', port)) == 0


def main(argv: list | None = None, script: Path = SCRIPT) -> int:
    p = argparse.ArgumentParser(description='Serveur syslog de Tasmota (guide : outils_docs/guides_outils/syslog.md)')
    p.add_argument('--port', type=port_valide, default=PORT)
    a = p.parse_args(argv)
    if page_ouverte(a.port):
        print(f'Port {a.port} deja pris (serveur syslog deja lance ailleurs ?) : http://127.0.0.1:{a.port}/')
        return 0
    if not script.is_file():
        print(f'Serveur syslog introuvable : depot Tasmota attendu a cote de celui-ci ({script.name})')
        return 1
    serveur = subprocess.Popen([sys.executable, '-u', str(script), '--http', str(a.port), '--journal', '--local',
                                '--sans-navigateur'])
    try:
        while serveur.poll() is None and not page_ouverte(a.port):
            time.sleep(0.1)
        if serveur.poll() is None:
            presence.ecrire_fiche(presence.dossier_presence(presence.dossier_donnees()), NOM, a.port)
        return serveur.wait()
    except KeyboardInterrupt:
        return 0
    finally:
        serveur.terminate()


if __name__ == '__main__':
    raise SystemExit(main())
