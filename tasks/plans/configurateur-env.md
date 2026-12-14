---
chantier: configurateur-env
titre: Configurateur d'environnement
objectif: Créer ou modifier un .cenv dans une page à champs, listes, cases et volets, sans éditer le fichier à la main
statut: en-pause
cree: 2026-12-13
maj: 2026-12-13
famille: outils
parent: annuaire
liens: outil-module
spec: 2026-12-13-squelette-depot-design.md
---
# Configurateur d'environnement

## Contexte

Canevas : actions à détailler (fichiers, interfaces, bancs) avec la skill superpowers:writing-plans au moment
d'ouvrir le chantier. Conception : `docs/superpowers/specs/2026-12-13-squelette-depot-design.md`.

Les listes viennent du code : bases de `envs.cmake`, lieux connus, clés de réglage lues sur un module ou dans
`main/` ; les secrets sont choisis par leur nom `@secret:`, jamais saisis.

## A1 : Formulaire
- [ ] Page de l'annuaire : volets Module, Compilation, Réglages, Wi-Fi ; validation à la frappe (règles de `lire_cenv`).
## A2 : Écriture
- [ ] Différentiel avant écriture du `.cenv`, création du dossier `modules/<étage>/<local>/` pour un nouveau module.
