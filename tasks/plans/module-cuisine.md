---
chantier: module-cuisine
titre: Module ESPresense de la cuisine (rdc)
objectif: Le module de la cuisine publie la présence BLE de la pièce sur le broker, réglé et sauvegardé depuis son .cenv
statut: clos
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
- [x] `module.py esp32s3-rdc-cuisine flash` (voie URL) : le module redémarre sur le nouveau binaire. - preuve : `modules/rdc/cuisine/journal.md` (2026-12-14 20:52 « flash par URL ; module revenu ») ; sauvegarde `sauvegardes/20261214-204947_avant-flash.json` ; règle de pare-feu « ESPresense OTA 8266 » (entrante, TCP, profil privé) créée par l'utilisateur ; binaire servi en entier (`ServeurUnique` ne lève `servi` qu'après l'écriture complète, `outils_espresense/commun/flash.py:71-72`), puis module relu ; clé `update` absente des réglages relus (URL effacée par le firmware). Limite : binaire sans `FW_VERSION`, la version installée n'est pas relisible (même binaire qu'au premier flash)

## Améliorations restantes

- [x] [projet] Défauts mineurs de l'outil de module (relecture finale du 2026-12-14, plan `outil-module`), à corriger
  s'ils gênent au déploiement : exceptions sorties en trace Python au lieu d'un message journalisé (port série absent,
  port 8266 déjà pris, erreurs d'`environnement_idf`, `.cenv` en double clé) ; relance sans fin si le Python d'ESP-IDF
  n'avait pas pyserial ; `ecrire_valeur` ne reconnaît ni `clé: valeur` ni la casse, écriture non atomique ;
  `serial_log.py` sur un tube cp1252 (passer `PYTHONIOENCODING=utf-8`) ; serveur 8266 mono-thread sans délai ;
  `redemarrer` coupé pendant la lecture pris pour un échec ; clés vides de `[reglages]` envoyées ; `purger` plante sur
  un nom manuel, deux sauvegardes dans la même seconde s'écrasent ; `trouver_cenv` accepte un motif glob. - preuve : les
  neuf corrigés par un sous-agent dans un worktree, diff relu ; `python -m unittest discover -s outils_espresense/tests -t .`
  : 70 bancs OK (52 avant), relancés dans le dépôt principal après report du diff, code commité avec la clôture du plan, les 20 bancs nouveaux échouent sur l'ancien code ; écriture de `valeurs.ini` par fichier voisin,
  `fsync` puis `os.replace` (`outils_espresense/commun/secrets.py`)
- [x] [projet] `appliquer_modele` : le firmware redémarre après un POST `/json/template` réel
  (`main/HttpWebServer.cpp:178-180`) ; une coupure de la réponse y sortirait en « injoignable » comme `redemarrer`
  avant correction (risque faible : réponse envoyée avant `delay(100)`). - preuve : `ModuleCoupe`
  (`outils_espresense/commun/module_http.py:16`, levée à `:31` pour une erreur après l'envoi), rendue comme redémarrage
  par `appliquer_modele` (`:78`) ; bancs `test_module_http.py:35` (coupure et connexion muette) et `:52` (module absent
  jamais pris pour un redémarrage), 71 bancs OK ; l'ancien `module_http.py` rend `ModuleInjoignable` dans les deux cas

## Bilan

- Ce qui a marché : l'outil de module a fait tout le premier déploiement sans retouche à la main (flash par câble avec
  effacement, Wi-Fi par Improv, réglages, sauvegarde), puis la mise à jour par le réseau ; le module publie sur
  `espresense/rooms/cuisine`. Les exclusions Defender ont fait passer le build d'environ 13 à 49 étapes par minute.
- Ce qui a raté : le nom d'usine du module (fin de sa MAC) a failli partir dans une preuve ; la carte graphify a été
  reconstruite après une suppression trop tôt de ses fichiers temporaires ; deux preuves d'A3 étaient inexactes ou
  sans trace, relevées par `verificateur-plans` et corrigées (écoute MQTT consignée dans `journal.md`).
- Règles retenues : `tasks/lessons.md`, entrées du 2026-12-14 (nom d'usine, graphify, preuve dans le journal).
- Cases ouvertes : `appliquer_modele` face au redémarrage du firmware, corrigée après la clôture (ci-dessus) ;
  version installée non relisible par la voie URL tant que le binaire du fork n'a pas de `FW_VERSION`, reportée sans
  plan destinataire (à reprendre si une mise à jour doit être prouvée).
