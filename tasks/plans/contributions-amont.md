---
chantier: contributions-amont
titre: Contributions à l'amont ESPresense
objectif: Proposer à ESPresense/ESPresense les améliorations utiles nées du fork, et repérer les dépôts liés à reprendre
statut: clos
cree: 2026-12-13
maj: 2026-12-16
famille: depot
parent: 
liens: syslog, berry-etude
spec: 2026-12-13-squelette-depot-design.md
---
# Contributions à l'amont ESPresense

> Pour l'agent qui exécute : skill superpowers:executing-plans. Rien n'est publié sur GitHub (message, ticket, PR, push)
> sans que l'utilisateur ait lu le texte exact et dit oui ; skill `poste-message-github`.

## Contexte

Choix de l'utilisateur (2026-12-16) : essayer la sauvegarde complète de l'amont sur le module de la cuisine ; étudier
trois reprises de forks (causes de coupure, puissance Wi-Fi, balises Tile) ; proposer à l'amont la puce annoncée par
Improv et un syslog natif.

Règles :
- Produit d'abord (`CONTRIBUTING.md`) : écoute passive, toute émission bornée. Une PR par sujet.
- `master` ne reçoit aucun changement de `main/` par ce plan. Les essais vivent sur des branches locales, jamais
  poussées : `essai-sauvegarde` (A1), `etude-reprises` (A3, A4). Seule `fix/improv-chip` (A5) est poussée sur `origin`.
- Mémoire : toute reprise se paie en empreintes BLE. On mesure avant et après.
- Licence des forks : AGPL-3.0, comme l'amont. Une reprise garde l'auteur (`Co-Authored-By` ou lien vers son commit).
- Le module de la cuisine est le seul module en service : prévenir les autres sessions (`ListAgents`) avant chaque
  flash, et le remettre sur `master` à la fin de A1 et de A4.
- Pas de `g++` sur ce PC : les tests hôte (`./test/run.sh`) tournent dans le conteneur Docker
  `espressif/idf:v5.4.4`, dépôt monté en lecture-écriture, ou à défaut dans la CI de la PR.

### Recensement (2026-12-16)

204 forks comparés à `upstream/main`, toutes branches ; 3 illisibles (`orbisai0security`, `Maxxum69`,
`Deviantjroc710`) et la branche `firmware` de `bigfoot1970` incomparable. Environ 60 dépôts trouvés par la recherche
« espresense ». Contenu contrôlé dans `main/`, car l'amont fusionne en squash.

