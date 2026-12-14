---
description: Commite le travail en cours selon les regles du fork ESPresense (et pousse avec l'argument « pousse », apres preparateur-push)
argument-hint: "[pousse] [precision sur le perimetre ou le message]"
---

Commite le travail demande dans ce depot, selon ses regles. Arguments : `$ARGUMENTS`
(`pousse` = pousser apres le commit ; tout autre texte precise le perimetre ou le message).

Le depot est un fork PUBLIC (`origin` = fdaubercy/ESPresense, `upstream` = ESPresense/ESPresense, branche locale `master`).
Regles sources, a ne pas contredire : ce fichier, `CLAUDE.md` (reecrit par le fork), `AGENTS.md` (de l'amont : build, flash,
interface ; on n'y touche pas) et `tasks/lessons.md`.

## 1. Etat des lieux : lecture seule

1. `git status --porcelain` et `git diff --stat HEAD` ; lire le diff des fichiers du perimetre.
2. Classer chaque fichier modifie ou nouveau :
   - **Travail de cette session** (ou designe dans les arguments) : a commiter.
   - **Generes par l'interface** : si `ui/` a change (hors `package-lock.json`), lancer `npm run build` dans `ui/` (regle
     d'`AGENTS.md`) et inclure les en-tetes `main/ui_*.h` regeneres, dans le meme commit que la modification de `ui/`.
   - **`secrets/`** : ne s'ajoute que si `git check-attr filter -- secrets/<fichier>` repond `git-crypt`. Sans cette regle
     (pas de `.gitattributes`) : STOP, le fichier partirait en clair sur un depot public. Jamais `git add -f`.
   - **Jamais ajoutes** : `.env`, `settings.local.json`, `build/`, `sdkconfig` et `sdkconfig.old` (ignores ; les fragments
     `sdkconfig.defaults*`, `sdkconfig.cdc`, `sdkconfig.verbose` sont suivis), `managed_components/`,
     `.claude/agent-memory-local/`, `tasks/export-session-*` (passations de session, locales).
   - **Fichiers de l'amont** : `AGENTS.md` (ne pas toucher), `.claude/settings.json` (seule la cle `hooks` change, les
     `permissions` de l'amont restent intactes), `envs.cmake` et `build.sh` (le fork ne devrait pas les modifier ; si un jour
     il le fait, une ligne d'include seulement). `CLAUDE.md` est reecrit par le fork (decision de l'utilisateur) : on peut le
     commiter, mais un conflit est attendu a chaque synchro ou l'amont le change, le dire. Tout autre changement d'un fichier
     de l'amont : le lister et demander, car il creera des conflits a la prochaine synchro.
   - **Tout fichier qu'on n'a pas touche dans cette session** : ne pas l'ajouter sans accord ; le lister et demander.
3. Si un nouveau dossier est ajoute : `git check-ignore -v <dossier>/x` (un nom generique comme `build` est ignore par l'amont).
4. Si le lot touche du code firmware (`main/`, `components/`, `sdkconfig*`, `envs.cmake`, `CMakeLists.txt`) : verifier que
   `. ~/esp/esp-idf/export.sh && ./build.sh <env>` passe (binaire `build/<env>/espresense.bin` sous 0x1E0000, soit 1920 KB) et que
   `./test/run.sh` passe, ou dire dans le compte rendu que ce n'est pas fait.
5. Si `graphify-out/` existe, lancer `/graphify --update` avant `git add`.
6. Si des plans (`tasks/plans/*.md`) sont dans le lot : `node .claude/hooks/index_plans.mjs --verifier` (code 1 = regenerer
   l'index ou ajouter le `## Bilan` manquant avant de commiter).

## 2. Controle de secrets : une porte, pas un log

Dans un appel **SEUL**, jamais enchaine au commit, sur les fichiers qui seront ajoutes :

```
git diff HEAD -- <fichiers> | grep -n -i -E "pass(word)?|pwd|secret|token|api[_-]?key|ssid" | sed 's/"[^"]*"/"***"/g'
```

Lire le resultat. Une valeur nouvelle qui ressemble a un secret (mot de passe Wi-Fi ou MQTT, jeton, cle) : s'arreter et demander.
Le code du firmware contient ces mots comme noms de variables : seule une valeur litterale compte. Les secrets vivent dans
`secrets/` (chiffre par git-crypt), jamais dans un fichier suivi en clair.

Puis lancer en PLUS, avant de commiter (lecture seule, leur rapport se lit avant le commit ; un « bloquant » arrete) :
- l'agent `controleur-secrets` sur les fichiers retenus, toujours ;
- l'agent `verificateur-plans` si un plan de `tasks/plans/` est dans le lot.
Plusieurs sessions travaillent dans les memes fichiers : ne commiter que SES passages. Pour un fichier partage (plans,
`tasks/lessons.md`, `CLAUDE.md`), indexer par hunks (`git diff -U0` filtre puis `git apply --cached --unidiff-zero --recount`),
pas par fichier entier, et le dire dans le compte rendu.

## 3. Commit

- `git add` des fichiers retenus, **nommes un par un** : jamais `git add -A` ni `git add .`.
- Message **en francais, sans accents**, titre avec prefixe conventionnel anglais (`feat:`, `fix:`, `docs:`, `chore:`,
  `refactor:`, `test:`, portee optionnelle `fix(ui):`), corps qui dit le pourquoi.
- **Pas de trailer `Co-Authored-By`** (regle du depot, prioritaire).
- Un seul commit par appel d'outil. Plusieurs commits thematiques : plusieurs appels, en verifiant le resultat de chacun ;
  ne jamais les chainer par `&&`.
- Passer le message par un heredoc **bash** (`git commit -F - <<'EOF' ... EOF`) dans l'outil Bash, ou par une here-string
  `@'...'@` dans l'outil PowerShell : jamais l'une dans l'autre.

## 4. Push : seulement avec l'argument `pousse`

- Sans `pousse`, ne pas pousser ; le rappeler en une ligne a la fin.
- Avant tout push : lancer d'abord l'agent `preparateur-push` (plage complete, secrets, branche, retard d'origin, fichiers de
  l'amont). Verdict « STOP » : ne pas pousser, dire pourquoi. Verdict « on peut pousser » : pousser avec la commande qu'il donne
  (`git push origin <sha>:master`, sha relu). Hors `/commite`, meme regle : `preparateur-push` avant tout push demande.
- La cible est toujours `origin` (le fork), jamais `upstream`. Jamais `--force`, ni `-f`, ni un refspec `+`.

## 5. Compte rendu

Hash et titre du ou des commits, fichiers inclus, fichiers laisses de cote et pourquoi, etat du push.
