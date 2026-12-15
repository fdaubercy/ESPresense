# Squelette du fork ESPresense : conception

Date : 2026-12-13. Statut : à valider par l'utilisateur.

## Intention

Le fork `fdaubercy/ESPresense` sert à poser des modules ESPresense (détection de présence BLE, publication MQTT)
dans les pièces de la maison, pour localiser au mieux les appareils. L'utilisateur veut l'organiser comme ses forks
Tasmota et WLED : un module = un environnement nommé `<puce>-<étage>-<local>`, un dossier par module, des réglages
versionnés, un annuaire d'outils (compilation, téléversement, réglages, QR code), des plans suivis, un CLAUDE.md qui
porte les conventions, des secrets chiffrés comme dans serveurs-pi. L'organisation de la maison se complète au fil des
échanges.

## Buts

- Créer un module (nouvel env) en remplissant un seul fichier `.cenv`, puis le compiler, le flasher, régler son Wi-Fi
  et ses réglages, et le sauvegarder, sans passer par le portail web du module.
- Garder le fork synchronisable avec l'amont (ESP-IDF pur depuis la PR #2497) à faible coût, et pouvoir proposer des
  améliorations à l'amont.
- Aucun secret en clair dans le dépôt public.

## Non-buts (pour ce squelette)

- L'annuaire, le configurateur d'env, les étiquettes QR, le syslog, l'outil de partitions, Berry : chacun a son plan
  (liste plus bas), réalisé après le squelette.
- Copier des dépôts tiers liés à ESPresense : plan à part, avec vérification de licence.

## Anti-buts

- Modifier des fichiers de l'amont au-delà d'une ligne d'inclusion (chaque modification = conflit à la synchro).
- Une image SPIFFS qui écrase les calibrations d'un module en place.
- Un module qui se met à jour seul vers le firmware officiel et perd les réglages de compilation du fork.

## Contraintes constatées

- Amont en ESP-IDF v5.4.4 (`.github/workflows/build.yml:13`). Build : `build.sh <env>` déduit la puce du préfixe du
  nom (`esp32s3*` -> esp32s3, `*-cdc` -> console USB native), sort dans `build/<env>/`, et `envs.cmake` fixe les
  defines dont `FIRMWARE="<env>"`. `build.sh` est un script bash : sous Windows, l'outil du fork rejoue sa logique
  (10 lignes) en appelant `idf.py` dans l'environnement d'ESP-IDF.
- `FIRMWARE` sert à l'URL de mise à jour automatique (`main/Updater.cpp:26`) : un env du fork nommé
  `esp32s3-rdc-cuisine` donne une URL inexistante. C'est voulu, et `auto_update` est mis à `false` dans les réglages.
