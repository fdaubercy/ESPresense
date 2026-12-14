---
chantier: module-cuisine
titre: Module ESPresense de la cuisine (rdc)
objectif: Le module de la cuisine publie la présence BLE de la pièce sur le broker, réglé et sauvegardé depuis son .cenv
statut: actif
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
- [x] `modules/rdc/cuisine/esp32s3-rdc-cuisine.cenv` depuis `modules/base/esp32s3-base.cenv` (port COM9, room Cuisine). - preuve : `modules/rdc/cuisine/esp32s3-rdc-cuisine.cenv:7-9,18` ; relu par `lire_cenv` (env esp32s3-rdc-cuisine, base esp32s3, COM9, rdc/cuisine, room Cuisine, topic `rooms/cuisine` par `slugify`, `main/main.cpp:334`)

## A3 : Premier déploiement
- [x] `module.py esp32s3-rdc-cuisine flash --premier` : effacement, flash, IP lue et notée (une carte effacée n'a pas de Wi-Fi : IP notée à l'étape suivante). - preuve : `modules/rdc/cuisine/journal.md` (2026-12-14 20:22) ; `build/esp32s3-rdc-cuisine/flash_outil.log` (`:81` erase_flash, `:95` « Chip erase completed », `:1987` « Hash of data verified »), binaire 1 551 312 octets ; `serie_outil.log` : seule l'adresse du point d'accès de configuration au démarrage
- [x] `module.py esp32s3-rdc-cuisine wifi` puis `regle` ; `sauvegarde` manuelle. - preuve : `journal.md` (20:23 wifi, adresse dans `secrets/valeurs.ini`, `.cenv:10` en `@secret:`) ; `regle --mdp` : room (nom d'usine) -> Cuisine, mqtt_host, compte MQTT envoyé ; relance à blanc « rien a changer » ; `sauvegardes/20261214-202401_manuelle.json` (0 IP, 0 MAC en clair)
- [x] Vérification : messages reçus sur `espresense/rooms/cuisine` (lecture seule sur le broker). - preuve : `modules/rdc/cuisine/journal.md` (20:27 écoute MQTT) ; « oui » du 2026-12-14 ; abonnement 60 s depuis le PC avec le compte des modules, connexion acceptée : 14 messages sur 11 topics de `espresense/rooms/cuisine/` (`status`, `name`, 4 `telemetry`, `auto_update`, `max_distance`...), rien publié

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
