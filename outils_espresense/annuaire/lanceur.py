"""Lanceur de l'annuaire : une commande a la fois, console dans un fichier, reponse par l'entree standard, arret de l'arbre.

L'entree standard reste ouverte : une commande qui demande « Appliquer ? [o/N] » (module.demander) recoit la reponse
des boutons de la page, et le differentiel affiche est celui que le meme processus applique.
Chaque commande vit dans un Job Object Windows (KILL_ON_JOB_CLOSE) : ses petits-enfants (PowerShell, idf.py, esptool)
y entrent avec elle, restent visibles apres la mort de module.py, s'arretent avec elle et meurent avec l'annuaire.
"""
import ctypes, os, subprocess, threading, time
from pathlib import Path

from outils_espresense.commun.idf import DEPOT

MARQUEUR = '[o/N] '  # fin de l'invite de module.demander (banc : test_annuaire_module)
TAILLE_LUE = 64 * 1024
CREATE_NO_WINDOW = 0x08000000
TAILLE_JOURNAL = 4096
KILL_ON_JOB_CLOSE = 0x2000
CLASSE_LIMITES, CLASSE_COMPTES = 9, 1  # JobObjectExtendedLimitInformation, JobObjectBasicAccountingInformation


class _Limites(ctypes.Structure):  # JOBOBJECT_EXTENDED_LIMIT_INFORMATION (repris de WLED annuaire_lanceur.py)
    _fields_ = [('PerProcessUserTimeLimit', ctypes.c_int64), ('PerJobUserTimeLimit', ctypes.c_int64),
                ('LimitFlags', ctypes.c_uint32), ('MinimumWorkingSetSize', ctypes.c_size_t),
                ('MaximumWorkingSetSize', ctypes.c_size_t), ('ActiveProcessLimit', ctypes.c_uint32),
                ('Affinity', ctypes.c_size_t), ('PriorityClass', ctypes.c_uint32), ('SchedulingClass', ctypes.c_uint32),
                ('IoInfo', ctypes.c_ulonglong * 6), ('ProcessMemoryLimit', ctypes.c_size_t),
                ('JobMemoryLimit', ctypes.c_size_t), ('PeakProcessMemoryUsed', ctypes.c_size_t),
                ('PeakJobMemoryUsed', ctypes.c_size_t)]


class _Comptes(ctypes.Structure):  # JOBOBJECT_BASIC_ACCOUNTING_INFORMATION
    _fields_ = [('TotalUserTime', ctypes.c_int64), ('TotalKernelTime', ctypes.c_int64),
                ('ThisPeriodTotalUserTime', ctypes.c_int64), ('ThisPeriodTotalKernelTime', ctypes.c_int64),
                ('TotalPageFaultCount', ctypes.c_uint32), ('TotalProcesses', ctypes.c_uint32),
                ('ActiveProcesses', ctypes.c_uint32), ('TotalTerminatedProcesses', ctypes.c_uint32)]


_k32 = ctypes.WinDLL('kernel32', use_last_error=True)
for _nom, _res, _args in (('CreateJobObjectW', ctypes.c_void_p, [ctypes.c_void_p, ctypes.c_wchar_p]),
                          ('SetInformationJobObject', ctypes.c_int, [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_uint32]),
                          ('QueryInformationJobObject', ctypes.c_int,
                           [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_uint32, ctypes.c_void_p]),
                          ('AssignProcessToJobObject', ctypes.c_int, [ctypes.c_void_p, ctypes.c_void_p]),
                          ('TerminateJobObject', ctypes.c_int, [ctypes.c_void_p, ctypes.c_uint]),
                          ('CloseHandle', ctypes.c_int, [ctypes.c_void_p])):
    getattr(_k32, _nom).restype, getattr(_k32, _nom).argtypes = _res, _args


def _nouveau_job(handle_processus: int):
    """Job qui tue tout a sa fermeture, avec le processus dedans ; OSError si Windows refuse."""
    job = _k32.CreateJobObjectW(None, None)
    info = _Limites(LimitFlags=KILL_ON_JOB_CLOSE)
    if not job or not _k32.SetInformationJobObject(job, CLASSE_LIMITES, ctypes.byref(info), ctypes.sizeof(info)) \
            or not _k32.AssignProcessToJobObject(job, handle_processus):
        erreur = ctypes.get_last_error()
        if job:
            _k32.CloseHandle(job)
        raise OSError(f'Job Object refuse par Windows (erreur {erreur})')
    return job


class Occupe(Exception):
    pass


