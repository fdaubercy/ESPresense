---
chantier: module-cuisine
titre: Module ESPresense de la cuisine (rdc)
objectif: Le module de la cuisine publie la présence BLE de la pièce sur le broker, réglé et sauvegardé depuis son .cenv
statut: en-pause
cree: 2026-12-13
maj: 2026-12-14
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
- [x] Compte choisi par l'utilisateur (2026-12-14) : son compte MQTT existant, celui des cartes, au lieu d'un compte
  « espresense » dédié. - preuve : `mqtt_user` des trois `modules/base/*.cenv` ; mot de passe recopié de
  `serveurs-pi/secrets/mqtt-comptes.txt` dans `secrets/valeurs.ini` (`mqtt_pass`, 24 caractères, comparé à la source)
- [x] Ajouter `topic readwrite espresense/#` aux droits de ce compte dans l'ACL du broker du Pi bureau
  (`serveurs-pi/pi-bureau/applications/mosquitto/etc/mosquitto/acl` : il a `homeassistant/#`, pas `espresense/#`) ;
  seulement après le « oui » de l'utilisateur, selon les règles de serveurs-pi (action sur un Pi, rechargement de
  Mosquitto, sessions parallèles prévenues). - preuve : « oui » du 2026-12-14 ; sauvegarde `/var/backups/mosquitto-acl-avant-espresense-20261214T081629`, 1 ligne ajoutée, SIGHUP à 08:16:30 (PID inchangé) ; depuis le PC, publication puis réception sur `espresense/essai` avec ce compte, 0 refus au journal ; copie de serveurs-pi resynchronisée (empreintes égales), journal du plan unique complété ; aucune autre session listée à prévenir

## A2 : Fichier du module
- [ ] `modules/rdc/cuisine/esp32s3-rdc-cuisine.cenv` depuis `modules/base/esp32s3-base.cenv` (port COM9, room Cuisine).

## A3 : Premier déploiement
- [ ] `module.py esp32s3-rdc-cuisine flash --premier` : effacement, flash, IP lue et notée.
- [ ] `module.py esp32s3-rdc-cuisine wifi` puis `regle` ; `sauvegarde` manuelle.
- [ ] Vérification : messages reçus sur `espresense/rooms/cuisine` (lecture seule sur le broker).

## A4 : Mise à jour par le réseau
- [ ] `module.py esp32s3-rdc-cuisine flash` (voie URL) : le module redémarre sur le nouveau binaire.

## Améliorations restantes

- [ ] [projet] Défauts mineurs de l'outil de module (relecture finale du 2026-12-14, plan `outil-module`), à corriger
  s'ils gênent au déploiement : exceptions sorties en trace Python au lieu d'un message journalisé (port série absent,
  port 8266 déjà pris, erreurs d'`environnement_idf`, `.cenv` en double clé) ; relance sans fin si le Python d'ESP-IDF
  n'avait pas pyserial ; `ecrire_valeur` ne reconnaît ni `clé: valeur` ni la casse, écriture non atomique ;
  `serial_log.py` sur un tube cp1252 (passer `PYTHONIOENCODING=utf-8`) ; serveur 8266 mono-thread sans délai ;
  `redemarrer` coupé pendant la lecture pris pour un échec ; clés vides de `[reglages]` envoyées ; `purger` plante sur
  un nom manuel, deux sauvegardes dans la même seconde s'écrasent ; `trouver_cenv` accepte un motif glob.
