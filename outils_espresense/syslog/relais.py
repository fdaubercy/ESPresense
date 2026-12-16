"""Relais du journal d'un module (miroir TCP 6053, main/Logger.cpp) vers un serveur syslog UDP.

Le miroir n'a qu'un client, le dernier connecte chasse le precedent : apres une coupure, attendre avant de revenir.
Rien de ce qui est relaye n'est affiche (une ligne peut porter l'identifiant d'un telephone), aucune IP non plus.
"""
import re
import socket
import threading
import time
from typing import Callable

PORT_JOURNAL = 6053
RECEPTEUR = ('127.0.0.1', 514)  # serveur syslog de Tasmota, sur ce PC
ATTENTE = 30  # secondes avant de revenir : laisse la place a un autre lecteur du journal
LIGNE_MAX = 1024  # octets gardes sans fin de ligne
LOCAL0 = 16 * 8
NIVEAUX = {'E': 3, 'W': 4, 'I': 6, 'D': 7, 'V': 7}


def severite(ligne: str) -> int:
    """Severite syslog d'apres le prefixe d'ESP_LOGx ; INFO pour les Log.printf du firmware, sans prefixe."""
    if ligne.startswith('[ERROR]'):
        return 3
    m = re.match(r'([EWIDV]) \(', ligne)
    return NIVEAUX[m[1]] if m else 6


def trame(env: str, ligne: str) -> bytes:
    """RFC 5424, horodatage absent : le serveur date a la reception."""
    return f'<{LOCAL0 + severite(ligne)}>1 - {env} espresense - - - {ligne}'.encode('utf-8')


def decouper(tampon: bytes) -> tuple[list[str], bytes]:
    """(lignes completes, reste) ; coupe en octets : un caractere UTF-8 peut arriver en deux paquets."""
    *completes, reste = tampon.split(b'\n')
    lignes = [l.rstrip(b'\r').decode('utf-8', errors='replace') for l in completes]
    if len(reste) > LIGNE_MAX:
        lignes.append(reste.decode('utf-8', errors='replace') + ' [coupe]')
        reste = b''
    return [l for l in lignes if l], reste


class Relais:
    def __init__(self, env: str, adresse: Callable[[], str], recepteur=RECEPTEUR, port: int = PORT_JOURNAL,
                 attente: float = ATTENTE):
        self.env, self.adresse, self.port, self.attente = env, adresse, port, attente
        self._etat, self._lignes, self._derniere, self._recepteur = 'premier essai', 0, None, True
        self._udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self._udp.connect(recepteur)  # connectee : seule facon de savoir que personne n'ecoute
        self._udp.setblocking(False)

    def etat(self) -> dict:
        return {'env': self.env, 'etat': self._etat, 'lignes': self._lignes, 'derniere': self._derniere,
                'recepteur': self._recepteur}

    def _passe_a(self, etat: str) -> None:
        if etat != self._etat:
            self._etat = etat
            print(f'{self.env} : {etat}', flush=True)

    def _envoyer(self, ligne: str) -> None:
        # shortcut: Windows limite ses refus UDP, compte et presence faux vers 200 lignes/s sans serveur ; a revoir si un
        # module devient aussi bavard (mesure : 1 ligne en 20 s)
        try:
            self._udp.send(trame(self.env, ligne))
            self._udp.recv(1)
        except BlockingIOError:  # rien a lire : pas de refus
            present = True
        except OSError:  # ConnectionResetError sous Windows : personne n'ecoute, la ligne est perdue
            present = False
        else:
            present = True
        if present:
            self._lignes += 1
            self._derniere = time.strftime('%H:%M:%S')
        if present != self._recepteur:
            self._recepteur = present
            print(f'{self.env} : serveur syslog {"present" if present else "absent (lignes perdues)"}', flush=True)

    def _session(self, arret: threading.Event) -> None:
        try:
            adresse = self.adresse()  # relue a chaque fois : elle change apres un flash ou un nouveau bail
        except (KeyError, ValueError, OSError):
            return self._passe_a('sans adresse')
        try:
            tcp = socket.create_connection((adresse, self.port), timeout=5)
        except (OSError, UnicodeError):
            return self._passe_a('injoignable')
        with tcp:
            # module redemarre ou debranche sans fermer la connexion : le voir en moins de 90 s
            tcp.ioctl(socket.SIO_KEEPALIVE_VALS, (1, 30000, 5000))
            tcp.settimeout(1)
            self._passe_a('connecte')
            reste = b''
            while not arret.is_set():
                try:
                    recu = tcp.recv(4096)
                except TimeoutError:
                    continue
                except OSError:
                    break
                if not recu:
                    break
                lignes, reste = decouper(reste + recu)
                for ligne in lignes:
                    self._envoyer(ligne)
            for ligne in decouper(reste + b'\n')[0]:
                self._envoyer(ligne)
        self._passe_a('coupe')

    def boucler(self, arret: threading.Event) -> None:
        with self._udp:
            while not arret.is_set():
                self._session(arret)
                arret.wait(self.attente)
