"""Presence des outils a page : chaque outil depose <port>.json (nom, port, PID, debut) dans le dossier de presence.

Une fiche ne vaut que si son PID vit ET que ce processus existait a l'ecriture de la fiche (un PID reutilise par un
processus plus jeune n'est pas l'outil). Une fiche au PID mort est supprimee (outil tue sans passer par atexit).
Repris de WLED/outils_wled/annuaire/annuaire_presence.py et commun/acces_web.py.
"""
import atexit, ctypes, json, os
from datetime import datetime, timedelta
from pathlib import Path

FORMAT = '%Y-%m-%dT%H:%M:%S'
PROCESS_QUERY_LIMITED_INFORMATION = 0x1000
STILL_ACTIVE = 259

_k32 = ctypes.WinDLL('kernel32', use_last_error=True)
_k32.OpenProcess.restype, _k32.OpenProcess.argtypes = ctypes.c_void_p, [ctypes.c_uint32, ctypes.c_int, ctypes.c_uint32]
_k32.CloseHandle.argtypes = [ctypes.c_void_p]
_k32.GetExitCodeProcess.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_uint32)]
_k32.GetProcessTimes.argtypes = [ctypes.c_void_p] + [ctypes.POINTER(ctypes.c_uint64)] * 4


def dossier_donnees() -> Path:
    """Donnees des outils hors depot : OUTILS_ESPRESENSE_DOSSIER (bancs), sinon %LOCALAPPDATA%\\outils_espresense."""
    force = os.environ.get('OUTILS_ESPRESENSE_DOSSIER')
    base = os.environ.get('LOCALAPPDATA') or str(Path.home() / 'AppData' / 'Local')
    return Path(force) if force else Path(base) / 'outils_espresense'


def dossier_presence(donnees: Path) -> Path:
    d = Path(donnees) / 'presence'
    d.mkdir(parents=True, exist_ok=True)
    return d


def _ouvrir(pid):
    try:
        return _k32.OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION, 0, int(pid)) if int(pid) > 0 else None
    except (TypeError, ValueError, OverflowError):
        return None


def pid_vivant(pid) -> bool:
    h = _ouvrir(pid)
    if not h:
        return False
    try:
        code = ctypes.c_uint32()
        return bool(_k32.GetExitCodeProcess(h, ctypes.byref(code))) and code.value == STILL_ACTIVE
    finally:
        _k32.CloseHandle(h)


def _heure_creation(pid):
    h = _ouvrir(pid)
    if not h:
        return None
    try:
        t = [ctypes.c_uint64() for _ in range(4)]
        if not _k32.GetProcessTimes(h, *[ctypes.byref(x) for x in t]):
            return None
        return datetime.fromtimestamp((t[0].value - 116444736000000000) / 1e7)  # FILETIME (1601) -> heure locale
    except (OverflowError, OSError, ValueError):
        return None
    finally:
        _k32.CloseHandle(h)


def fiche_vivante(fiche: dict) -> bool:
    """La fiche est ecrite apres le bind : processus cree au plus 2 s apres « debut »."""
    try:
        debut = datetime.strptime(fiche['debut'], FORMAT)
    except (KeyError, TypeError, ValueError):
        return False
    cree = _heure_creation(fiche.get('pid')) if pid_vivant(fiche.get('pid')) else None
    return cree is not None and cree <= debut + timedelta(seconds=2)


def ecrire_fiche(dossier: Path, nom: str, port: int) -> Path:
    """Depose la fiche de ce processus (atomique : .tmp puis replace), effacee a sa sortie normale."""
    fiche = Path(dossier) / f'{int(port)}.json'
    tmp = fiche.with_name(fiche.name + '.tmp')
    tmp.write_text(json.dumps({'nom': nom, 'port': int(port), 'pid': os.getpid(),
                               'debut': datetime.now().strftime(FORMAT)}, ensure_ascii=False), encoding='utf-8')
    os.replace(tmp, fiche)
    atexit.register(_effacer, fiche)
    return fiche


def _effacer(fiche: Path) -> None:
    try:
        if json.loads(fiche.read_text(encoding='utf-8')).get('pid') == os.getpid():
            fiche.unlink()
    except (OSError, ValueError):
        pass


def lire_fiches(dossier: Path) -> dict:
    """Fiches lisibles au PID vivant, par nom (la premiere par ordre de nom de fichier) ; supprime celles au PID mort."""
    fiches = {}
    for chemin in sorted(Path(dossier).glob('*.json')):
        try:
            f = json.loads(chemin.read_text(encoding='utf-8'))
            nom, f['port'], f['pid'] = f['nom'], int(f['port']), int(f['pid'])
        except (OSError, ValueError, KeyError, TypeError, OverflowError):
            continue
        if not isinstance(nom, str):
            continue
        if not pid_vivant(f['pid']):
            try:
                chemin.unlink()
            except OSError:
                pass
            continue
        fiches.setdefault(nom, f)
    return fiches


def etat_outils(dossier: Path, outils: list, lanceurs: dict, local: bool) -> list:
    """Une entree par outil a page : marche si sa fiche est vivante ; arretable seulement s'il a ete lance d'ici."""
    fiches = lire_fiches(dossier)
    etats = []
    for o in outils:
        f = fiches.get(o.nom)
        vivante = bool(f) and fiche_vivante(f)
        ici = lanceurs[o.id].etat()
        port = f['port'] if vivante else o.port
        etats.append({'id': o.id, 'nom': o.nom, 'aide': o.aide, 'port': port, 'etat': 'marche' if vivante else 'arrete',
                      'lien': f'http://127.0.0.1:{port}/' if vivante and local else None,
                      'peut_arreter': ici['en_cours'], 'lance_ailleurs': vivante and not ici['en_cours'],
                      'console': ici['console'][-2000:]})
    return etats
