// Plans pour l'annuaire : meme analyseur et meme tri que tasks/README.md (index_plans.mjs), en JSON sur la sortie.
//   node outils_espresense/annuaire/plans.mjs <dossier tasks/plans>
import { lignes } from "../../.claude/hooks/index_plans.mjs"
import { prochaines } from "../../.claude/mods/suivi-plan/hooks/parseur-plan.mjs"

process.stdout.write(JSON.stringify(lignes(process.argv[2]).map(({ nom, a }) => ({
  nom: nom.replace(/\.md$/i, ""), titre: a.titre, statut: a.meta.statut ?? "", famille: a.meta.famille ?? "",
  objectif: a.meta.objectif ?? "", maj: a.meta.maj ?? "", global: a.global, fait: a.fait, total: a.total,
  prochaines: prochaines(a, 3).map(e => ({ action: e.action, texte: e.texte })),
}))))
