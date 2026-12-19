import shutil, tempfile, unittest
from pathlib import Path
from unittest import mock

from outils_espresense.annuaire import plans as p
from outils_espresense.tests.test_cenv import RACINE, ecrit

PLAN = """---
chantier: essai
statut: actif
famille: outils
---
# Essai
## A1 : Premier
- [x] a - preuve : x
- [ ] b <script>alert(1)</script>
## A2 : Second
- [ ] c
- [ ] d
- [ ] e
"""


@unittest.skipIf(shutil.which('node') is None, 'node absent : la page Plans demande Node')
class TestPlans(unittest.TestCase):
    def test_memes_chiffres_que_readme(self):
        readme = (RACINE / 'tasks' / 'README.md').read_text(encoding='utf-8').splitlines()
        ouverts = [x for x in p.plans(RACINE) if x['statut'] != 'clos']
        if not ouverts:
            self.skipTest('aucun plan ouvert dans le depot : rien a comparer')
        for x in ouverts:
            ligne = next(l for l in readme if f'[{x["nom"]}](plans/' in l)
            self.assertIn(f'{x["global"]} % ({x["fait"]}/{x["total"]})', ligne)

    def test_prochaines_dans_l_ordre(self):
        with tempfile.TemporaryDirectory() as d:
            ecrit(d, 'tasks/plans/essai.md', PLAN)
            ecrit(d, 'tasks/plans/_FORMAT.md', '# pas un plan')
            [x] = p.plans(Path(d))
        self.assertEqual((x['nom'], x['global'], x['fait'], x['total']), ('essai', 25, 1, 5))
        self.assertEqual([(e['action'], e['texte']) for e in x['prochaines']],
                         [('A1', 'b <script>alert(1)</script>'), ('A2', 'c'), ('A2', 'd')])

    def test_cache_cinq_secondes(self):
        with tempfile.TemporaryDirectory() as d:
            ecrit(d, 'tasks/plans/essai.md', PLAN)
            vrai = p.subprocess.run
            with mock.patch.object(p.subprocess, 'run', side_effect=vrai) as lance, \
                    mock.patch.object(p, 'monotonic', side_effect=[100.0, 103.0, 106.0]):
                premier, second, troisieme = p.plans(Path(d)), p.plans(Path(d)), p.plans(Path(d))
        self.assertEqual(premier, second)
        self.assertEqual(lance.call_count, 2)  # 2e appel servi par le cache, 3e au-dela de 5 s : node relance

    def test_page_sans_innerHTML(self):
        self.assertNotIn('innerHTML', (RACINE / 'outils_espresense/annuaire/page.html').read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
