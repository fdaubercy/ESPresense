# Reprises des dépôts voisins (Tasmota, WLED, serveurs-pi)

Relevé du 2026-12-13, en lecture seule, pour outiller ce fork ESPresense, passé en ESP-IDF 5.4 pur (`build.sh`,
`envs.cmake`, `tools/flash.sh`, réglages en SPIFFS). Chaque point cite sa source `dépôt/chemin:ligne`. Les dépôts voisins
sont rangés à côté de celui-ci, dans `Documents/Github/` : `Tasmota/`, `WLED/` (et son arbre de travail `WLED-profils/`),
`serveurs-pi/`. Ce fichier est public : aucune adresse, aucun nom d'hôte, aucun compte, aucun secret. Les adresses vont
dans `secrets/reseau-notes.md`, à chiffrer avant tout `git add` (voir § 9).

## 1. Organisation de la maison

Codes de lieu, liste fermée, utilisés dans les noms d'env Tasmota et WLED (`Tasmota/outils_docs/scripts_python/outils_pc/lieux.py:5-6`) :

| Code | Libellé | Remarque |
|---|---|---|
| `etage2` | 2e étage | grenier du 2e et deux chambres |
| `rdc` | Rez-de-chaussée | aussi le grenier au-dessus de la cuisine |
| `cave` | Cave | |
| `garage` | Garage | |
| `bureau` | Bureau | c'est le 1er étage (`Tasmota/platformio_tasmota_cenv.ini:1019`, « BUREAU 1er ETAGE ») |
| `jardin` | Jardin | |

Les codes mélangent étages et lieux : il n'existe pas de code `etage1`, on écrit `bureau`.

Pièces connues, par niveau (ids de `Tasmota/outils_docs/plan_maison/placement.json`, clé `niveaux`) :
- Grenier du 2e : `grenier2`.
- 2e étage : deux chambres. Leurs ids portent des prénoms : ne pas les reprendre comme noms de room dans ce fork public.
- 1er étage : `parentale`, `sdb`, `bureau`.
- Combles du RDC : `grenier_rdc` (au-dessus de la cuisine).
- RDC : `salon`, `sam` (salle à manger), `cuisine`, `wc`.
- Cave : `cave`. Garage : `garage`. Jardin : `jardin`.

Dans ESPresense, le réglage `room` donne l'id du module par `slugify(room)`, puis le topic `espresense/rooms/<id>`
(`main/main.cpp:334-335`) et le nom d'hôte `espresense-<room>` (`main/main.cpp:275`). Reprendre ces ids de pièce tels quels
(minuscules, sans espace) garde un seul vocabulaire avec le plan de la maison.

Nommage Tasmota :
- Env : `<puce>-<lieu>-<rôle>`, par exemple `tasmota32s3-rdc-grenier` (`Tasmota/platformio_tasmota_cenv.ini:955`). Les
  cartes génériques sont en `<puce>-base-<variante>` (`:219`, `:259`).
- Dossier de la carte : `data/<lieu>/<puce>-<rôle>/`, calculé par `transform_name()`
  (`Tasmota/outils_docs/scripts_python/build/pre_utilitaires_platformio.py:256-269`). Ce dossier est le FS flashé.
- Topic MQTT des cartes : `<lieu>/<objet>` (champ `serveur.mqtt.topic` des `_persist.json`).
- Lieu tiré du nom d'env : 2e segment, sauf exception (`lieux.py:12-16`). La table `EXCEPTIONS` est prévue et vide (`lieux.py:7`).

Nommage WLED, plus récent et plus strict : `wled-<puce>-<zone>-<piece>-<fonction>`, zones = codes ci-dessus, cartes
génériques en `wled-<puce>-base-<variante>` (`WLED-profils/docs/superpowers/specs/2026-12-12-profils-par-env-wled-design.md:100-102`, `:120-127`).

Dans ESPresense, l'« env » est une variante de firmware, pas un module : `esp32`, `esp32c3`, `esp32c3-cdc`,
`esp32s3-verbose`… (`build.sh:8-16`, `envs.cmake`). Il faut donc un nom de module distinct, qui porte la variante :
`<variante>-<lieu>-<piece>`, par exemple `esp32c3-cdc` + `rdc` + `salon`. Un module n'est pas un env de build (§ 4).

