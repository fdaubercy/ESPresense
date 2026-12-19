# Suivi des plans de travail

Trace des plans de travail du fork ESPresense (`tasks/plans/`, format `tasks/plans/_FORMAT.md`).
Une ligne par plan actif, les plans clos en une ligne par famille. Le détail (étapes, preuves) est dans le plan.
Avancement = moyenne des % des actions `## A<n>` (même calcul que la vue « Suivi du plan » de VS Code).
Mise à jour seule dès qu'un plan change (extension VS Code) ; sans VS Code : `node .claude/hooks/index_plans.mjs`.

<!-- debut-index-plans : bloc regenere par .claude/hooks/index_plans.mjs, ne pas editer -->

12 plans : 0 actif, 0 en-pause, 12 clos.

### Plans clos

- depot (1) : [contributions-amont](plans/contributions-amont.md)
- firmware (2) : [berry-etude](plans/berry-etude.md), [fichiers-firmware](plans/fichiers-firmware.md)
- modules (2) : [node-red-presence](plans/node-red-presence.md), [module-cuisine](plans/module-cuisine.md)
- outils (6) : [outil-module](plans/outil-module.md), [partitions](plans/partitions.md), [syslog](plans/syslog.md), [configurateur-env](plans/configurateur-env.md), [etiquettes-qr](plans/etiquettes-qr.md), [annuaire](plans/annuaire.md)
- socle (1) : [socle-depot](plans/socle-depot.md)

<!-- fin-index-plans -->
