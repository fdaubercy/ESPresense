---
chantier: berry-etude
titre: Étude : Berry dans ESPresense
objectif: Décider, par un essai jetable, si un moteur Berry sur ESP32-S3 avec PSRAM apporte assez pour être intégré
statut: en-pause
cree: 2026-12-13
maj: 2026-12-13
famille: firmware
parent: 
liens: partitions, contributions-amont
spec: 2026-12-13-squelette-depot-design.md
---
# Étude : Berry dans ESPresense

## Contexte

Canevas : actions à détailler (fichiers, interfaces, bancs) avec la skill superpowers:writing-plans au moment
d'ouvrir le chantier. Conception : `docs/superpowers/specs/2026-12-13-squelette-depot-design.md`.

Contrainte de l'amont (`AGENTS.md`) : la mémoire des empreintes BLE est un budget fixe ; toute mémoire ajoutée
réduit le nombre d'empreintes. Hors du budget de 1920 Ko par application, sauf table de partitions plus grande.

## A1 : Essai jetable
- [ ] Composant Berry minimal sur esp32s3, mesure de flash, de RAM et de PSRAM, un script qui lit une valeur BLE.
## A2 : Décision
- [ ] Bilan chiffré à l'utilisateur : intégrer, attendre ou abandonner.
