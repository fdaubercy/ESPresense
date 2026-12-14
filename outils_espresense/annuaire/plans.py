"""Progression des plans de tasks/plans/ : lue par plans.mjs avec l'analyseur de tasks/README.md (index_plans.mjs)."""
import json, subprocess
from pathlib import Path
from time import monotonic

SCRIPT = Path(__file__).with_name('plans.mjs')
DUREE_CACHE = 5  # s : une page qui interroge en boucle ne relance pas node a chaque appel
_cache = {}  # dossier du depot -> (instant, plans)


def plans(depot: Path) -> list:
    maintenant, cle = monotonic(), str(Path(depot).resolve())
    if cle in _cache and maintenant - _cache[cle][0] < DUREE_CACHE:
        return _cache[cle][1]
    try:
        r = subprocess.run(['node', str(SCRIPT), str(Path(depot) / 'tasks' / 'plans')], capture_output=True,
                           text=True, encoding='utf-8', timeout=30)
    except FileNotFoundError:
        raise RuntimeError('node introuvable : la page Plans demande Node 22+') from None
    except subprocess.TimeoutExpired:
        raise RuntimeError('plans.mjs n a pas repondu en 30 s') from None
    if r.returncode:
        raise RuntimeError(f'plans.mjs a echoue (code {r.returncode}) : {r.stderr.strip()[-300:]}')
    _cache[cle] = (maintenant, json.loads(r.stdout))
    return _cache[cle][1]
