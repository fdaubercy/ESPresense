# Suivi des plans de travail

Trace des plans de travail du fork ESPresense (`tasks/plans/`, format `tasks/plans/_FORMAT.md`).
Une ligne par plan actif, les plans clos en une ligne par famille. Le détail (étapes, preuves) est dans le plan.
Avancement = moyenne des % des actions `## A<n>` (même calcul que la vue « Suivi du plan » de VS Code).
Mise à jour seule dès qu'un plan change (extension VS Code) ; sans VS Code : `node .claude/hooks/index_plans.mjs`.

<!-- debut-index-plans : bloc regenere par .claude/hooks/index_plans.mjs, ne pas editer -->

10 plans : 1 actif, 4 en-pause, 5 clos.

### depot

| Plan | Objectif | Avancement | Attend | Mis à jour |
|---|---|---|---|---|
| [contributions-amont](plans/contributions-amont.md) | Proposer à ESPresense/ESPresense les améliorations utiles nées du fork, et repérer les dépôts liés à reprendre | 0 % (0/2), en pause | — | 2026-12-13 |

### firmware

| Plan | Objectif | Avancement | Attend | Mis à jour |
|---|---|---|---|---|
| [berry-etude](plans/berry-etude.md) | Décider, par un essai jetable, si un moteur Berry sur ESP32-S3 avec PSRAM apporte assez pour être intégré | 0 % (0/2), en pause | 1 sur carte | 2026-12-13 |

### outils

| Plan | Objectif | Avancement | Attend | Mis à jour |
|---|---|---|---|---|
| [etiquettes-qr](plans/etiquettes-qr.md) | Imprimer pour chaque module une étiquette QR lisible (env, pièce, IP, MAC, version) sans toucher au firmware | 92 % (11/13) | 1 sur carte | 2026-12-15 |
| [partitions](plans/partitions.md) | Pouvoir composer une table de partitions avec un système de fichiers plus grand le jour où un module en aura… | 0 % (0/1), en pause | — | 2026-12-13 |
| [syslog](plans/syslog.md) | Les journaux de chaque module arrivent dans le serveur syslog de la maison sans modifier le firmware | 0 % (0/2), en pause | 1 à vous | 2026-12-13 |

### Plans clos

- modules (1) : [module-cuisine](plans/module-cuisine.md)
- outils (3) : [configurateur-env](plans/configurateur-env.md), [annuaire](plans/annuaire.md), [outil-module](plans/outil-module.md)
- socle (1) : [socle-depot](plans/socle-depot.md)

<!-- fin-index-plans -->
