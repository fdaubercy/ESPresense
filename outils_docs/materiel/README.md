# Matériel des modules

Un sous-dossier par type de carte (`esp32s3-n16r8/`, `esp32-devkit/`...) : manuels, brochages, photos, notes de mesure.
Ce qui est propre à un module posé (pièce, essais) va dans `modules/<étage>/<local>/recherches/`.

## Cartes connues

| Carte | Puce | Flash / PSRAM | Liaison série | Module |
|---|---|---|---|---|
| ESP32-S3 (relevé esptool du 2026-12-13) | ESP32-S3 QFN56 rév. 0.2 | 16 Mo / 8 Mo | CH343 (UART), COM9 | cuisine (rdc) |

La table de partitions de l'amont n'utilise que 4 Mo de la flash (`partitions_singleapp.csv`) ; pour en utiliser plus :
`outils_docs/guides_outils/partitions.md`.