- Réglages en SPIFFS, un fichier par clé (`main/Settings.cpp:54`). `POST /wifi/main|extras|hardware` n'écrit que les
  clés envoyées (`main/Settings.cpp:326`, #2582), mots de passe compris. `GET /json/template` exporte la configuration
  matérielle (sans mots de passe), `POST /json/template?dry` montre les changements.
- Un modèle (`POST /json/template`) peut porter n'importe quel réglage sauf ceux de type mot de passe
  (`main/Settings.cpp:208`, `main/SettingsTemplate.h:17`) ; `?dry` rend le diff `{key, from, to}` sans écrire.
- Wi-Fi provisionnable par le port série, protocole Improv (`main/SerialImprov.cpp:152`).
- Journal du module : série, plus un miroir TCP à un seul client sur le port 6053 (`main/Logger.h:6`). Pas de syslog.
- Broker MQTT : le compte des cartes n'a pas de droit sur `espresense/#` (`serveurs-pi/tasks/plans/reseau-mqtt.md:96`).
  En MQTT 3.1.1 une publication refusée ne renvoie rien : un module publierait dans le vide. Un compte « espresense »
  (écriture et lecture sur `espresense/#` et `homeassistant/#`) est à créer sur le broker, avec l'accord de
  l'utilisateur (règle de serveurs-pi : action par action sur les Pi).
- Ne jamais pousser un secret par MQTT (`wifi-password/set`, `mqtt-url/set` existent) : un Pi journalise tout ce qu'il
  reçoit.
- Sous Windows, `build.sh` et `tools/flash.sh` ne tournent pas tels quels (bash, `lsof`, `export.sh` ; `idf_tools.py`
  refuse Git Bash). Déduction du cas WLED, à confirmer au premier build.
- Lieux de la maison (codes de Tasmota) : `etage2`, `rdc`, `cave`, `garage`, `bureau` (premier étage), `jardin`.
  `room` donne le topic `espresense/rooms/<id>` et le nom d'hôte `espresense-<room>`.
- Flash 4 Mo, `app0`/`app1` de 1920 Ko chacun (`partitions_singleapp.csv`), même sur une carte de 16 Mo.
- Premier module connu : ESP32-S3 (16 Mo de flash, 8 Mo de PSRAM) sur COM9 par une puce
  CH343 (UART), donc base `esp32s3` (pas `-cdc`). Ce sera la cuisine, au rez-de-chaussée.

## Approches considérées pour appliquer les réglages

1. **Image SPIFFS par module** (retenue au départ, abandonnée) : simple, mais efface tous les réglages du module,
   exige le câble à chaque fois et écrit le mot de passe Wi-Fi en clair dans un fichier généré.
2. **Defines seuls** : ne valent qu'au premier démarrage, et le Wi-Fi n'a pas de define.
3. **Improv pour le Wi-Fi, puis `POST` partiel des réglages par HTTP** (choix de l'utilisateur, 2026-12-13) :
   n'écrit que les clés voulues, fonctionne par Wi-Fi une fois le module posé, s'appuie sur l'interface que l'UI de
   l'amont utilise elle-même. Limite : l'interface web d'ESPresense n'a pas d'authentification, le mot de passe MQTT
   traverse le réseau local en clair comme lors d'une saisie dans l'UI.

Base du dépôt : suivre l'amont ESP-IDF (choix de l'utilisateur, 2026-12-13 ; `master` avancé sur `upstream/main`
f8ac9c5) plutôt que rester sur l'ancien code PlatformIO figé.

## Conception

### Arborescence (ajouts du fork, aucun dans les dossiers de l'amont)

```
CLAUDE.md                     réécrit par le fork (décision de l'utilisateur ; conflit possible à la synchro)
fork_envs.cmake               defines ajoutés par le fork (voir « Compilation »)
modules/
  base/esp32-base.cenv        modèles de départ, copiés pour créer un module
  base/esp32s3-base.cenv
  <étage>/<local>/<env>.cenv  un dossier par module, ex. rdc/cuisine/esp32s3-rdc-cuisine.cenv
  <étage>/<local>/sauvegardes/ réglages lus sur le module, valeurs sensibles remplacées par @secret: (suivis par git)
  <étage>/<local>/journal.md   une ligne par action de l'outil, sans secret
  <étage>/<local>/recherches/  notes, mesures, captures propres au module
  <étage>/<local>/fichiers/    fichiers à téléverser plus tard
outils_espresense/            code des outils PC (modèle : outils_wled/ du fork WLED)
outils_docs/                  documentation : INDEX.md (aiguillage), guides_outils/, materiel/ (manuels par module),
                              connaissances/ (reprises des dépôts voisins), environnement/
secrets/                      chiffré par git-crypt (clé de serveurs-pi), en clair sur ce PC
scripts/git-hooks/pre-commit  contrôle des secrets (modèle serveurs-pi : scan.py --index)
tasks/                        plans (tasks/plans/, format _FORMAT.md), index README.md, lessons.md
docs/superpowers/specs/       conceptions validées
```

Étages : les codes de lieu de Tasmota (voir « Contraintes »), complétés au fil des échanges. Nom d'env :
`<puce>[-cdc]-<étage>-<local>`, la puce en tête pour que `build.sh` choisisse la cible. Le dossier, lui, ne porte
pas la puce (choix de Claude, repris de WLED) : changer de carte dans la cuisine ne renomme que le `.cenv`, et les
sauvegardes et recherches restent en place.

### Le fichier `.cenv` (INI, suivi par git, sans secret)

```ini
[module]
base     = esp32s3          ; env de l'amont dont on part (esp32, esp32s3, esp32s3-cdc...)
port     = COM9             ; câble : flash, moniteur, Improv
etage    = rdc
local    = cuisine
adresse  =                  ; IP ou nom mDNS une fois sur le réseau (rempli par l'outil)

[compilation]               ; defines ajoutés au build, un par ligne

[reglages]                  ; clés envoyées par POST partiel, noms = ceux de main/Settings
room        = Cuisine
mqtt_host   = @secret:mqtt_host
mqtt_user   = espresense      ; un nom de compte n'est pas un secret (et le scan le prendrait partout)
mqtt_pass   = @secret:mqtt_pass
auto_update = false

[wifi]
ssid = @secret:wifi_maison_ssid
mdp  = @secret:wifi_maison_pass
```

Un `@secret:<nom>` est remplacé au moment de l'envoi par la valeur de `secrets/valeurs.ini` (chiffré). Les clés sans
secret partent dans un modèle (`POST /json/template`, diff par `?dry` d'abord) ; les réglages de type mot de passe
(`mqtt_user`, `mqtt_pass`, `wifi-password`, `ap-password` : `pstring` du firmware) partent par `POST /wifi/main`
partiel, seuls.

### Compilation

Une seule ligne ajoutée à la fin d'`envs.cmake` : `include(${CMAKE_CURRENT_LIST_DIR}/fork_envs.cmake OPTIONAL)`.
`fork_envs.cmake` ajoute à `FW_DEFS` le contenu de la variable CMake `FORK_DEFS` (liste) que l'outil passe à
`idf.py -DFORK_DEFS=...`, lue dans `[compilation]`. Sans `FORK_DEFS`, rien ne change : les builds de l'amont sont
identiques.

### Outil de module (CLI d'abord, page de l'annuaire ensuite)

`python outils_espresense/module.py <env> <action>`, actions dans l'ordre d'un premier déploiement :

1. `sauvegarde` : GET `/wifi/main`, `/wifi/extras`, `/wifi/hardware` (tous les réglages ; les mots de passe
   reviennent masqués `***###***`) et `/json/template` (matériel). `GET /json/template` seul ne suffit pas : il
   n'exporte que le matériel différent du défaut (`main/Settings.h:51-54`). Avant écriture, chaque valeur sensible
   (SSID, broker, compte MQTT, et toute valeur égale à une valeur de `secrets/valeurs.ini`) est remplacée par son
   `@secret:<nom>` (choix de l'utilisateur, 2026-12-13) : la sauvegarde est lisible dans le dépôt public et
   restaurable. Fichier `sauvegardes/<AAAAMMJJ-HHMMSS>_<origine>.json` (origines : manuelle, avant-flash,
   avant-reglage ; modèle WLED), purge au-delà de 5 automatiques et 90 jours, jamais une manuelle. Le hook
   pre-commit des secrets couvre ces fichiers.
2. `compile` : rejoue `build.sh` (cible déduite du préfixe, `sdkconfig.cdc` si `-cdc`) avec `FORK_DEFS`.
3. `flash` : par câble (`port`) au premier passage, précédé d'un `erase-flash` pour un module neuf (accord de
   l'utilisateur pour la cuisine, 2026-12-13 : la carte ne porte que la démo d'usine) ; puis lecture du log série et
   de l'IP, écrite dans `adresse`. Ensuite par le réseau, voie « URL de mise à jour » (choix de l'utilisateur) :
   l'outil sert `espresense.bin` par un serveur HTTP temporaire du PC et règle `update` sur le module, qui le
   télécharge au redémarrage (`main/Updater.cpp:122`, `CONFIG_ESP_HTTPS_OTA_ALLOW_HTTP=y`). Ni espota ni
   `arduino_ota` : rien n'écoute en permanence sur le module. Prérequis : une règle de pare-feu Windows entrante sur
   le port du serveur, réseau privé seulement.
4. `wifi` : Improv sur `port` avec le réseau de `[wifi]`.
5. `regle` : `POST /json/template?dry` avec les clés sans secret de `[reglages]`, affichage du diff, puis POST réel
   (le module redémarre si quelque chose change) ; ensuite POST `/wifi/main` des seuls mots de passe. Relecture.
   Les ports série natifs (`-cdc`) redémarrent la carte à l'ouverture : identifier une carte sans reset (DTR et RTS
   bas, comme `tools/serial_log.py`) et vérifier sa MAC.

