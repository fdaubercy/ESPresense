---
chantier: socle-depot
titre: Socle du fork ESPresense (build Windows, secrets, envs du fork, règles)
objectif: Un dépôt où l'on compile esp32s3 sous Windows, où les secrets sont chiffrés et où les règles du fork sont écrites
statut: clos
cree: 2026-12-13
maj: 2026-12-14
famille: socle
spec: 2026-12-13-squelette-depot-design.md
---
# Socle du fork ESPresense

> Pour l'agent qui exécute : skill superpowers:executing-plans (ou subagent-driven-development), une action à la fois,
> case cochée seulement avec ` - preuve : `. Conception : `docs/superpowers/specs/2026-12-13-squelette-depot-design.md`.

## Contexte

`master` = `upstream/main` f8ac9c5 (ESP-IDF 5.4.4 pur, avance rapide du 2026-12-13). ESP-IDF 5.4.4 installé dans
`C:\esp\v5.4.4\esp-idf` (esp32 et esp32s3, `install.ps1` sorti en 0). Déjà en place, non commité : `.claude/` (agents,
commandes, hooks, suivi des plans), `tasks/`, `outils_docs/connaissances/REPRISES_DEPOTS_VOISINS.md`, la conception.
`secrets/reseau-notes.md` existe en clair, exclu par `.git/info/exclude` jusqu'à l'action A2.

Contraintes globales (de la conception) :
- Fichiers de l'amont : `AGENTS.md`, `build.sh` intouchés ; `envs.cmake` reçoit une seule ligne ; `CLAUDE.md` réécrit.
- Aucun secret en clair dans un fichier suivi ; dépôt public.
- Binaire sous 1920 Ko (`0x1E0000`, `partitions_singleapp.csv`).
- Commits en français sans accents, préfixes conventionnels, sans `Co-Authored-By` ; `controleur-secrets` avant
  chaque commit ; `/graphify --update` avant `git add` dès que `graphify-out/` existe.

Points d'attention (non couverts ailleurs) :
- Un `sdkconfig` déjà présent dans `build/<env>/` masque un changement de `sdkconfig.defaults*` : le supprimer après
  avoir changé de fragments.
- `idf_tools.py` refuse Git Bash : tout build passe par PowerShell après `export.ps1`.
- Le commit qui ajoute `secrets/` doit être le premier à le contenir chiffré : jamais un `git add secrets/` avant A2.3.

## A1 : Compiler esp32s3 sous Windows

- [x] Dans PowerShell : `& C:\esp\v5.4.4\esp-idf\export.ps1`, puis `$env:IDF_TARGET='esp32s3'; idf.py -B build/esp32s3
  -DSDKCONFIG=build/esp32s3/sdkconfig -DSDKCONFIG_DEFAULTS=sdkconfig.defaults -DFW_ENV=esp32s3 build` (logique de
  `build.sh` pour `esp32s3`, sans `-cdc`). Attendu : `build/esp32s3/espresense.bin` et une ligne de taille sous 1920 Ko. - preuve : `build/esp32s3/espresense.bin` 1 551 264 octets, `0x65460 bytes (21%) free`, 2181 s, code 0
- [x] Même chose pour `esp32` (`IDF_TARGET=esp32`, `-B build/esp32`, `-DFW_ENV=esp32`). - preuve : `build/esp32/espresense.bin` 1 426 128 octets, `0x83d30 bytes (27%) free`, code 0, aucun `ESSAI_FORK` dans `compile_commands.json`
- [x] Noter la commande exacte, la durée du premier build et les pièges rencontrés dans
  `outils_docs/environnement/BUILD_WINDOWS.md` (créé ici) et une leçon par piège dans `tasks/lessons.md`. - preuve : `outils_docs/environnement/BUILD_WINDOWS.md` ; leçon du 2026-12-13 (36 min, journal hors racine)

## A2 : Secrets chiffrés (git-crypt, clé de serveurs-pi)

- [x] `.gitattributes` (créé) : `secrets/** filter=git-crypt diff=git-crypt -text` et `.gitattributes !filter !diff`.
- [x] `git-crypt unlock <clé de serveurs-pi, hors dépôt>` ; `git-crypt status` montre `secrets/`
  en « encrypted ». - preuve : `git-crypt status -e` -> `encrypted: secrets/reseau-notes.md`
