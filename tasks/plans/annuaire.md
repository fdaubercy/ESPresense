---
chantier: annuaire
titre: Annuaire des outils (port 7610)
objectif: Une page locale qui liste, lance et arrête les outils du dépôt, sur le modèle allégé de l'annuaire WLED
statut: en-pause
cree: 2026-12-13
maj: 2026-12-14
famille: outils
parent: outil-module
liens: configurateur-env, etiquettes-qr, syslog, partitions
spec: 2026-12-13-squelette-depot-design.md
---
# Annuaire des outils (port 7610)

## Contexte

Canevas : actions à détailler (fichiers, interfaces, bancs) avec la skill superpowers:writing-plans au moment
d'ouvrir le chantier. Conception : `docs/superpowers/specs/2026-12-13-squelette-depot-design.md`.

Modèle : `outils_wled/annuaire/` et `commun/` du fork WLED (registre en dataclass, présence par PID vérifié,
accès 127.0.0.1 ou jeton) ; détails dans `outils_docs/connaissances/REPRISES_DEPOTS_VOISINS.md`.

## A1 : Noyau
- [ ] Registre des outils, page d'accueil, présence, lancement et arrêt, console, port 7610.
## A2 : Outil de module
- [ ] Tuile « Module » : choix du module, boutons des cinq actions, différentiel affiché avant écriture.
## A3 : Progression des plans
- [ ] Page « Plans » : progression globale de tous les plans de `tasks/plans/` (statut, pourcentage, étapes faites sur le total, prochaines étapes), lue depuis le même analyseur que `tasks/README.md` (`.claude/hooks/index_plans.mjs`). Demande de l'utilisateur, 2026-12-14.
## A4 : Bancs
- [ ] Bancs du registre, du lanceur et de la sécurité (origine, jeton).
