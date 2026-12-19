---
chantier: node-red-presence
titre: Usages de la présence dans Node-RED
objectif: Deux usages reportés de berry-etude : présence par appareil avec seuils dans Node-RED, LED allumée sur une distance par le firmware
statut: clos
cree: 2026-12-19
maj: 2026-12-19
famille: modules
parent: 
liens: berry-etude, module-cuisine
---
# Usages de la présence dans Node-RED

## Contexte

Origine : cases ouvertes de `berry-etude` (Berry abandonné le 2026-12-18), « faisable aussi dans Node-RED ». Choix de
l'utilisateur du 2026-12-19 : ouvrir ce plan.

Ce qui existe déjà :
- Chaque module publie `espresense/devices/<appareil>/<room>` (distance, RSSI) et `espresense/rooms/<room>/…`
  (`outils_docs/connaissances/REPRISES_DEPOTS_VOISINS.md` § 1). Le broker accepte `espresense/#` du compte des modules
  depuis le 2026-12-14 ; les comptes Node-RED lisent tout.
- Le firmware compte déjà les appareils d'une pièce avec un seuil d'entrée et un seuil de sortie (`count_ids`,
  `count_enter`, `count_exit`, `count_ms`, `main/BleFingerprintCollection.cpp:371-374`) et gère les entrées de rôle
  `motion` (`main/Inputs.cpp:55`). Node-RED n'apporte que le reste : des seuils par appareil, le croisement entre
  pièces, l'action sur une autre carte.
- Les flux sont versionnés dans serveurs-pi (`pi-cave/applications/node-red/…/flows_serveur-cave.json`,
  `pi-bureau/applications/node-red/…/flows_SERVEUR-BUREAU.json`). Toute action sur un Pi, lecture comprise, suit les
  règles de serveurs-pi : annonce, « oui » de l'utilisateur, sauvegarde, preuve.

Limite : sans Wi-Fi ou sans broker, rien ne se déclenche. Berry aurait agi sur place jusqu'au redémarrage du module
(environ 40 s sans Wi-Fi).

Dépôt public : ni nom d'appareil qui porte un prénom, ni adresse MAC dans ce plan. Les ids des appareils suivis vont
dans `secrets/`.

## A1 : Choix de l'utilisateur
- [x] Pi qui porte les flux : cave ou bureau - preuve : choix de l'utilisateur du 2026-12-19, « cave »
  (`serveurs-pi/pi-cave/applications/node-red/home/pi/.node-red/flows_serveur-cave.json`)
- [x] Appareils suivis et leur id ESPresense - preuve : choix de l'utilisateur du 2026-12-19 : des iPhone, pas de balise
  pour l'instant ; appairé d'abord en `phone:iphone-1`, puis renommé avec un prénom : l'alias est dans `secrets/valeurs.ini`
  (`count_ids_cuisine`), le `.cenv` y renvoie par `@secret:` (journal de la cuisine, 2026-12-19 10:29)
- [x] Sortie de l'action - preuve : choix de l'utilisateur du 2026-12-19, LED du module de la cuisine (réglage `leds`,
  `main/LEDs.cpp:59-65`)

## A2 : Réception sur le Pi
- [x] Messages de la cuisine reçus sur le broker que lit la cave, débit mesuré - preuve : `modules/rdc/cuisine/journal.md`, 2026-12-19 08:54 : 126 messages en 60 s (2,1/s), 12 appareils
  (écoute depuis le PC avec le compte des modules, accord du 2026-12-19 : le Node-RED de la cave s'abonne avec un compte
  dont le mot de passe est chiffré sur le Pi)