- [x] Retirer la ligne `secrets/` de `.git/info/exclude` ; `git add secrets/` puis vérifier que chaque blob indexé de
  `secrets/` commence par `\0GITCRYPT` (`git cat-file -p :secrets/reseau-notes.md | head -c 10 | od -c`). - preuve : `\0 G I T C R Y P T` pour reseau-notes.md et valeurs.ini
- [x] `secrets/valeurs.ini` (créé, chiffré) : section `[valeurs]`, une ligne `nom = valeur` par secret
  (`mqtt_host`, `mqtt_user`, `mqtt_pass`, `wifi_maison_ssid`, `wifi_maison_pass`), valeurs saisies par
  l'utilisateur ou recopiées par lui depuis serveurs-pi ; Claude ne les affiche jamais. - preuve : clés créées vides, blob indexé chiffré ; `mqtt_user` retiré (nom de compte, pas un secret : faux positifs du scan) ; valeurs à saisir par l'utilisateur
- [x] `scripts/secrets/scan.py` adapté de serveurs-pi (n'affiche que `fichier:ligne : nature`, lit les valeurs dans
  `secrets/valeurs.ini`, contrôle l'en-tête GITCRYPT des fichiers de `secrets/` indexés) avec un banc
  `scripts/secrets/test_scan.py` : un fichier suivi contenant une valeur connue -> code 1 ; un fichier propre -> 0 ;
  un fichier de `secrets/` non chiffré dans l'index -> 1. - preuve : `python scripts/secrets/test_scan.py` -> 5 tests, VERT ; scan de l'arbre : 327 fichiers, 0 trouvaille
- [x] `scripts/git-hooks/pre-commit` (une ligne, `exec python .../scan.py --index`) et
  `git config core.hooksPath scripts/git-hooks` ; essai : un commit d'un fichier piégé est refusé. - preuve : commit de `piege_hook.txt` (motif clé Google) refusé, code 1, HEAD inchangé f8ac9c5

## A3 : Defines propres à un module (`fork_envs.cmake`)

- [x] `fork_envs.cmake` (créé) : `if(FORK_DEFS)` -> `list(APPEND FW_DEFS ${FORK_DEFS})`. - preuve : `fork_envs.cmake` (6 lignes)
- [x] Dernière ligne ajoutée à `envs.cmake` : `include(${CMAKE_CURRENT_LIST_DIR}/fork_envs.cmake OPTIONAL)`. - preuve : `git diff envs.cmake` : 3 lignes ajoutées en fin (ligne vide, commentaire, `include(... OPTIONAL)`)
- [x] Vérification : build `esp32s3` avec `-DFORK_DEFS="ESSAI_FORK=1"` ; `build/esp32s3/compile_commands.json`
  contient `-DESSAI_FORK=1`, et un build sans `FORK_DEFS` ne le contient pas. - preuve : avec `-DFORK_DEFS=ESSAI_FORK=1` : 46 occurrences dans `compile_commands.json` ; avec `-DFORK_DEFS=` : 0, binaire revenu à 0x17aba0 ; `-UFORK_DEFS` refusé par `idf.py` (guide corrigé)

## A4 : Arborescence et `.cenv` de base

- [x] `modules/base/esp32-base.cenv` et `modules/base/esp32s3-base.cenv` (créés), sections `[module]` (`base`,
  `port`, `etage`, `local`, `adresse`), `[compilation]`, `[reglages]` (`room`, `mqtt_host = @secret:mqtt_host`,
  `mqtt_user = @secret:mqtt_user`, `mqtt_pass = @secret:mqtt_pass`, `auto_update = false`), `[wifi]`
  (`reseau = @secret:wifi_maison`), commentés pour servir de modèle (format exact : conception, section « Le fichier
  `.cenv` »). - preuve : `modules/base/esp32-base.cenv`, `modules/base/esp32s3-base.cenv` (`[wifi]` en `ssid`/`mdp`, `mqtt_user = espresense` en clair, réglage `pstring` du firmware)
- [x] `outils_docs/INDEX.md` (créé) : aiguillage situation -> fichier (build Windows, secrets, créer un module,
  connaissances reprises, plans). - preuve : `outils_docs/INDEX.md`, 13 situations
- [x] `outils_docs/materiel/README.md` (créé) : un sous-dossier par type de carte pour manuels et brochages. - preuve : `outils_docs/materiel/README.md` avec la carte de COM9

## A5 : CLAUDE.md du fork et Ponytail

- [x] Réécrire `CLAUDE.md` (auto-suffisant, modèle Tasmota, sous 200 lignes) : démarrage de session (`tasks/lessons.md`,
  `tasks/plans/`, `outils_docs/INDEX.md`), règles d'`AGENTS.md` de l'amont reprises en une ligne chacune avec renvoi,
  build et flash ESP-IDF sous Windows (renvoi à `BUILD_WINDOWS.md`), modules et `.cenv`, secrets (jamais afficher
  `secrets/`, `@secret:`), commits et push (agents `controleur-secrets`, `preparateur-push`, jamais `--force`, jamais
  `upstream`), fichiers de l'amont à ne pas toucher, Ponytail (actif dans ce dépôt), graphify, synchro du fork
  (agent `diagnostic-synchro-fork`, jamais de sa propre initiative). - preuve : `CLAUDE.md` 96 lignes, aucun chemin personnel
- [x] `.claude/settings.json` : ajouter `"enabledPlugins": {"ponytail@ponytail": true}` sans toucher aux autres clés. - preuve : `enabledPlugins.ponytail@ponytail = true`, `permissions` et `hooks` intacts
- [x] Relecture du CLAUDE.md par la skill `ecriture-naturelle`. - preuve : 2 tics (gras semé, n° 3) corrigés ; ajout de la ligne `.gitignore` dans « Fichiers de l'amont »

## A6 : Carte graphify

- [x] `.graphifyignore` (créé) : `secrets/`, `build/`, `managed_components/`, `ui/node_modules/`, `main/ui_*.h`. - preuve : `.graphifyignore` (10 lignes, `secrets/` en tête)
- [x] `/graphify` sur le dépôt ; `graphify-out/graph.json` existe. - preuve : `graphify-out/graph.json` (169 communautés, 0 fichier partiel), `.gitignore` : internes de graphify exclus comme dans WLED

## A7 : Premier commit du fork

- [x] Agent `controleur-secrets` sur l'index : verdict sans bloquant. - preuve : deux passages : 1er bloquant (MAC en clair, déplacée dans secrets/reseau-notes.md), 2e « rien de bloquant », 52 fichiers
- [x] `/commite` : commit(s) du socle sur `master`. - preuve : commit e620ef9 sur master (52 fichiers), blobs de secrets/ chiffrés dans HEAD
- [x] Push sur `origin` après `preparateur-push` (« on peut pousser »), sur demande de l'utilisateur. - preuve : push 2026-12-14 `f8ac9c5..49e29c3 master -> master` (commit refait avec l adresse noreply GitHub, arbre identique a e620ef9)

## Améliorations restantes

- [x] [projet] Variante `-cdc` d'un `.cenv` de base quand une carte branchée en USB natif arrivera. - preuve : `modules/base/esp32s3-cdc-base.cenv` ; build `build/esp32s3-cdc/espresense.bin` 1 549 968 octets (0x17a690), `CONFIG_ESP_CONSOLE_USB_SERIAL_JTAG=y` dans son sdkconfig

## Vérification

`idf.py` sort en 0 pour esp32 et esp32s3 ; `git-crypt status` ; `python scripts/secrets/test_scan.py` vert ;
`node .claude/hooks/index_plans.mjs --verifier` vert.

## Bilan

- Ce qui a marché : build ESP-IDF 5.4.4 sous Windows (esp32, esp32s3, esp32s3-cdc), secrets chiffrés par git-crypt
  avec la clé de serveurs-pi, `FORK_DEFS` passé sans toucher au code de l'amont, contrôle de pré-push avant le premier
  push.
- Ce qui a raté : affichage de valeurs secrètes de serveurs-pi dans la conversation ; MAC écrite dans deux fichiers
  publics (bloquée par `controleur-secrets`) ; commit d'abord signé de l'adresse e-mail personnelle, refait avec
  l'adresse noreply avant le push.
- Règle retenue : rien de la maison (MAC, IP, nom d'hôte) hors de `secrets/` ; ne jamais imprimer une ligne d'un
  fichier de secrets (`tasks/lessons.md`, 2026-12-13) ; identité git du dépôt = adresse noreply GitHub.
- Cases ouvertes : aucune.
