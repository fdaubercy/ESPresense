---
chantier: partitions
titre: Outil de partitions
objectif: Pouvoir composer une table de partitions avec un système de fichiers plus grand le jour où un module en aura besoin
statut: en-pause
cree: 2026-12-13
maj: 2026-12-13
famille: outils
parent: annuaire
liens: berry-etude
spec: 2026-12-13-squelette-depot-design.md
---
# Outil de partitions

## Contexte

Canevas : actions à détailler (fichiers, interfaces, bancs) avec la skill superpowers:writing-plans au moment
d'ouvrir le chantier. Conception : `docs/superpowers/specs/2026-12-13-squelette-depot-design.md`.

Source : outil de partitions du fork Tasmota (`outils_docs/partitions/`, maquettes). Aujourd'hui : 4 Mo,
`app0`/`app1` de 1920 Ko, SPIFFS de 60 Ko (`partitions_singleapp.csv`), même sur une carte de 16 Mo.

## A1 : Import
- [ ] Recopier l'outil, l'adapter à ESP-IDF (`CONFIG_PARTITION_TABLE_CUSTOM_FILENAME`), table par module en `[compilation]`.