Chaque action écrit une ligne dans `modules/<étage>/<env>/journal.md` (date, action, résultat), sans secret.

### Secrets

`.gitattributes` : `secrets/** filter=git-crypt diff=git-crypt`. `git-crypt unlock` avec la clé de serveurs-pi
(`Cles-depots\serveurs-pi.git-crypt.key`, hors dépôt). Avant le premier commit qui touche `secrets/` : `git-crypt
status` puis vérification que le blob indexé commence par `\0GITCRYPT`. Hook `pre-commit` (copie adaptée de
serveurs-pi). `secrets/reseau-notes.md` existe déjà en local : il n'est ajouté qu'après ces vérifications.

### CLAUDE.md

Réécrit, auto-suffisant comme celui de Tasmota : démarrage de session (lessons, plans, INDEX), Ponytail (actif ; aussi
déclaré dans `.claude/settings.json` pour un autre poste), commits (français sans accents, préfixes conventionnels,
controleur-secrets avant commit, preparateur-push avant push, jamais `--force`), build et flash ESP-IDF sous Windows,
règles d'AGENTS.md de l'amont (reprises ou référencées), secrets, fichiers de l'amont à ne pas toucher (`AGENTS.md`,
`envs.cmake` sauf la ligne d'include, `build.sh`), graphify (carte créée, `/graphify --update` avant chaque commit).

