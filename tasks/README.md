# Suivi des plans de travail

Trace des plans de travail du fork ESPresense (`tasks/plans/`, format `tasks/plans/_FORMAT.md`).
Une ligne par plan actif, les plans clos en une ligne par famille. Le détail (étapes, preuves) est dans le plan.
Avancement = moyenne des % des actions `## A<n>` (même calcul que la vue « Suivi du plan » de VS Code).
Mise à jour seule dès qu'un plan change (extension VS Code) ; sans VS Code : `node .claude/hooks/index_plans.mjs`.

<!-- debut-index-plans : bloc regenere par .claude/hooks/index_plans.mjs, ne pas editer -->

11 plans : 0 actif, 1 en-pause, 10 clos.

### firmware

| Plan | Objectif | Avancement | Attend | Mis à jour |
|---|---|---|---|---|
| [berry-etude](plans/berry-etude.md) | Décider, par un essai jetable, si un moteur Berry sur ESP32-S3 avec PSRAM apporte assez pour être intégré | 0 % (0/2), en pause | 1 sur carte | 2026-12-13 |

### Plans clos

- depot (1) : [contributions-amont](plans/contributions-amont.md)
- firmware (1) : [fichiers-firmware](plans/fichiers-firmware.md)
- modules (1) : [module-cuisine](plans/module-cuisine.md)
- outils (6) : [partitions](plans/partitions.md), [syslog](plans/syslog.md), [configurateur-env](plans/configurateur-env.md), [etiquettes-qr](plans/etiquettes-qr.md), [annuaire](plans/annuaire.md), [outil-module](plans/outil-module.md)
- socle (1) : [socle-depot](plans/socle-depot.md)

<!-- fin-index-plans -->