- [x] Un id stable par appareil suivi - preuve : `modules/rdc/cuisine/journal.md`, 2026-12-19 11:33, observation (2) :
  `phone:iphone-1` lié à une IRK par appairage, entre 10:14 et 10:29 (capture de l'utilisateur). Aucun avant : les téléphones changent d'adresse (MAC aléatoire, empreinte
  générique `apple:1005:9-11`). Il faut un émetteur fixe sur chaque téléphone (iBeacon de l'appli Home Assistant, ou
  IRK d'un iPhone dans `known_irks`) et les balises allumées près du module. iPhone : appairage par le bouton Enroll de
  la page Devices du module (`main/Enrollment.cpp:101-121`), qui publie l'alias en retenu sous
  `espresense/settings/irk:<clé>/config` (`main/mqtt.cpp:410-420`)

## A3 : Présence par appareil
Choix de l'utilisateur du 2026-12-19 : un sujet retenu par appareil, `presence/<appareil>/stat` → `{"piece":"cuisine",
"distance":1.3}` ou `{"piece":null}` ; seuils de départ présent sous 3 m, absent au-delà de 5 m ou sans nouvelle
pendant 30 s, dans une table du flux ; couleur de la LED par appareil (iPhone : bleu), celle du plus proche des appareils
présents, renvoyée sur `espresense/rooms/cuisine/led_1/set` (`color` seul) à chaque changement et quand la cuisine
repasse `online` (le firmware ne garde pas la couleur d'une LED en mode count). Déploiement à la façon de serveurs-pi :
essai sur le PC, puis nœuds modifiés par l'API sans redémarrage, copie du flux, relais de la cave relus avant et après.
Les alias qui portent un prénom ne vont pas en clair dans un dépôt.
Script : `serveurs-pi/scripts/nodered/espresense_presence.py` (adresses des Pi : pas dans ce dépôt public), table
`APPAREILS` qui nomme les alias par leur clé de `secrets/valeurs.ini`. Un appareil ajouté là doit aussi entrer dans
`count_ids` du module, sinon la LED ne s'allume pas pour lui. Seuils différents voulus : présence et bleu sous 3 m, LED
allumée sous 2 m et éteinte au-delà de 4 m par le firmware.
- [x] Flux de présence par appareil - preuve : onglet « Présence ESPresense » déployé à la cave le 2026-12-19 à 10:49:49
  (rev 116bb0a3, état start, relais .48 identiques), `serveurs-pi/audits/2026-12-19/espresense-presence/deploie-104956.txt`,
  essai 17/17 sur le PC dans `essai-104945.txt` du même dossier ; présent ou absent par appareil et par pièce,
  seuils et délai par appareil, état retenu sous `presence/<appareil>/stat`
- [x] Essai : entrée et sortie de la cuisine, sans va-et-vient - preuve : `modules/rdc/cuisine/journal.md`, 2026-12-19 11:18 :
  présence retenue `cuisine` à 1,21 m, puis absent à 11:17:12, aucun va-et-vient en 2 min (écoute avec le compte
  `nodered-cave` : le compte des modules ne lit pas `presence/#`)
- [x] Couleur : la LED passe au bleu quand l'iPhone est reconnu, et la reprend après un redémarrage du module - preuve :
  `modules/rdc/cuisine/journal.md`, 2026-12-19 11:15 : LED bleue vue par l'utilisateur après la coupure d'alimentation
  de 11:11

## A4 : LED allumée sur une distance, par le firmware
Choix du 2026-12-19 : pas de flux Node-RED. La LED de la cuisine passe en `"control": "count"` : elle s'allume quand un
appareil des `count_ids` passe sous `count_enter` et s'éteint au-delà de `count_exit`
(`main/BleFingerprint.cpp:616-636`). Ça marche broker et Pi arrêtés. Limite : seuils communs à tous les appareils
suivis de la pièce, et `count_ids` vide ne compte rien (`main/BleFingerprint.cpp:121`).
- [x] LED de la carte : WS2812 (`grb`) sur la GPIO 48 - preuve : `modules/rdc/cuisine/journal.md`, 2026-12-19 06:24
  (réglage) et 11:33, observation (1) : mode status, LED verte vue par l'utilisateur (le défaut du firmware visait la GPIO 2, `main/defaults.h:133-136`)
- [x] `[reglages]` de `modules/rdc/cuisine/esp32s3-rdc-cuisine.cenv` : `leds` (control count), `count_ids` - preuve :
  `modules/rdc/cuisine/journal.md`, 2026-12-19 10:13 (2 réglages) et 10:14 (rien à changer) ; `count_enter` 2 m et
  `count_exit` 4 m laissés aux défauts (`main/defaults.h:71-72`)
- [x] Essai : la LED s'allume à l'approche d'un appareil suivi et s'éteint quand il s'éloigne - preuve :
  `modules/rdc/cuisine/journal.md`, 2026-12-19 11:33, observation (3), avec `phone:iphone-1` (délai non relevé)

## Améliorations restantes
- [ ] [projet] Visiteur détecté, reporté le 2026-12-19 : choisir un capteur de mouvement (entrée `motion` d'un module
  ESPresense ou capteur déjà en place), puis un flux qui publie « visiteur » quand il y a du mouvement sans appareil
  suivi présent, essayé avec puis sans téléphone suivi
- [ ] [projet] Montre Huawei : pas d'appairage possible ; essayer « Find a device » de la page Devices, puis vérifier
  que l'id reste stable (sinon impossible à suivre)
- [ ] [projet] Copie du flux de la cave dans serveurs-pi (`pi-cave/.../flows_serveur-cave.json`) à resynchroniser : elle
  n'a pas l'onglet « Présence ESPresense » (lecture du fichier sur le Pi, avec l'accord de l'utilisateur)

## Bilan

Ce qui a marché : la LED de la cuisine suit l'iPhone sans Node-RED (mode `count` du firmware, aucun code ajouté), et
Node-RED publie la présence par appareil et règle la couleur, vérifiés en vrai (présence retenue, sortie, LED bleue
reprise après un redémarrage). L'appairage (Enroll) donne un id stable à un iPhone ; l'essai du flux sur le PC (17 cas)
a précédé un déploiement sans redémarrage. En route, deux défauts de `module.py regle` (réglage JSON envoyé en chaîne,
`chip` absent quand une broche change) et un du configurateur (clés JSON inconnues) ont été corrigés, avec leurs bancs.

Ce qui a raté : la première écoute de `presence/#` a été faite avec le compte des modules, qui n'a pas le droit de lire
ce sujet : le broker refuse sans rien dire, et l'écoute vide a d'abord fait douter du flux. Le module est aussi resté
hors réseau 30 min, radio muette, jusqu'à une coupure d'alimentation (les resets par l'USB n'y faisaient rien). Le nom du
Wi-Fi est sorti une fois dans la conversation par un masquage raté.

Règle retenue : avant de conclure qu'un flux ne publie rien, vérifier que le compte d'écoute a le droit de lire le sujet
(ACL du broker) ; un module qui ne rejoint plus le Wi-Fi se débranche 10 s avant tout autre diagnostic (dans
`tasks/lessons.md`).

Cases reprises de berry-etude : présence plus fine (A3) et action locale sur une distance (A4) sont faites ici ; le
visiteur détecté reste ouvert.

Cases ouvertes :
- Visiteur détecté : reporté, sans plan destinataire (il faut d'abord un capteur de mouvement).
- Montre Huawei : reportée, sans plan destinataire (essai « Find a device » à faire par l'utilisateur).
- Copie du flux de la cave dans serveurs-pi : reportée, sans plan destinataire (demande une lecture sur le Pi).