## Plans à ouvrir (tasks/plans/)

| Chantier | Famille | Contenu |
|---|---|---|
| socle-depot | socle | ESP-IDF installé et build `esp32s3` vert, CLAUDE.md, arborescence, git-crypt et hook, `fork_envs.cmake`, `.cenv` de base, graphify |
| outil-module | outils | `module.py` (5 actions) et ses bancs |
| module-cuisine | modules | prérequis : compte MQTT « espresense » sur le broker (accord de l'utilisateur) ; puis `.cenv`, flash, Wi-Fi, réglages, sauvegarde, vérification MQTT |
| annuaire | outils | annuaire allégé, port 7610, modèle WLED ; page de l'outil de module |
| configurateur-env | outils | page qui crée ou modifie un `.cenv` (champs, listes, cases, volets) |
| etiquettes-qr | outils | page d'impression des étiquettes (port 8630) : IP et MAC lues par le PC (secrets, table ARP), seuils Tasmota ; sans firmware ni define (décision du 2026-12-15) |
| syslog | outils | relais PC du miroir TCP 6053 de chaque module vers le serveur syslog (sans toucher au firmware) ; syslog natif = candidat PR amont |
| partitions | outils | import de l'outil de partitions de Tasmota, pour un futur système de fichiers |
| berry-etude | firmware | faisabilité d'un moteur Berry (S3 avec PSRAM), essai jetable avant décision |
| contributions-amont | depot | sauvegarde complète (#2493), syslog, autres améliorations ; recherche de dépôts liés (licences) |

## Laissé au constructeur

- Les noms exacts des clés de réglage (lus sur le module par l'outil).
- La façon d'obtenir l'environnement d'ESP-IDF depuis Python sous Windows (`export.ps1` ou `idf_tools.py export`).
- Le client Improv (bibliothèque existante ou ~50 lignes sur `pyserial`).
- Le format de `secrets/valeurs.ini`.
