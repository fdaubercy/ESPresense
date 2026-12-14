"""Lanceur de l'annuaire : une commande a la fois, console dans un fichier, reponse par l'entree standard, arret de l'arbre.

L'entree standard reste ouverte : une commande qui demande « Appliquer ? [o/N] » (module.demander) recoit la reponse
des boutons de la page, et le differentiel affiche est celui que le meme processus applique.
"""
import os, subprocess, threading
from pathlib import Path

from outils_espresense.commun.idf import DEPOT

MARQUEUR = '[o/N] '  # fin de l'invite de module.demander (banc : test_annuaire_module)
TAILLE_LUE = 64 * 1024
CREATE_NO_WINDOW = 0x08000000


class Occupe(Exception):
    pass


class Lanceur:
    def __init__(self, dossier: Path):
        self.console = Path(dossier) / 'consoles' / 'module.log'
        self._proc = None
        self._cmd = []
        self._taille_reponse = -1  # taille de la console a la derniere reponse : l'invite y est deja traitee
        self._verrou = threading.Lock()

    def _en_cours(self) -> bool:
        return self._proc is not None and self._proc.poll() is None

    def lance(self, cmd: list) -> None:
        with self._verrou:
            if self._en_cours():
                raise Occupe('une commande tourne deja : attendre sa fin ou l arreter')
            self._fermer_entree()
            self.console.parent.mkdir(parents=True, exist_ok=True)
            with open(self.console, 'wb') as sortie:
                self._proc = subprocess.Popen(
                    cmd, stdin=subprocess.PIPE, stdout=sortie, stderr=subprocess.STDOUT, cwd=DEPOT,
                    env={**os.environ, 'PYTHONUNBUFFERED': '1', 'PYTHONIOENCODING': 'utf-8'},
                    creationflags=CREATE_NO_WINDOW if os.name == 'nt' else 0)
            self._cmd, self._taille_reponse = list(cmd), -1

    def repond(self, oui: bool) -> None:
        with self._verrou:
            if not self._en_cours():
                raise ValueError('aucune commande en cours')
            self._taille_reponse = self.console.stat().st_size
            try:
                self._proc.stdin.write(b'o\n' if oui else b'n\n')
                self._proc.stdin.flush()
            except OSError:  # commande finie entre-temps
                pass

    def arrete(self) -> None:
        """Tue l'arbre entier (PowerShell, idf.py, esptool lances par module.py), pas seulement module.py."""
        with self._verrou:
            if not self._en_cours():
                return
            subprocess.run(['taskkill', '/T', '/F', '/PID', str(self._proc.pid)], capture_output=True)
            try:
                self._proc.wait(5)
            except subprocess.TimeoutExpired:
                pass

    def _fermer_entree(self) -> None:
        if self._proc is not None and self._proc.stdin and not self._proc.stdin.closed:
            self._proc.stdin.close()

    def fermer(self) -> None:
        self.arrete()
        self._fermer_entree()

    def etat(self) -> dict:
        en_cours = self._en_cours()
        try:
            with open(self.console, 'rb') as f:
                taille = f.seek(0, os.SEEK_END)
                f.seek(max(0, taille - TAILLE_LUE))
                console = f.read().decode('utf-8', errors='replace')
        except OSError:
            taille, console = 0, ''
        return {'commande': ' '.join(self._cmd[3:]), 'en_cours': en_cours,
                'code': None if en_cours or self._proc is None else self._proc.returncode, 'console': console,
                'attend': en_cours and console.endswith(MARQUEUR) and taille != self._taille_reponse}