## 2. Windows, ports COM, esptool, USB : pièges et règles

1. Sortie redirigée d'un outil Python (esptool, `idf.py`) : poser `PYTHONIOENCODING=utf-8`, sinon Python passe en
   cp1252 et un caractère Unicode tue la sortie (`Tasmota/outils_docs/environnement/VIGILANCES_BUILD.md:39-41`). Même
   cause pour esptool : faux « Serial data stream stopped: Possible serial noise » à toutes les vitesses
   (`Tasmota/tasks/lessons.md:293`).
2. Identifier une carte sans la redémarrer (écoute passive, DTR/RTS bas), jamais d'après l'apparition d'un port
   (`Tasmota/tasks/lessons.md:273`) ; comparer l'adresse MAC, pas un nom de journal (`:126`). `tools/serial_log.py` met
   déjà DTR et RTS à bas avant d'ouvrir (`tools/serial_log.py:7-14`).
3. ESP32-S3, C3 et C6 en USB natif (variantes `-cdc`, console sur l'USB Serial/JTAG, `sdkconfig.cdc:1-2`) : ouvrir le
   port redémarre la carte. Ne jamais ouvrir un port « pour voir s'il est libre » : lister les ports et chercher le
   processus qui le tient (`Tasmota/tasks/lessons.md:330`). Le port disparaît un instant au reset : `serial_log.py` le
   rouvre seulement quand il a disparu (`tools/serial_log.py:16-34`).
4. Port COM par module : Tasmota le fixe par env (`Tasmota/platformio_tasmota_cenv.ini:265-266`) ; WLED le laisse
   détecter tant que la carte n'est pas branchée (`WLED/platformio_wled_cenv.ini:24-25`, `:37`). Pour ESPresense, le port
   va dans le fichier des modules (§ 4), et l'outil le passe au flash.
5. Flash par câble : WLED a perdu les réglages d'un module parce que l'effacement de la flash précédait un envoi qui
   échouait (`WLED/tasks/plans/annuaire-wled-lot2.md:102`). Sauvegarder les réglages AVANT, et ne valider une fonction
   qui écrit sur un module qu'après un essai sur une vraie carte (`WLED/tasks/lessons.md:12`).
6. Vitesse d'écriture : 115200 bauds coûtaient 90 s par câble, 460800 retenus après mesure (`WLED/platformio_wled_cenv.ini:41`).
7. Un seul build à la fois par dossier de build. Tasmota l'a payé plusieurs fois (`Tasmota/outils_docs/environnement/VIGILANCES_BUILD.md:28-29`) ;
   ici chaque variante a son dossier `build/<env>` (`build.sh:20`), mais deux modules de même variante partagent ce
   dossier. Détecter un build en cours par nom d'exécutable, dans la même commande que l'action qui suit
   (`Tasmota/tasks/lessons.md:175`, `:227`).
8. Tâche VS Code : chemin d'exécutable en `${env:USERPROFILE}\…`, jamais `${userHome}` (devient `/c:/…`) ; lancer la
   tâche une fois avant de l'annoncer (`Tasmota/tasks/lessons.md:124`).
9. Git Bash convertit un argument qui commence par `/` en chemin Windows : `MSYS_NO_PATHCONV=1` avant toute commande sur
   `/room`, `/wifi-ssid` ou une route `/json/...` (`serveurs-pi/tasks/lessons.md:30`).
10. Windows Defender : l'exclusion des dossiers de build a été essayée côté Tasmota, gain non démontré, la mémoire libre
    pesait plus (`Tasmota/outils_docs/environnement/VIGILANCES_BUILD.md:108-109`).

## 3. Pièges ESP-IDF sous Windows

Seule leçon ESP-IDF trouvée dans les trois dépôts (grep `idf`, `ESP-IDF`, `export.ps1`, `espidf`, `sdkconfig`) :
- `idf_tools.py` refuse MSYS/MinGW. Lancé depuis Git Bash, il échoue avec une seule ligne « installation failed », et le
  toolchain reste une coquille sans `bin/` (`WLED/outils_docs/environnement/VIGILANCES_BUILD.md:6-20`, `WLED/tasks/lessons.md:6`).
  Relancer `idf_tools.py` à la main pour lire l'erreur réelle.

Conséquences déduites pour ce dépôt (non essayées) :
- `build.sh` et `tools/flash.sh` sont des scripts bash ; `flash.sh` source `~/esp/esp-idf/export.sh` et teste le port
  par `lsof` (`tools/flash.sh:8-9`). Ni l'un ni l'autre ne marche sous PowerShell. Sous Windows, l'outil doit refaire
  la logique de `build.sh` (cible tirée du préfixe, `SDKCONFIG_DEFAULTS` composé, `-B build/<env>`, `build.sh:8-23`)
  dans l'environnement d'`export.ps1`, ou passer par WSL. Ne pas modifier `build.sh` amont.
- Le test « port occupé » de `flash.sh` ne doit pas devenir une ouverture du port (point 3 du § 2).
- Toolchains : WLED et Tasmota se sont gênés en partageant le dossier d'outils de PlatformIO
  (`WLED/outils_docs/environnement/VIGILANCES_BUILD.md:21-50`). ESP-IDF installe les siens dans son propre dossier
  d'outils : vérifier au premier build qu'il ne pointe pas vers celui d'un autre projet.

## 4. Outil Python de build et de flash (ce qui se transpose)

Idées de Tasmota et WLED, débarrassées de PlatformIO :
- Un fichier de modules suivi par git, un module par entrée. Modèle : `WLED/outils_wled/modules.json`, champs fermés
  `nom`, `env`, `mdns`, `ip`, `mac`, `projet` (`WLED/outils_wled/commun/modules.py:15`). Pour ESPresense : `nom`,
  `variante` (env de `build.sh`), `lieu`, `piece` (donnent `room`), `port` COM éventuel, `mdns`. Garder `ip` et `mac` hors
  du fichier suivi (fork public), par exemple dans un fichier local ignoré ou dans `secrets/`.
- Toute écriture du fichier de modules passe par un diff montré et l'empreinte du fichier, refus s'il a changé entre-temps
  (`WLED/outils_wled/commun/modules.py:1-6`).
- Un dossier par module, nommé sans la puce pour survivre à un changement de carte : `modules/<lieu>/<piece>/` (modèle
  `outils_wled/profils/<zone>/<piece>/<fonction>/`,
  `WLED-profils/docs/superpowers/specs/2026-12-12-profils-par-env-wled-design.md:103-104`). Il contient :
  - `template.json` au format de `/json/template` : `{"name", "chip", "settings"}` (`main/SettingsTemplate.h:2-18`) ;
  - rien de secret : le modèle exclut déjà les réglages de type mot de passe (`main/Settings.cpp:207-208`), dont
    `wifi-password`, `mqtt_user` et `mqtt_pass` (`main/main.cpp:186`, `:201-202`).
- Application d'un modèle : `POST /json/template?dry` rend la liste `{key, from, to}` sans rien écrire, puis le même POST
  sans `dry` écrit et redémarre le module si quelque chose a changé ; corps limité à 6144 octets
  (`main/HttpWebServer.cpp:529-533`). C'est le « diff puis envoi » de WLED, fourni par le firmware.
- Sauvegarde d'un module : `GET /json/template` (`main/HttpWebServer.cpp:519-522`), même forme qu'une sauvegarde
  complète (`main/SettingsTemplate.h:7-8`). Ranger comme WLED (§ 6) : `<module>/<AAAAMMJJ-HHMMSS>_<origine>.json`,
  origines `manuelle`, `avant-flash`, `avant-modele`.
- Secrets d'un module neuf : Wi-Fi par le provisionnement Improv sur la liaison série (`main/SerialImprov.cpp`), sans
  réseau ; mot de passe MQTT saisi une fois sur la page du module. Ne jamais les passer par MQTT : le firmware accepte
  `…/wifi-password/set` et `…/mqtt-url/set` (`main/main.cpp:388-402`), et un abonné à tout les journaliserait
  (`Tasmota/tasks/lessons.md:328`).
- Ordre par module, repris de l'outil Build WLED : compiler, sauvegarder les réglages s'il répond, flasher, vérifier
  (redémarrage constaté, version égale à celle du binaire). Un échec arrête ce module, les suivants continuent
  (`WLED/outils_docs/environnement/VIGILANCES_BUILD.md:118-121`).
- Journal de chaque lancement dans les données de l'outil, hors dépôt (`VIGILANCES_BUILD.md:132`) ; `flash.sh` écrit déjà
  le journal de démarrage dans `build/<env>/serial.log` (`tools/flash.sh:12`).
- Un nom de module hors règle est signalé sans bloquer ; une entrée refusée (clé secrète, clé inconnue) arrête l'opération
  et nomme la clé, jamais la valeur (`WLED-profils/pio-scripts/profil_wled.py:7-8`, spec `:143-145`).
- Taille : la partition `spiffs` fait 0xF000, soit 60 Kio (`partitions_singleapp.csv:7`). Une image SPIFFS par module
  (Tasmota construit une image FS par env, `pre_utilitaires_platformio.py:484-571`) devient inutile si le modèle passe
  par `/json/template`.

## 5. Annuaire d'outils

Version complète, Tasmota (port 7600, `Tasmota/outils_docs/guides_outils/annuaire.md`) :
- Registre en données pures : `dataclass Outil` (id, nom, groupe, aide, script, paramètres, port de page, journaux,
  `dans_job`, `route_occupe`, `arret_refuse`, `lieu`) et `dataclass Parametre` (clé, libellé, option, défaut, genre)
  (`Tasmota/outils_docs/scripts_python/outils_pc/annuaire_registre.py:20-56`).
- Présence : chaque outil dépose `presence/<port>.json` (nom, port, PID, jeton) sous `%LOCALAPPDATA%`, PID vérifié ; se
  fier à `GET /etat`, les fiches pouvant être périmées (`annuaire.md:24`, `:36`).
- Lancement avec paramètres, ports série détectés et outil qui tient chacun, console dans `consoles/<id>.log`, arrêt de
  tout l'arbre de processus (`annuaire.md:25-27`).
- Sécurité : client local seulement sur `127.0.0.1`, `localhost` ou `[::1]` (403 sinon, parade au DNS rebinding) ; POST
  `/lance` et `/arrete` avec l'en-tête `X-Annuaire: 1` et une origine autorisée ; depuis un autre appareil, jeton
  obligatoire, posé en cookie HttpOnly SameSite=Strict (`annuaire.md:33-35`, `acces_web.py:7-26`).
- Job Object Windows : les outils lancés meurent avec l'annuaire (`annuaire.md:32`). Port pris : sortie en code 1 ; second
  lancement : ouvre la page seulement (`annuaire.md:17`, `:37`).
- Tâche VS Code `runOn: folderOpen` qui ouvre la page (`annuaire.md:9`) ; l'utilisateur veut cette ouverture à chaque
  démarrage de VS Code (`Tasmota/tasks/lessons.md:133`).

À garder dans une version allégée : registre en dataclass, validation des paramètres (seule porte vers la ligne de
commande), présence avec PID vérifié, contrôle local/Host/Origin, en-tête exigé sur les POST. À omettre au début : jeton
commun entre outils, puces de lieu, barre commune. Ports : hors 7000-7995 (Tasmota) et 7810-7819 (WLED) ; un port en
double a déjà été payé (`Tasmota/tasks/lessons.md:244`).

## 6. Modèle WLED (prioritaire pour l'annuaire et les modules)

Le fork WLED a repris l'outillage Tasmota en plus léger ; c'est la base à copier.

Annuaire (`WLED/outils_wled/annuaire/`, port 7810 ; build 7813, faux module 7819, 7811-7812 réservés ;
`WLED/outils_docs/environnement/VIGILANCES_BUILD.md:86-88`) :
- `annuaire_registre.py` (145 lignes) : `GROUPES = ["Préparer", "Déployer", "Essais"]`, outils lancés par
  `python -m <module>` depuis la racine du dépôt, paramètres limités à `port_http` et `drapeau`, jamais de texte libre
  vers la ligne de commande (`:1-30`, `:100-130`).
- `annuaire_presence.py` (157) : fiche au PID mort supprimée, heure de création du processus comparée (`:1-30`).
- `annuaire_lanceur.py` (260), `annuaire_outils.py` (349, serveur), `annuaire_page.py` (475), `annuaire_page_modules.py` (186).
- `commun/` : `acces_web.py` (porté de Tasmota, préfixe `OUTILS_WLED_*`), `acces_barre.py`, `serveur.py`, `mdns.py`
  (requête unicast), `detection.py` (fusion mDNS, IP de la liste et voisins annoncés, `detection.py:1-5`), `modules.py`,
  `client_wled.py`.
- Données hors dépôt : `%LOCALAPPDATA%\outils_wled` (présence, consoles, icônes, `derniers.json`, jeton commun),
  déplaçable par `OUTILS_WLED_DOSSIER` pour les tests (`VIGILANCES_BUILD.md:90-95`).
- Tâche VS Code `folderOpen` : `${env:USERPROFILE}\.platformio\penv\Scripts\python.exe -u -m …` (`WLED/.vscode/tasks.json:42-48`).
  Ici, sans PlatformIO, prendre le Python de l'environnement ESP-IDF ou un Python du système.
- Tests : `python -m outils_wled.tests.test_tout`, VERT ou ROUGE (`VIGILANCES_BUILD.md:101-102`) ; faux module et faux
  outil de build pour essayer sans carte.

`modules.json` : voir § 4. Le lieu et la pièce se lisent dans le nom, pas dans un champ de plus.

Sauvegardes de réglages (`WLED/outils_wled/outils/build/build_sauvegarde.py:1-45`) :
- `outils_wled/sauvegardes/<env>/<AAAAMMJJ-HHMMSS>_<origine>_cfg.json` (et `_presets.json`), origines `manuelle`,
  `avant-flash`, `avant-restauration` ; la date vient du nom, pas de fiche annexe.
- Dossier ignoré par git (`WLED/.gitignore:52-53`) : il porte réseau et broches.
- Purge des automatiques au-delà des 5 plus récentes par origine ET de plus de 90 jours, jamais une manuelle (`:21`, `:45`).
- Comparaison sur JSON aplati (`a.b[2].c`), valeurs des clés à mot de passe masquées dans les écarts (`:15-17`).
- Le PIN du module ne voyage que dans le corps d'un POST, jamais dans un fichier ni un message (`:25`, `VIGILANCES_BUILD.md:121-122`).
- Une seule opération à la fois (verrou non bloquant) ; restauration sur un module effacé : cas à traiter à part
  (`WLED/tasks/plans/annuaire-wled-lot2.md:103`).

Profils par env (`WLED-profils/docs/superpowers/specs/2026-12-12-profils-par-env-wled-design.md`, encore sur la branche
`profils-par-env`) :
- Dossier sans la puce (`:103-104`) ; `cfg.json` partiel au périmètre fermé, `cfg.<puce>.json` facultatif limité aux
  clés matérielles, `presets.json` (`:127-139`).
- Refus d'un profil qui contient une clé secrète ou hors périmètre ; le refus nomme la clé, jamais la valeur (`:143-145`).
- SSID, broker et utilisateur MQTT restent hors profil, dans un en-tête de secrets local (`:146-148`).

Ce qui se transpose tel quel :
- `annuaire/` + `commun/` (renommer `outils_wled` en `outils_espresense`, choisir d'autres ports) ;
- `modules.json` et la détection mDNS (le module s'annonce `espresense-<room>`) ;
- les sauvegardes par module et par origine, avec `GET /json/template` à la place de `/cfg.json` ;
- le profil, qui devient `template.json` ; la surcharge par puce devient le champ `chip` du modèle, exigé dès qu'un
  réglage de broche est présent (`main/SettingsTemplate.h:9-13`) ;
- le faux module pour les bancs, en imitant `/json/template` et `/json/tele`.

## 7. Étiquettes QR

Source : `Tasmota/outils_docs/guides_outils/etiquettes_qr.md`.
- Contenu par défaut : du texte, pas de lien, lisible sans réseau quand la carte ne répond plus (`:8-10`). Une ligne par
  information avec son libellé, ou un texte libre de 120 caractères au plus (`:16-21`). Pour ESPresense : `room`,
  variante, lieu, id du module.
- Les clés de mot de passe ne sont jamais proposées, ni une valeur qui contient celle d'une clé secrète (`:19-20`).
- Seuils mesurés le 2026-11-12 : carré élémentaire de 0,45 mm au moins = lisible, 0,40 à 0,45 mm = limite, en dessous
  illisible. Texte court lisible à 15 mm, texte long à 20 mm. Une image au centre impose la correction H et grossit le
  code (`:33-36`).
- Impression à 100 %, sans ajustement, puis contrôle d'une règle imprimée de 50 mm ; planche d'essai à 15, 20, 25 et
  30 mm pour caler imprimante et téléphone (`:38-43`).
- Mode lien vers une fiche publique : deux filtres avant publication (pas de valeur secrète ; pas d'identifiant ni de
  paramètre d'accès dans une URL, d'IPv4 publique, d'IPv6 globale, de domaine joignable) ; une ligne refusée bloque
  tout (`:75-82`).
- Pièges : un texte de test avec barre oblique inverse écrit par heredoc Bash perd un caractère, écrire par l'outil
  Write (`Tasmota/tasks/lessons.md:221`) ; le badge « à réimprimer » compare une empreinte du texte imprimé (`:44-57`).

## 8. Syslog et MQTT

Syslog côté Tasmota (`Tasmota/outils_docs/guides_outils/syslog_tasmota.md`) :
- Serveur Python sans dépendance, écoute UDP 514 par défaut, page sur 7200, journal disque `--journal` (`:3`, `:13-19`).
- Formats RFC 5424 et anciens ; ligne du journal `AAAA-MM-JJ HH:MM:SS.mmm <ip> <hôte> <SEV> <texte>` (`:26`, `:31`).
- Pas de `SO_REUSEADDR` : un seul serveur sur le port 514 (`:38`). Lire l'horodatage de la dernière ligne avant de
  conclure « aucune erreur » (`:36`).

ESPresense n'a pas de client syslog (aucune occurrence dans `main/`). Son journal sort sur la console série et sur un
miroir TCP à un seul client, port 6053 (`main/Logger.h:6`, `main/main.cpp:608`). Pour le voir dans l'outil Tasmota, il
faudrait un petit relais TCP vers UDP sur le PC (à écrire) ; sinon, au réseau, la seule voie est MQTT.

MQTT côté Tasmota (`Tasmota/outils_docs/guides_outils/sniffeur_mqtt.md`) : sniffeur sur 7100, brokers et mots de passe
hors dépôt dans `%APPDATA%\sniffeur_mqtt\config.json` (`:35`), Client ID unique `sniffeur-<poste>-<pid>` pour ne
déconnecter personne (`:36`).

Ce que publie un module ESPresense :
- `espresense/rooms/<id>/status`, retenu, `online` puis `offline` par le testament (`main/main.cpp:39`, `main/mqtt.cpp:158-160`) ;
- `espresense/rooms/<id>/telemetry` (`main/main.cpp:337`) et les capteurs sous `espresense/rooms/<id>/<capteur>` ;
- `espresense/devices/<appareil>/<id>` pour chaque appareil BLE (`main/main.cpp:466-476`) ;
- abonnements `espresense/rooms/<id>/+/set`, `espresense/settings/+/config` (`main/mqtt.cpp:73-75`) et ses propres
  configs de discovery (`main/mqtt.cpp:133`) ;
- discovery Home Assistant sous le préfixe `homeassistant` (`main/defaults.h:45`, `main/mqtt.cpp:265`).

Organisation du broker (`serveurs-pi/tasks/plans/reseau-mqtt.md`) :
- Un compte par famille de clients, pas un compte par carte (`:102`) ; ACL par préfixe de topic depuis le 06/12 (`:88`, `:96`).
- Le compte de la famille des cartes Tasmota écrit et lit `cmnd/#`, `stat/#`, `tele/#`, `tasmota/#`, `fsmqtt/#`,
  `homeassistant/#`, `wled/#`, `jardin/#`, `chauffage/pac/#` ; il lit seulement `cave/#` et `chauffage/#` (`:96`).
- Bloquant pour ESPresense : `espresense/#` est absent des droits du compte des cartes (seuls les comptes Node-RED ont
  tout). En MQTT 3.1.1, une publication refusée ne renvoie aucune erreur au client (`:97`) : un module publierait dans le
  vide sans le savoir. Prérequis côté broker, avec l'accord de l'utilisateur : un compte de famille « espresense »,
  écriture et lecture sur `espresense/#` et `homeassistant/#`.
- Conventions visées : QoS 0 ou 1, testament sur `…/LWT`, retenu réservé aux états, alerte « silence » par capteur
  (`:67`) ; nommage cible `<zone>/<objet>/{tele,stat,cmnd}` (`:136`). ESPresense publie sous un préfixe fixe
  (`CHANNEL "espresense"`, `main/defaults.h:34`) : écart à signaler, pas à corriger dans le firmware.
- Un Pi journalise ce qu'il reçoit : tout réglage secret publié en MQTT finit dans un fichier lisible
  (`Tasmota/tasks/lessons.md:328`, `reseau-mqtt.md:59-61`).
- Tampon des cartes Tasmota à 2 Ko : un message plus gros coupe la connexion à chaque publication. Mesurer la taille des
  messages avant d'abonner un module (`Tasmota/tasks/lessons.md:321`).

## 9. Secrets

Comment fait serveurs-pi (`serveurs-pi/README.md:27-51`, `serveurs-pi/CLAUDE.md:14-20`) :
- git-crypt sur les dossiers sensibles, déclarés dans `.gitattributes` (`<dossier>/** filter=git-crypt diff=git-crypt -text`,
  et `.gitattributes !filter !diff` pour lui-même, `serveurs-pi/.gitattributes`).
- Clé hors dépôt, rangée aussi hors du PC. Nouveau poste : `git clone`, `git-crypt unlock <clé>`,
  `git config core.hooksPath scripts/git-hooks` (`README.md:29-33`).
- `scripts/secrets/collecte-valeurs.py` construit `secrets/valeurs-connues.txt` (chiffré) à partir des sauvegardes et des
  fichiers de comptes ; il n'affiche qu'un compte par source (`collecte-valeurs.py:1-4`, `:76-86`).
- `scripts/secrets/scan.py` cherche ces valeurs et des motifs (clé Google, jeton Telegram, clé privée, empreintes bcrypt
  et crypt, `mysql -p`) et n'affiche que `fichier:ligne : nature` ; modes arbre, `--index` (hook), `--tous`, chemins ;
  code 1 si trouvaille, 2 si la liste manque (`scan.py:1-16`, `:27-53`). En `--index`, il vérifie aussi que chaque
  fichier protégé commence par `\0GITCRYPT\0` dans l'index (`scan.py:40-43`).
- Hook `scripts/git-hooks/pre-commit` : une ligne, `exec python …/scan.py --index` (`pre-commit:1-4`).

Transposition à ESPresense :
1. Avant tout `git add` de `secrets/` : `git-crypt init`, `.gitattributes` avec `secrets/** filter=git-crypt diff=git-crypt -text`,
   et `secrets/` dans `.graphifyignore`, dans le même geste (`serveurs-pi/tasks/lessons.md:59`). Au 2026-12-13, ni
   `.gitattributes` ni `.graphifyignore` n'existaient ici, et `secrets/` n'était pas ignoré : un `git add .` le publierait.
2. Copier `scan.py` et le hook tels quels ; remplacer `collecte-valeurs.py`, propre aux Pi, par la lecture d'un fichier
   local des secrets des modules (Wi-Fi, MQTT) ou d'un `secrets/valeurs-connues.txt` rempli à la main.
3. Le firmware masque déjà les mots de passe en lecture (`***###***`, `main/Settings.cpp:25`, `:85-86`) et les exclut des
   modèles (`:207-208`). Garder quand même un filtre sur toute sortie de module avant affichage :
   `pass|pwd|mdp|key|token|jeton|ssid|bssid|mac|AP:` (`Tasmota/tasks/lessons.md:216`, `:326`). Lire un bloc de réglages
   par clé nommée, jamais un dictionnaire filtré au premier niveau (`:266`).
4. Tests portés d'un autre dépôt : IP et MAC remplacées par la plage de documentation `192.0.2.x` avant le premier
   commit (`WLED/tasks/lessons.md:7`) ; sinon il faut réécrire l'historique.

## 10. Leçons transposables

Format : `[date dépôt:ligne] | leçon | règle pour ESPresense`.

1. `[2026-07-15 Tasmota/tasks/lessons.md:18]` | PermissionError attribué à Defender sans mesure | nommer le processus détenteur avant d'accuser un antivirus.
2. `[2026-07-15 Tasmota:74]` | sortie redirigée en cp1252, toute la sortie perdue | `PYTHONIOENCODING=utf-8` pour tout outil Python redirigé.
3. `[2026-11-29 Tasmota:293]` | « serial noise » à toutes les vitesses = erreur d'encodage | lire la trace entière avant de baisser la vitesse.
4. `[2026-07-24 Tasmota:52]` | envoi du FS présenté comme un effacement | tout envoi de réglages remplace l'état vivant : sauvegarder le module avant.
5. `[2026-10-12 Tasmota:117]` | fichier non-firmware rangé dans le dossier flashé | ce qui part au module reste séparé des notes.
6. `[2026-10-13 Tasmota:124]` | tâches VS Code en `${userHome}` jamais lancées | `${env:USERPROFILE}`, et lancer la tâche une fois.
7. `[2026-10-14 Tasmota:126]` | carte identifiée par le nom d'un journal | comparer la MAC du module.
8. `[2026-10-31 Tasmota:171]` | IP du dépôt prise pour celle de la carte en ligne | interroger le module par son nom mDNS ou vérifier son id avant de conclure.
9. `[2026-10-31 Tasmota:175]` | build lancé pendant un build de l'utilisateur | contrôler les processus dans la même commande, abandonner s'il y en a.
10. `[2026-11-12 Tasmota:227]` | contrôle « build en cours » qui se compte lui-même | filtrer par nom d'exécutable.
11. `[2026-11-26 Tasmota:273]` | esptool lancé sur une carte en service prise pour une autre | identifier sans reset avant tout esptool.
12. `[2026-12-12 Tasmota:330]` | ouverture d'un port USB natif = redémarrage | ne jamais ouvrir un port pour tester s'il est libre.
13. `[2026-12-06 WLED/tasks/lessons.md:6]` | compilateur introuvable, outil lancé depuis Git Bash | ESP-IDF depuis PowerShell ; relancer `idf_tools.py` à la main pour lire l'erreur.
14. `[2026-12-12 WLED:12]` | envoi par câble vert sur faux outil, cassé sur carte | une fonction qui écrit sur un module n'est validée qu'après un essai réel.
15. `[2026-12-09 WLED:7]` | IP réelle recopiée dans des tests | plage `192.0.2.x` avant le premier commit.
16. `[2026-11-14 Tasmota:244]` | deux outils sur le même port | réserver les ports dans le registre avant d'en choisir un.
17. `[2026-11-22 Tasmota:266]` | dictionnaire filtré au premier niveau, secrets imbriqués affichés | lire les réglages clé par clé.
18. `[2026-11-28 Tasmota:285]` | sortie d'outil affichée avec son jeton d'accès | filtrer `jeton` dans toute sortie d'outil PC.
19. `[2026-12-10 Tasmota:328]` | secret renvoyé en MQTT et journalisé par un abonné à tout | aucun `wifi-password/set` ni `mqtt-url/set` par MQTT.
20. `[2026-12-05 Tasmota:321]` | message MQTT plus gros que le tampon, connexion coupée | mesurer la taille des messages avant d'abonner un module.
21. `[2026-09-27 Tasmota:86]` | commande qui redémarre la carte envoyée avant la mise à jour de ses réglages | appliquer le modèle en dernier ; un `POST /json/template` qui change quelque chose redémarre le module.
22. `[2026-12-01 serveurs-pi/tasks/lessons.md:4]` | réponse de module affichée avec un mot de passe | masque systématique sur toute réponse de module.
23. `[2026-12-01 serveurs-pi:6]` | client du broker absent du relevé (identifiant avec espaces) | lire l'identifiant Mosquitto avec un motif qui accepte les espaces, comparer par adresse.
24. `[2026-12-02 serveurs-pi:10]` | clients comptés sur le seul journal du jour | lire aussi le journal tourné à minuit pour vérifier la connexion d'un module.
25. `[2026-12-03 serveurs-pi:30]` | Git Bash convertit un argument qui commence par `/` | `MSYS_NO_PATHCONV=1` avant toute commande sur `/room` ou `/json/...`.
