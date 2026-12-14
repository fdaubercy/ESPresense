"""Progression des plans de tasks/plans/ : lue par plans.mjs avec l'analyseur de tasks/README.md (index_plans.mjs)."""
import json, subprocess
from pathlib import Path

SCRIPT = Path(__file__).with_name('plans.mjs')


def plans(depot: Path) -> list:
    try:
        r = subprocess.run(['node', str(SCRIPT), str(Path(depot) / 'tasks' / 'plans')], capture_output=True,
                           text=True, encoding='utf-8', timeout=30)
    except FileNotFoundError:
        raise RuntimeError('node introuvable : la page Plans demande Node 22+') from None
    if r.returncode:
        raise RuntimeError(f'plans.mjs a echoue (code {r.returncode}) : {r.stderr.strip()[-300:]}')
    return json.loads(r.stdout)
