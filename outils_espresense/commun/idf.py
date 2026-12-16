"""Compilation d'un module avec ESP-IDF sous Windows : rejoue la logique de build.sh (bash, inutilisable ici)."""
import json
import os
import re
import subprocess
from pathlib import Path

DEPOT = Path(__file__).resolve().parents[2]
IDF_EXPORT = Path(r'C:\esp\v5.4.4\esp-idf\export.ps1')
CACHE = Path(os.environ.get('LOCALAPPDATA', Path.home())) / 'outils_espresense' / 'idf_env.json'
TAILLE_MAX = 0x1E0000  # app0/app1, partitions_singleapp.csv
CIBLES = ('esp32c3', 'esp32c6', 'esp32s3')  # build.sh : tout le reste est esp32


def version_fork() -> str:
    """Version publiee par le module : derniere etiquette de l'amont, commits du fork depuis, commit (v5.0.1-37-g1234567).
    Avec une version, un module en auto_update = true se remplace par le firmware officiel (Updater.cpp)."""
    r = subprocess.run(['git', 'describe', '--tags', '--always'], cwd=DEPOT, capture_output=True, text=True, check=True)
    return r.stdout.strip()


def commande_build(env: str, base: str, defs: list) -> tuple:
    """Arguments d'idf.py et variables d'environnement pour compiler `env` depuis la base `base` (logique de build.sh)."""
    cible = next((c for c in CIBLES if base.startswith(c)), 'esp32')
    defaults = 'sdkconfig.defaults'
    if '-cdc' in base:
        defaults += ';sdkconfig.cdc'
    if '-verbose' in base:
        defaults += ';sdkconfig.verbose'
    dossier = Path('build') / env
    # FORK_DEFS toujours passe, meme vide : le cache CMake garderait sinon un define retire du .cenv
    cmd = ['-B', str(dossier), f'-DSDKCONFIG={dossier / "sdkconfig"}', f'-DSDKCONFIG_DEFAULTS={defaults}',
           f'-DFW_ENV={env}', f'-DFW_VERSION={version_fork()}', f'-DFORK_DEFS={";".join(defs)}', 'build']
    return cmd, {'IDF_TARGET': cible}


def fork_defs(compilation: dict) -> list:
    defs = []
    for nom, val in compilation.items():
        if ';' in nom or ';' in val:
            raise ValueError(f'[compilation] {nom} : le « ; » separe les defines dans FORK_DEFS, il est interdit')
        defs.append(f'{nom}={val}' if val else nom)
    return defs


def garder_variable(nom: str) -> bool:
    return nom.upper() == 'PATH' or re.match(r'(IDF|ESP|OPENOCD)_', nom.upper()) is not None


def sans_msys(env: dict) -> dict:
    """export.ps1 et idf.py refusent de tourner sous MSys : retirer MSYSTEM herite de Git Bash."""
    return {k: v for k, v in env.items() if k.upper() != 'MSYSTEM'}


def environnement_idf() -> dict:
    """Environnement d'ESP-IDF (PATH, IDF_*...) lu par export.ps1, mis en cache tant qu'export.ps1 ne change pas."""
    marque = IDF_EXPORT.stat().st_mtime
    if CACHE.exists():
        lu = json.loads(CACHE.read_text(encoding='utf-8'))
        if lu.get('marque') == marque:
            return lu['env']
    script = f". '{IDF_EXPORT}' *> $null; [Environment]::GetEnvironmentVariables() | ConvertTo-Json -Compress"
    sortie = subprocess.run(['powershell', '-NoProfile', '-Command', script], capture_output=True, text=True, check=True,
                            env=sans_msys(dict(os.environ))).stdout
    env = {k: v for k, v in json.loads(sortie).items() if garder_variable(k)}
    if 'IDF_PATH' not in env:
        raise RuntimeError(f'{IDF_EXPORT} n a pas defini IDF_PATH : ESP-IDF est-il installe ?')
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps({'marque': marque, 'env': env}), encoding='utf-8')
    return env


def python_idf(idf: dict) -> Path:
    """Python du venv d'ESP-IDF (il a esptool et pyserial, le Python du systeme non)."""
    return Path(idf['IDF_PYTHON_ENV_PATH']) / 'Scripts' / 'python.exe'


def idf_py(args: list, env_sup: dict, journal: Path) -> None:
    """Lance idf.py dans l'environnement d'ESP-IDF, sortie dans `journal` (jamais a la racine du depot)."""
    idf = environnement_idf()
    env = sans_msys({**os.environ, **idf, **env_sup})
    python = python_idf(idf)
    journal.parent.mkdir(parents=True, exist_ok=True)
    with open(journal, 'w', encoding='utf-8', errors='replace') as f:
        r = subprocess.run([str(python), str(Path(idf['IDF_PATH']) / 'tools' / 'idf.py'), *args],
                           cwd=DEPOT, env=env, stdout=f, stderr=subprocess.STDOUT)
    if r.returncode:
        raise RuntimeError(f'idf.py a echoue (code {r.returncode}) : voir {journal}')


def compiler(cenv) -> Path:
    args, env_sup = commande_build(cenv.env, cenv.base, fork_defs(cenv.compilation))
    idf_py(args, env_sup, DEPOT / 'build' / cenv.env / 'build_outil.log')
    binaire = DEPOT / 'build' / cenv.env / 'espresense.bin'
    if binaire.stat().st_size > TAILLE_MAX:
        raise RuntimeError(f'{binaire.name} fait {binaire.stat().st_size} octets, plus que la partition (0x1E0000)')
    return binaire
