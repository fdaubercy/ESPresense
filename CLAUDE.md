# ESPresense (fork personnel fdaubercy) : règles de ce dépôt

> Ces règles ne valent que pour ce dépôt. Elles complètent `~/.claude/CLAUDE.md` et priment en cas de contradiction.
> Fichier auto-suffisant : sur un autre poste, le CLAUDE.md global n'existe pas ; tout ce qu'il faut est ici ou
> pointé d'ici. Fichier de l'amont réécrit par le fork (décision du 2026-12-13) : à chaque synchro où l'amont le change,
> reporter ses nouveautés ici (l'amont y renvoie seulement à `AGENTS.md`).

## But du fork

Poser des modules ESPresense (présence BLE, publication MQTT) dans les pièces de la maison pour localiser au mieux les
appareils. Un module = un fichier `.cenv` dans `modules/<étage>/<local>/`, déployé et réglé par les outils du dépôt.
L'organisation de la maison se complète au fil des échanges (`outils_docs/connaissances/REPRISES_DEPOTS_VOISINS.md` § 1).

## Au démarrage de chaque session

Une session démarre froide : ce qui survit est écrit dans ces fichiers.
1. `tasks/lessons.md` : erreurs déjà commises et règles qui en découlent. Avant de toucher un sujet, y chercher par
   mot-clé.
2. `tasks/README.md` puis le plan actif de `tasks/plans/` (format `tasks/plans/_FORMAT.md`) ; le mod `suivi-plan`
   (global) en injecte le résumé.
3. `outils_docs/INDEX.md` : quelle situation, quel fichier lire.
4. Conception du squelette : `docs/superpowers/specs/2026-12-13-squelette-depot-design.md`.

Après chaque correction de l'utilisateur : une entrée dans `tasks/lessons.md`, format
`[AAAA-MM-JJ] | ce qui s'est mal passé | règle à suivre`. Ajout seulement, jamais de suppression.

## Façon de travailler

- Ponytail est actif dans ce dépôt (plugin `ponytail@ponytail`, déclaré dans `.claude/settings.json`) : la plus
  petite modification qui résout tout le problème, rien « pour plus tard ».
- L'utilisateur a donné son accord d'avance pour les outils et les scripts du dépôt (2026-12-13) : avancer sans
  demander, poser une question seulement pour un vrai choix de conception. Restent soumis à leurs propres règles : les
  Pi et le broker MQTT (règles de serveurs-pi : action par action, avec son « oui »), le push vers `upstream`,
  l'affichage d'un secret.
- Plans : cocher une étape seulement avec ` - preuve : ` (commit, `fichier:ligne`, sortie d'un banc), mettre à jour
  `maj:`. L'index `tasks/README.md` se régénère seul quand Claude édite un plan (sinon
  `node .claude/hooks/index_plans.mjs`).

## Règles de l'amont (`AGENTS.md`, à relire à chaque synchro)

- Lire les principes produit de `CONTRIBUTING.md` avant de proposer ou porter une fonction : l'écoute passive d'abord,
  toute émission limitée aux appareils choisis et bornée.
- Projet ESP-IDF v5.4 pur : ni Arduino ni PlatformIO.
- Après une modification de `ui/` : `npm run build` dans `ui/` (Node 22+) régénère `main/ui_*.h`, à commiter avec.
- Tests hôte : `./test/run.sh` (environnement ESP-IDF chargé). Ce que chaque contrôle vérifie : `TESTING.md`.
- Mémoire des empreintes BLE = budget fixe (`DEFAULT_MAX_FINGERPRINTS` par puce, `main/defaults.h`) : toute mémoire
  ajoutée (tâche, tampon, cache, fonction) se paie en empreintes en moins.
- Binaire sous 1920 Ko (`app0`/`app1` = `0x1E0000`, `partitions_singleapp.csv`).

## Build et flash sous Windows

ESP-IDF 5.4.4 dans `C:\esp\v5.4.4\esp-idf` (esp32 et esp32s3). `build.sh` et `tools/flash.sh` sont des scripts bash
de l'amont : sous Windows, passer par PowerShell après `. C:\esp\v5.4.4\esp-idf\export.ps1` et rejouer leur logique
(détail et pièges : `outils_docs/environnement/BUILD_WINDOWS.md`). `idf_tools.py` refuse Git Bash. Sortie d'un build
dans `build/<env>/` (ignoré), jamais à la racine.

## Modules et `.cenv`

- Nom d'env : `<puce>[-cdc]-<étage>-<local>` (ex. `esp32s3-rdc-cuisine`), la puce en tête pour que la cible se déduise.
  Dossier : `modules/<étage>/<local>/` (sans la puce : changer de carte garde sauvegardes et recherches).
- Lieux : `rdc`, `etage2`, `bureau` (1er étage), `cave`, `garage`, `jardin`.
- Modèles : `modules/base/esp32-base.cenv`, `esp32s3-base.cenv` (convertisseur série, console UART),
  `esp32s3-cdc-base.cenv` (USB natif : l'ouverture du port redémarre la carte).
- `[module]`, `[compilation]` (defines passés par `fork_envs.cmake`), `[reglages]` (clés du firmware), `[wifi]`.
- `auto_update = false` dans chaque module : sinon il repasse seul au firmware officiel.
- Réglages appliqués par l'outil : Wi-Fi par Improv (série), puis `POST /json/template?dry` (diff), puis écriture des
  seules clés changées ; réglages de type mot de passe (`mqtt_user`, `mqtt_pass`, `wifi-password`) par `POST /wifi/main`.
- Jamais de secret envoyé par MQTT (`wifi-password/set`, `mqtt-url/set` existent) : un Pi journalise tout.

## Secrets (dépôt PUBLIC)

- `secrets/` est chiffré par git-crypt (même clé que serveurs-pi, rangée hors dépôt ; voir le README de serveurs-pi) et
  en clair sur ce PC. Ne JAMAIS afficher un fichier de `secrets/`, même « masqué » : n'imprimer que des noms, des
  comptes, présent ou absent (leçon du 2026-12-13).
- Un `.cenv` renvoie à `secrets/valeurs.ini` par `@secret:<nom>`. Un nom de compte ou un port n'est pas un secret.
- Hook pre-commit : `scripts/git-hooks/pre-commit` (`git config core.hooksPath scripts/git-hooks`, à refaire sur un
  nouveau poste avec `git-crypt unlock <clé>`) ; banc `python scripts/secrets/test_scan.py`.

## Commits et push

- Messages en français, sans accents, préfixes conventionnels anglais (`feat:`, `fix:`, `docs:`, `chore:`), sans
  `Co-Authored-By`. Commande `/commite`.
- Avant tout commit : `/graphify --update` (carte `graphify-out/`), puis agent `controleur-secrets`, puis `git add` et
  `git commit` dans un appel suivant.
- Avant tout push : agent `preparateur-push` (verdict STOP = pas de push). Push vers `origin` seulement, jamais
  `upstream`, jamais `--force`.
- Contributions à l'amont : branche dédiée et PR, plan `contributions-amont`.

## Fichiers de l'amont

- Ne pas toucher : `AGENTS.md`, `build.sh`, `tools/`, `main/` (sauf plan `firmware` décidé), `.github/`.
- `envs.cmake` : seule l'inclusion de `fork_envs.cmake` en fin de fichier.
- `.gitignore` : seul le bloc graphify en fin de fichier.
- `.claude/settings.json` : seules les clés `hooks` et `enabledPlugins` sont du fork.

## Synchro du fork

Le hook `SessionStart` (`.claude/hooks/verifie_synchro_fork.sh`) signale le retard de `master` sur `upstream/main`. Ne
pas synchroniser de sa propre initiative : agent `diagnostic-synchro-fork`, puis décision de l'utilisateur.
