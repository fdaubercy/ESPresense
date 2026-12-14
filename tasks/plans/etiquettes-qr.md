---
chantier: etiquettes-qr
titre: Étiquettes QR des modules
objectif: Chaque module affiche et porte sur une étiquette un QR code de ses informations principales
statut: en-pause
cree: 2026-12-13
maj: 2026-12-13
famille: outils
parent: annuaire
liens: configurateur-env
spec: 2026-12-13-squelette-depot-design.md
---
# Étiquettes QR des modules

## Contexte

Canevas : actions à détailler (fichiers, interfaces, bancs) avec la skill superpowers:writing-plans au moment
d'ouvrir le chantier. Conception : `docs/superpowers/specs/2026-12-13-squelette-depot-design.md`.

Choix de l'utilisateur : texte du QR compilé dans le firmware (define de `[compilation]`), affiché par une page de
l'UI. Seuils de lisibilité de Tasmota : carré élémentaire de 0,45 mm au moins, texte court à 15 mm, long à 20 mm.

## A1 : Firmware
- [ ] Define `QR_TEXTE` et page ou carte de l'UI qui le dessine (UI Svelte, `npm run build`, en-têtes `main/ui_*.h`).
## A2 : Outil d'impression
- [ ] Page de l'annuaire : contenu (env, pièce, IP, MAC, version), verdict de lisibilité, impression à 100 %.