class Lanceur:
    def __init__(self, dossier: Path, nom: str = 'module'):
        self.console = Path(dossier) / 'consoles' / f'{nom}.log'
        self._proc = None
        self._job = None
        self._journal, self._debut = None, 0.0
        self._cmd = []
        self._taille_reponse = -1  # taille de la console a la derniere reponse : l'invite y est deja traitee
        self._verrou = threading.Lock()

    def _en_cours(self) -> bool:
        """Un processus du job vit encore : la commande, ou un petit-enfant reste apres elle (esptool tient le port)."""
        if self._job is None:
            return False
        c = _Comptes()
        if not _k32.QueryInformationJobObject(self._job, CLASSE_COMPTES, ctypes.byref(c), ctypes.sizeof(c), None):
            return self._proc.poll() is None
        return c.ActiveProcesses > 0

    def _fermer_job(self) -> None:
        if self._job is not None:
            _k32.CloseHandle(self._job)  # KILL_ON_JOB_CLOSE : ce qui restait meurt ici
            self._job = None

    def lance(self, cmd: list, journal: Path | None = None) -> None:
        with self._verrou:
            if self._en_cours():
                raise Occupe('une commande tourne deja : attendre sa fin ou l arreter')
            self._fermer_entree()
            self._fermer_job()
            self.console.parent.mkdir(parents=True, exist_ok=True)
            with open(self.console, 'wb') as sortie:
                self._proc = subprocess.Popen(
                    cmd, stdin=subprocess.PIPE, stdout=sortie, stderr=subprocess.STDOUT, cwd=DEPOT,
                    env={**os.environ, 'PYTHONUNBUFFERED': '1', 'PYTHONIOENCODING': 'utf-8'},
                    creationflags=CREATE_NO_WINDOW)
            try:
                self._job = _nouveau_job(int(self._proc._handle))  # avant que module.py ait lance ses enfants
            except OSError:
                self._proc.kill()
                raise
            self._cmd, self._taille_reponse = list(cmd), -1
            self._journal, self._debut = journal, time.time()

    def _lire(self) -> tuple:
        """(taille, fin de la console), sans caractere coupe en tete de la fenetre."""
        try:
            with open(self.console, 'rb') as f:
                taille = f.seek(0, os.SEEK_END)
                f.seek(max(0, taille - TAILLE_LUE))
                brut = f.read()
        except OSError:
            return 0, ''
        if taille > TAILLE_LUE:
            brut = brut.lstrip(bytes(range(0x80, 0xC0)))  # octets de suite UTF-8 d'un caractere commence avant
        return taille, brut.decode('utf-8', errors='replace')

    def _attend(self, taille: int, console: str) -> bool:
        return self._en_cours() and console.endswith(MARQUEUR) and taille != self._taille_reponse

    def repond(self, oui: bool) -> None:
        with self._verrou:
            if not self._attend(*self._lire()):  # reponse avant l'invite ou en double : jamais mise en tampon
                raise ValueError('aucune confirmation demandee')
            self._taille_reponse = self._lire()[0]
            try:
                self._proc.stdin.write(b'o\n' if oui else b'n\n')
                self._proc.stdin.flush()
            except OSError:  # commande finie entre-temps
                pass

    def arrete(self) -> None:
        """Tue tout le job (PowerShell, idf.py, esptool lances par module.py), petits-enfants orphelins compris."""
        with self._verrou:
            if not self._en_cours():
                return
            _k32.TerminateJobObject(self._job, 1)
            fin = time.monotonic() + 5
            while self._en_cours() and time.monotonic() < fin:
                time.sleep(0.05)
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
        self._fermer_job()

    def _lire_journal(self) -> str:
        """Fin du journal de build, s'il a ete ecrit depuis le lancement (celui d'un build precedent n'est pas montre)."""
        try:
            if self._journal is None or self._journal.stat().st_mtime < self._debut - 1:
                return ''
            with open(self._journal, 'rb') as f:
                f.seek(max(0, f.seek(0, os.SEEK_END) - TAILLE_JOURNAL))
                brut = f.read()
        except OSError:
            return ''
        return brut.lstrip(bytes(range(0x80, 0xC0))).decode('utf-8', errors='replace')

    def etat(self) -> dict:
        en_cours = self._en_cours()
        taille, console = self._lire()
        return {'commande': ' '.join(self._cmd[3:]), 'en_cours': en_cours,
                'code': None if en_cours or self._proc is None else self._proc.poll(), 'console': console,
                'attend': self._attend(taille, console), 'journal': self._lire_journal()}
