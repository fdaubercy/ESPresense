# Suivi des plans de travail

Trace des plans de travail du fork ESPresense (`tasks/plans/`, format `tasks/plans/_FORMAT.md`).
Une ligne par plan actif, les plans clos en une ligne par famille. Le détail (étapes, preuves) est dans le plan.
Avancement = moyenne des % des actions `## A<n>` (même calcul que la vue « Suivi du plan » de VS Code).
Mise à jour seule dès qu'un plan change (extension VS Code) ; sans VS Code : `node .claude/hooks/index_plans.mjs`.

<!-- debut-index-plans : bloc regenere par .claude/hooks/index_plans.mjs, ne pas editer -->

10 plans : 2 actif, 8 en-pause, 0 clos.

### depot

| Plan | Objectif | Avancement | Attend | Mis à jour |
|---|---|---|---|---|
| [contributions-amont](plans/contributions-amont.md) | Proposer à ESPresense/ESPresense les améliorations utiles nées du fork, et repérer les dépôts liés à reprendre | 0 % (0/2), en pause | — | 2026-12-13 |

### firmware

| Plan | Objectif | Avancement | Attend | Mis à jour |
|---|---|---|---|---|
| [berry-etude](plans/berry-etude.md) | Décider, par un essai jetable, si un moteur Berry sur ESP32-S3 avec PSRAM apporte assez pour être intégré | 0 % (0/2), en pause | 1 sur carte | 2026-12-13 |

### modules

| Plan | Objectif | Avancement | Attend | Mis à jour |
|---|---|---|---|---|
| [module-cuisine](plans/module-cuisine.md) | Le module de la cuisine publie la présence BLE de la pièce sur le broker, réglé et sauvegardé depuis son .cenv | 0 % (0/6), en pause | 2 sur carte | 2026-12-13 |

### outils

| Plan | Objectif | Avancement | Attend | Mis à jour |
|---|---|---|---|---|
| [outil-module](plans/outil-module.md) | Déployer et régler un module depuis son seul fichier .cenv par une commande python outils_espresense/module.py | 0 % (0/22) | 3 sur carte | 2026-12-13 |
| [annuaire](plans/annuaire.md) | Une page locale qui liste, lance et arrête les outils du dépôt, sur le modèle allégé de l'annuaire WLED | 0 % (0/3), en pause | 1 à vous | 2026-12-13 |
| [configurateur-env](plans/configurateur-env.md) | Créer ou modifier un .cenv dans une page à champs, listes, cases et volets, sans éditer le fichier à la main | 0 % (0/2), en pause | — | 2026-12-13 |
| [etiquettes-qr](plans/etiquettes-qr.md) | Chaque module affiche et porte sur une étiquette un QR code de ses informations principales | 0 % (0/2), en pause | — | 2026-12-13 |
| [partitions](plans/partitions.md) | Pouvoir composer une table de partitions avec un système de fichiers plus grand le jour où un module en aura… | 0 % (0/1), en pause | — | 2026-12-13 |
| [syslog](plans/syslog.md) | Les journaux de chaque module arrivent dans le serveur syslog de la maison sans modifier le firmware | 0 % (0/2), en pause | 1 à vous | 2026-12-13 |

### socle

| Plan | Objectif | Avancement | Attend | Mis à jour |
|---|---|---|---|---|
| [socle-depot](plans/socle-depot.md) | Un dépôt où l'on compile esp32s3 sous Windows, où les secrets sont chiffrés et où les règles du fork sont écr… | 86 % (20/23) | — | 2026-12-13 |

<!-- fin-index-plans -->
