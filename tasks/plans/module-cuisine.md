---
chantier: module-cuisine
titre: Module ESPresense de la cuisine (rdc)
objectif: Le module de la cuisine publie la présence BLE de la pièce sur le broker, réglé et sauvegardé depuis son .cenv
statut: en-pause
cree: 2026-12-13
maj: 2026-12-13
famille: modules
parent: outil-module
liens: socle-depot
spec: 2026-12-13-squelette-depot-design.md
---
# Module ESPresense de la cuisine (rdc)

## Contexte

Canevas : actions à détailler (fichiers, interfaces, bancs) avec la skill superpowers:writing-plans au moment
d'ouvrir le chantier. Conception : `docs/superpowers/specs/2026-12-13-squelette-depot-design.md`.

Carte : ESP32-S3 16 Mo de flash, 8 Mo de PSRAM, COM9 par CH343 (UART), démo d'usine
seulement (effacement complet accordé le 2026-12-13). Env `esp32s3-rdc-cuisine`, dossier `modules/rdc/cuisine/`.

## A1 : Compte MQTT du broker
- [ ] Proposer à l'utilisateur le compte « espresense » (écriture et lecture `espresense/#` et `homeassistant/#`) sur
  le broker du Pi ; le créer seulement après son « oui », selon les règles de serveurs-pi ; secret ajouté à
  `secrets/valeurs.ini`.

## A2 : Fichier du module
- [ ] `modules/rdc/cuisine/esp32s3-rdc-cuisine.cenv` depuis `modules/base/esp32s3-base.cenv` (port COM9, room Cuisine).

## A3 : Premier déploiement
- [ ] `module.py esp32s3-rdc-cuisine flash --premier` : effacement, flash, IP lue et notée.
- [ ] `module.py esp32s3-rdc-cuisine wifi` puis `regle` ; `sauvegarde` manuelle.
- [ ] Vérification : messages reçus sur `espresense/rooms/cuisine` (lecture seule sur le broker).

## A4 : Mise à jour par le réseau
- [ ] `module.py esp32s3-rdc-cuisine flash` (voie URL) : le module redémarre sur le nouveau binaire.