| Source | Apport | Décision |
|---|---|---|
| bigfoot1970 `131c11b4`, `36d72c6d` (`main/LinkStats.*`) | causes des coupures Wi-Fi et MQTT, gardées après un redémarrage logiciel | étudier, A3 |
| bigfoot1970 `c8e12e0e` (`main/main.cpp`) | réglage `wifi_tx_power` | étudier, A3 |
| bigfoot1970 `0058c390`, `410cbfa8` (`components/tile`) | Tile à adresse changeante, `known_tile_seeds` | étudier, A4 |
| 50watt `feature/qmp6988-env-iii` | capteur M5Stack ENV III | non retenu : pas de besoin exprimé |
| bigfoot1970 `tile-resolver-tx-pf2-csi` | mouvement par CSI Wi-Fi (ESPectre, GPL-3.0) | écarté : jusqu'à 100 pings/s ; l'amont a sa voie passive (#2600) |
| Emkraan `net_lost_reboot` | redémarrage après perte du réseau | écarté : `main/main.cpp:443` redémarre déjà après 50 essais |
| niklasarnitz, thekondor, gregschroeder, knap1930, jsnyder | SCD30, mot de passe AP, `rssi_window_ms`, etc. | déjà fusionnés (#2691, #2519, #2520, #2382, #2366, #2315, #2314) |
| atlan, grssll, PPP01, cdheiser et autres | journal UDP, buzzer, NFC | écartés : code d'avant ESP-IDF pur (#2497, 2026-09-14) |

Outils à utiliser sans reprise de code : `surdy/hazri` (MIT, placement des modules au téléphone, pas encore essayé sur
du matériel par son auteur), `hdurdle/espc3d` (MIT, vue 3D, demande ESPresense-companion).

### À surveiller

- `d0c8df66` de bigfoot1970 fixe le pays Wi-Fi à `US` : ne jamais le reprendre (canaux et puissance d'un autre pays).
- `LinkStats` et `Logger::enableTcp` (`main/Logger.cpp:114`) posent chacun un crochet `esp_log_set_vprintf` : le
  journal TCP 6053 doit continuer à recevoir les lignes.
- L'export de #2590 contient `mqtt_host` et peut contenir `known_macs` : le fichier reste dans le scratchpad, on ne
  cite que des noms de clés.
- Les graines de Tile permettent de suivre la balise : ce sont des secrets.
- La télémétrie passe de 768 à 1024 octets : vérifier qu'elle n'est pas tronquée.

## A1 : Essai de la sauvegarde complète (PR #2590) sur la cuisine

Le cas testé est le vrai : module effacé, puis restauré depuis le fichier. Il faut la carte branchée en USB (COM9).
La PR #2666, empilée sur #2590, n'est pas testée.

- [x] État de départ : `python outils_espresense/module.py esp32s3-rdc-cuisine sauvegarde`. - preuve : modules/rdc/cuisine/sauvegardes/20261216-064100_manuelle.json
- [x] Branche `essai-sauvegarde` depuis `master`, fusion de `upstream/feat/settings-backup` (`05902d81`, sans conflit
  d'après `git merge-tree`), puis `module.py esp32s3-rdc-cuisine flash` : la version relue est celle de la branche. - preuve : fusion 1077549 sans conflit, interface régénérée 4935f85 ; modules/rdc/cuisine/journal.md, 2026-12-16 06:52, version v5.0.1-49-g4935f85
- [x] Réglage témoin : `POST /json/template` avec `{"settings":{"max_dist":12}}`, pour que l'export porte autre
  chose que `room`, `auto_update` et `mqtt_host`. - preuve : HTTP 200, `max_dist` présent dans l'export suivant (modules/rdc/cuisine/journal.md, 06:56)
- [x] Export : `GET /json/template?all` enregistré dans le scratchpad. Attendu : `room`, `auto_update`, `mqtt_host`,
  `max_dist` présents ; `wifi-ssid`, `wifi-password`, `mqtt_user`, `mqtt_pass` absents. `GET /json/template` sans
  `?all` ne rend que les réglages matériels. - preuve : modules/rdc/cuisine/journal.md, 06:56 ; `auto_update` absent car `false` est sa valeur par défaut (`main/defaults.h:130`), export matériel vide
- [x] Même export par le bouton « Export backup » de la page Templates (à vous) : mêmes clés. - preuve : `espresense-backup.json` téléchargé par l'utilisateur à 07:24, identique à l'export du script (3 clés sur 3)
- [x] Effacement (à vous : carte en USB) : `module.py esp32s3-rdc-cuisine flash --premier`, puis `wifi`. - preuve : carte reconnue par sa MAC avant l'effacement ; modules/rdc/cuisine/journal.md, 06:54 et 06:55 ; export vierge : `room` seul
- [x] Restauration : `POST /json/template?dry` avec le fichier, puis sans `?dry`. Après redémarrage, un nouvel export
  est identique au premier (comparaison en Python, n'afficher que les clés qui diffèrent). - preuve : essai à blanc : 3 changements ; après redémarrage, export identique, 3 clés sur 3 (modules/rdc/cuisine/journal.md, 06:56)
- [x] `module.py esp32s3-rdc-cuisine regle --mdp` : aucun réglage changé, mots de passe envoyés ; le module republie
  sur MQTT (topic de la cuisine, écoute seule). - preuve : modules/rdc/cuisine/journal.md, « 0 reglage(s) change(s), mots de passe envoyes » et écoute MQTT de 06:58
- [x] Retour : `git switch master`, `flash`, `max_dist` remis à sa valeur de départ, `sauvegarde` égale à celle du
  début. Résultat dans `modules/rdc/cuisine/journal.md`. - preuve : modules/rdc/cuisine/journal.md, 07:31, version v5.0.1-44-g8b44726 ; sauvegardes 20261216-064100 et 20261216-073128 : seuls écarts, la version (`master` a avancé) et `max_dist`, écrit à 16, sa valeur par défaut
- [x] Message pour la PR #2590 en anglais, avec traduction : carte, version, étapes, ce qui n'est pas revenu, réponse
  aux trois questions du mainteneur. Publié seulement après votre oui. - preuve : texte et traduction validés par l'utilisateur ; https://github.com/ESPresense/ESPresense/pull/2590#issuecomment-7761542938 (2026-12-16)

## A2 : Recensement des forks et dépôts liés

- [x] Comparer les forks et dépôts liés, avec licence et état. - preuve : tableau « Recensement » ci-dessus ; `gh api .../compare` sur 204 forks, `gh pr list --author` et `git grep upstream/main` pour les candidats (2026-12-16)
- [x] Proposer à l'utilisateur ceux à reprendre. - preuve : réponse du 2026-12-16 (causes de coupure, puissance Wi-Fi, balises Tile)

## A3 : Étude des causes de coupure et de la puissance Wi-Fi

Livrable : un tableau de mesures et une décision par sujet (proposer à l'amont, garder dans le fork, abandonner).

- [x] Référence sur `master` : taille de `espresense.bin`, RAM statique (`idf.py size`), puis `freeHeap`, `maxHeap` et
  `fingerprints` de `GET /json/tele`, un relevé par minute pendant 30 min. - preuve : tableau « Mesures d'A3 » (30 relevés, 2026-12-16)
- [x] Branche `etude-reprises` depuis `master`. Porter `LinkStats.{h,cpp}` dans leur état de `36d72c6d`, avec les appels
  de `Network.cpp`, `mqtt.cpp`, `main.cpp` et `doc` à 1024 octets. Ne pas porter `ChipInfo` ni les redémarrages
  `wd-tele` et `wd-flap`, qui viennent d'autres commits. Build vert, binaire sous `0x1E0000`. - preuve : commit `26de2e1`, build de 07:39 (`modules/rdc/cuisine/journal.md`, les deux commits ensemble) : 1 555 088 octets pour une limite de 1 966 080
- [x] Porter `wifi_tx_power` de `c8e12e0e` seul (entier de 0 à 20 dBm, 0 = valeur du pilote). Commit séparé. - preuve : commit `a50325a`
- [x] Flash de la cuisine, mêmes relevés pendant 30 min. Écart de `freeHeap` noté en octets et en empreintes. - preuve : tableau « Mesures d'A3 » (30 relevés, 2026-12-16)
- [x] Le journal TCP arrive toujours : relais syslog lancé, lignes de la cuisine comptées sur la page 8640. - preuve : 588 puis 595 lignes après le flash du matin, 2 232 le soir (page 8640, 2026-12-16)
- [x] Coupure Wi-Fi provoquée (à vous : couper puis rétablir le point d'accès) : `wDisc`, `wLast` et `wHist` apparaissent
  dans la télémétrie. Redémarrage par la page web : `prev` est rempli. - preuve : `modules/rdc/cuisine/journal.md`, lignes du 2026-12-16 à 19:41 (redémarrage par `/restart`), 22:32 et 22:34
- [x] Puissance : `wifi_tx_power = 8`, la télémétrie donne `txPwr` proche de 8, encore vrai après une reconnexion et
  après un redémarrage. Retour à 0 : `txPwr` de départ. - preuve : `modules/rdc/cuisine/journal.md`, lignes du 2026-12-16 à 19:27 (après redémarrage), 22:32 (après reconnexion) et 22:34 (retour à 20)
- [x] Tableau de mesures dans ce plan, recommandation, puis décision de l'utilisateur. Si c'est « proposer à l'amont » :
  ticket d'abord, qui cite bigfoot1970 ; la PR fera l'objet d'un plan `firmware`. - preuve : tableau et recommandation ci-dessous ; réponse du 2026-12-16 : causes de coupure à proposer à l'amont, `wifi_tx_power` abandonné
- [x] Ticket « causes de coupure » chez l'amont, qui cite bigfoot1970 et le défaut corrigé par `9d82570`. Texte et
  traduction montrés, publié seulement après votre oui. - preuve : https://github.com/ESPresense/ESPresense/issues/2720 (2026-12-16)

### Mesures d'A3 (cuisine, 2026-12-16)

| | `master` (v5.0.1-44) | étude (`a50325a`) |
|---|---|---|
| Binaire | 1 551 440 octets | 1 555 088 octets |
| RAM statique | 87 419 octets | 87 747 octets (+328) |
| `freeHeap` min / médiane / max | 174 888 / 199 078 / 202 372 | 200 464 / 201 468 / 203 356 |
| `maxHeap` min / médiane | 110 592 / 131 072 | 135 168 / 135 168 |
| Empreintes min / médiane / max | 9 / 14 / 74 | 4 / 9 / 11 |

Relevés bruts non gardés dans le dépôt. Moins d'appareils étaient présents pendant l'étude : les `freeHeap` ne se comparent pas directement. Coût calculé :
328 octets de RAM statique et 256 octets de `doc`, soit 1 à 2 empreintes (environ 400 octets chacune).

Constats :
- Le firmware attend le Wi-Fi 40 s (`reconnect()`, `main/main.cpp`), puis redémarre. Une coupure plus longue ne se lit
  que dans `prev`, qui garde le nombre de coupures et la dernière raison, sans l'histogramme.
- Défaut du code d'origine : l'arrêt du Wi-Fi par `esp_restart()` émet une déconnexion (raison 8) qui écrasait la vraie
  cause. Corrigé par `9d82570`, vérifié par un redémarrage sans coupure (raison 8 x1 avant, 0 x0 après).

- `wLast` donne la dernière raison, souvent celle d'un nouvel essai raté (201) : la cause première se lit dans `wHist`
  (200, balises du point d'accès perdues).
- Non vérifié : tests hôte de l'amont (pas de `g++` sur ce PC) ; effet de la puissance sur la réception BLE ou sur la
  stabilité du Wi-Fi.

Recommandation : proposer les causes de coupure à l'amont (utiles, 1 à 2 empreintes) ; abandonner `wifi_tx_power`, qui
fonctionne mais ne répond à aucun besoin constaté ici.

## A4 : Étude des balises Tile (abandonnée le 2026-12-16 : pas de Tile dans la maison)

- [x] Question à l'utilisateur : modèle des Tile, et accord pour lire leurs graines avec son compte Tile (méthode de
  `jose1711/tile-ble-ha`, dont la licence est à vérifier). Sans Tile ou sans accord : action abandonnée ici. - preuve : réponse du 2026-12-16 : pas de Tile, action abandonnée
- [ ] Sans rien changer au firmware : relever pendant 24 h, sur la cuisine, si la balise garde un identifiant stable. Si
  oui, `known_tile_seeds` n'apporte rien : action abandonnée, avec ce relevé pour preuve.
- [ ] Graine dans `secrets/valeurs.ini`, `known_tile_seeds` ajouté à `CLES_SENSIBLES`
  (`outils_espresense/commun/secrets.py:14`) avec son banc : une sauvegarde qui porte la clé rend `@secret:`. Rouge,
  code, vert. Sur `master`.
- [ ] Porter `components/tile` et ses appels (`0058c390`) sur `etude-reprises`, et `410cbfa8` comme test hôte. Test vert.
- [ ] Essai sur la cuisine : la balise sort en `tile:<nom>` et garde ce nom pendant au moins 30 min, soit deux
  changements de compteur. Coût en mémoire mesuré comme en A3.
- [ ] Décision de l'utilisateur, consignée ici. Cuisine remise sur `master`, `sauvegarde` égale à celle du début.

## A5 : PR « puce annoncée par Improv »

`main/SerialImprov.cpp:248` envoie `"esp32"` sur toutes les puces. La norme demande « hardware chip/variant »
(improv-wifi.com/serial, exemples `denky_d4/esp32` et `esp32-s3-devkitc-1/esp32-s3`).

- [x] Lire dans `esphome/esp-web-tools` ce que l'installateur fait de ce champ : simple affichage, ou comparaison avec
  une liste. Chercher un ticket ou une PR en double. - preuve : `src/install-dialog.ts:228` affiche `chipFamily`, le 3e champ de la réponse Improv (`src/serial.ts:295` de `improv-wifi/sdk-serial-js`), sans le comparer ; aucune PR ni ticket trouvé (2026-12-16)
- [x] Branche `fix/improv-chip` depuis `upstream/main`, une ligne : `"esp32"` devient `CONFIG_IDF_TARGET` (`esp32s3`,
  même nom que le champ `chip` des modèles). Si l'installateur attend une autre forme, c'est elle qui est envoyée. - preuve : commit local `7c5b9a6`
- [x] Build `esp32s3`, puis lecture de la réponse Improv par le port série pendant que la carte est branchée (avec
  l'effacement de A1 si possible) : le troisième champ vaut `esp32s3`. - preuve : `modules/rdc/cuisine/journal.md`, 2026-12-16 22:46 (esp32s3 avec la correction, esp32 sans)
- [x] Titre et texte de la PR en anglais avec traduction ; agent `controleur-secrets`, puis `preparateur-push`. Push sur
  `origin` et ouverture de la PR après votre oui. - preuve : https://github.com/ESPresense/ESPresense/pull/2722, commit `7c5b9a6` (2026-12-16)

## A6 : Ticket « syslog natif »

- [x] Vérifier qu'aucun ticket ni aucune discussion n'existe (recherches « syslog », « remote log », « udp log »). - preuve : recherches du 2026-12-16 : aucun ticket ni discussion sur syslog ; seule la PR amont 1855, fusionnée, parle du journal TCP
- [x] Ticket en anglais avec traduction : besoin (lire les journaux de plusieurs modules sans câble), ce qui existe (le
  miroir TCP 6053, un seul client, rien n'est gardé), proposition (réglage `syslog_host`, vide par défaut, envoi UDP
  RFC 5424), coût en mémoire à mesurer, risque (les identifiants BLE sortent en clair sur le réseau local). La question
  posée : en voulez-vous ? Publié seulement après votre oui. - preuve : https://github.com/ESPresense/ESPresense/issues/2721 (2026-12-16)
- [ ] Réponse du mainteneur notée ici. Favorable : nouveau plan de la famille `firmware`. Sans réponse au bout de 30
  jours : le relais du plan `syslog` reste la solution.

## A7 : Clôture

- [x] Agent `verificateur-plans` sur ce plan, leçons dans `tasks/lessons.md`. - preuve : rapport du 2026-12-16, corrections fondées reportées ici ; deux leçons du 2026-12-16 (version identique, coupure trop longue)
- [x] `/graphify --update`, bilan, `statut: clos`, agent `controleur-secrets`, commit de clôture. Les suites en attente
  d'une réponse de l'amont sont reportées, avec le numéro du ticket ou de la PR. - preuve : carte du 2026-12-16 (4 105 nœuds), bilan ci-dessous, commit « docs: cloture du plan contributions-amont »

## Bilan

- **Ce qui a marché** : essayer sur la vraie carte avant d'écrire à l'amont. La coupure réelle a montré un défaut du code
  repris (`prev` écrasé par le redémarrage) que la lecture n'avait pas donné.
- **Ce qui a raté** : la première coupure Wi-Fi a duré plus de 40 s et le module a redémarré, il a fallu la refaire. Deux
  firmwares au même numéro de version ont trompé `module.py flash`, qui a conclu avant la fin. Les tests hôte n'ont pas
  tourné (pas de `g++` sur ce PC).
- **Règle retenue** (`tasks/lessons.md`) : commiter un essai avant de le flasher, pour que sa version change ; pour tester
  une reconnexion, bloquer le module 10 à 15 s depuis la box.
- **Cases ouvertes** :
  - A4, cinq cases : **abandonnées**, pas de Tile dans la maison.
  - A6, réponse du mainteneur : **reportée**, sans plan destinataire ; ticket amont 2721, à relire le 2027-01-15.
- **Suites en attente de l'amont** : PR amont 2722 (puce Improv), ticket amont 2720 (causes de coupure, code sur la branche
  locale `etude-reprises`), PR amont 2590 (sauvegarde complète).
