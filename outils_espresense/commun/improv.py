"""Client Improv serie (main/SerialImprov.cpp) : donne le Wi-Fi a un module neuf sans passer par son portail."""
import time

ENTETE = b'IMPROV'
VERSION = 1
RPC_COMMANDE, ETAT, ERREUR, RPC_REPONSE = 0x03, 0x01, 0x02, 0x04
COMMANDE_WIFI, DEMANDE_ETAT = 0x01, 0x02
PROVISIONNEMENT, PROVISIONNE = 0x03, 0x04
MAX_SSID_MDP = 124  # DecodeWifiCredentials : longueur des donnees <= 126, dont les deux octets de longueur


class PortOccupe(Exception):
    pass


def _paquet(type_: int, donnees: bytes) -> bytes:
    p = ENTETE + bytes([VERSION, type_, len(donnees)]) + donnees
    return p + bytes([sum(p) & 0xFF])


def _rpc(commande: int, donnees: bytes = b'') -> bytes:
    return _paquet(RPC_COMMANDE, bytes([commande, len(donnees)]) + donnees)


def trame_wifi(ssid: str, mdp: str) -> bytes:
    s, m = ssid.encode(), mdp.encode()
    if not s or len(s) + len(m) > MAX_SSID_MDP:
        raise ValueError(f'SSID vide ou SSID + mot de passe au-dela de {MAX_SSID_MDP} octets')
    return _rpc(COMMANDE_WIFI, bytes([len(s)]) + s + bytes([len(m)]) + m)


def trame_etat() -> bytes:
    return _rpc(DEMANDE_ETAT)


def lire_trames(octets: bytes) -> list:
    """Trames Improv valides d'un flux serie (le journal du module s'y intercale)."""
    trames, i = [], octets.find(ENTETE)
    while i >= 0:
        fin = i + 9 + (octets[i + 8] if len(octets) > i + 8 else 0)  # index de la somme de controle
        if fin < len(octets) and octets[i + 6] == VERSION and octets[fin] == sum(octets[i:fin]) & 0xFF:
            type_, d = octets[i + 7], octets[i + 9:fin]
            try:
                trames.append(_decoder(type_, d))
            except IndexError:  # longueurs internes fausses : trame ignoree
                pass
        i = octets.find(ENTETE, i + 1)
    return [t for t in trames if t]


def _decoder(type_: int, d: bytes) -> dict | None:
    if type_ == ETAT:
        return {'type': type_, 'etat': d[0]}
    if type_ == ERREUR:
        return {'type': type_, 'erreur': d[0]}
    if type_ == RPC_REPONSE:
        textes, j = [], 2
        while j < 2 + d[1]:
            textes.append(d[j + 1:j + 1 + d[j]].decode(errors='replace'))
            j += 1 + d[j]
        return {'type': type_, 'commande': d[0], 'textes': textes}
    return None


def _ouvrir(port: str):
    import serial  # pyserial : venv d'ESP-IDF, l'outil tourne avec son Python
    s = serial.Serial()
    s.port, s.baudrate, s.timeout = port, 115200, 0.2
    s.dtr = s.rts = False  # comme tools/serial_log.py : pas de reset a l'ouverture
    try:
        s.open()
    except serial.SerialException as e:
        if 'denied' in str(e).lower() or 'refus' in str(e).lower():
            raise PortOccupe(f'{port} est tenu par un autre programme') from None
        raise
    return s


def envoyer_wifi(port: str, ssid: str, mdp: str, delai: float = 30) -> str:
    """Envoie le Wi-Fi, attend le redemarrage du module, puis rend l'URL qu'il annonce. N'affiche jamais ssid ni mdp."""
    import serial
    fin = time.monotonic() + delai
    s = _ouvrir(port)
    try:
        s.write(trame_wifi(ssid, mdp))
        recu, envoye = b'', False
        while time.monotonic() < fin:
            try:
                recu += s.read(256)
            except serial.SerialException:  # USB natif : le port disparait au redemarrage
                s.close()
                time.sleep(0.5)
                try:
                    s = _ouvrir(port)
                except (serial.SerialException, PortOccupe):
                    pass
                continue
            for t in lire_trames(recu):
                if t['type'] == ERREUR and t['erreur']:
                    raise RuntimeError(f'Improv : erreur {t["erreur"]} renvoyee par le module')
                if t['type'] == ETAT and t['etat'] == PROVISIONNEMENT:
                    envoye = True  # le module a enregistre le Wi-Fi et redemarre
                if envoye and t['type'] == RPC_REPONSE and t['textes']:
                    return t['textes'][0]
            if envoye:
                recu = b''  # apres le redemarrage, ne garder que les trames du nouveau demarrage
                s.write(trame_etat())
                time.sleep(1)
        raise TimeoutError(f'{port} : pas d URL du module en {delai:.0f} s (Wi-Fi refuse ou hors de portee ?)')
    finally:
        s.close()
