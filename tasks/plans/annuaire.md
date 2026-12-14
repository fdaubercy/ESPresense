---
chantier: annuaire
titre: Annuaire des outils (port 7610)
objectif: Une page locale qui liste, lance et arrête les outils du dépôt, sur le modèle allégé de l'annuaire WLED
statut: actif
cree: 2026-12-13
maj: 2026-12-14
famille: outils
parent: outil-module
liens: configurateur-env, etiquettes-qr, syslog, partitions
spec: 2026-12-13-squelette-depot-design.md
---
# Annuaire des outils (port 7610)

> Pour l'agent qui exécute : skill superpowers:executing-plans ; test d'abord (rouge), code, test vert, commit.
> Conception : `docs/superpowers/specs/2026-12-13-squelette-depot-design.md` (§ « Outil de module », tableau des plans).
> Modèle : `outils_docs/connaissances/REPRISES_DEPOTS_VOISINS.md` § 5 et § 6 (annuaire WLED).

## Contexte

But : `python -m outils_espresense.annuaire` ouvre `http://127.0.0.1:7610/`. Onglet « Outils » : la tuile « Module »
lance les cinq actions de `outils_espresense/module.py` sur un module choisi. Onglet « Plans » : la progression de
tous les plans de `tasks/plans/`.

Décisions (détail du canevas, 2026-12-14) :
- **Un processus, une commande à la fois.** `module.py` est une commande ponctuelle, pas un serveur à page : l'annuaire
  le lance en sous-processus (`sys.executable module.py <env> <action> [--premier|--mdp]`, depuis la racine du dépôt),
  console dans `%LOCALAPPDATA%\outils_espresense\consoles\module.log`, état « en cours » ou code de sortie (code 2 =
  port série occupé, message à part). Un verrou : une seule action à la fois (port série, dossier `build/`). La page
  interroge `GET /etat` chaque seconde : aucune requête HTTP ne reste bloquée pendant un `compile` de 25 min.
- **Confirmation par l'entrée standard, sans toucher à `module.py`.** `regle` affiche son différentiel masqué puis
  demande `Appliquer ? [o/N] ` (`module.py:63-65`) ; `flash --premier` demande de même avant d'effacer. L'annuaire
  garde l'entrée standard du sous-processus ouverte : la page montre la console (le différentiel) et deux boutons
  « Appliquer » et « Annuler » qui écrivent `o` ou `n`. Le différentiel affiché est celui que le même processus
  applique (pas de seconde passe `?dry`). Si la page est fermée, la commande attend ; « Arrêter » la tue.
- **Registre réduit à la tuile qui existe.** `registre.py` liste les modules (`modules/*/*/*.cenv`) et construit la
  ligne de commande : seule porte entre la page et un sous-processus, valeurs prises dans des listes fermées (env
  trouvé, action de `module.ACTIONS`, case `--premier` pour `flash` et `--mdp` pour `regle`), jamais de texte libre.
  Le genre « outil à page » (port, fiche de présence par PID et heure de création, `annuaire_presence.py` de WLED)
  viendra avec le premier outil qui a sa page (plan `configurateur-env`).
- **Accès : ce PC sans jeton, le réseau local avec jeton** (choix de l'utilisateur, 2026-12-14 : « les 2 »). Écoute
  sur `0.0.0.0:7610` (`--local` : `127.0.0.1` seulement), adresse exclusive (`SO_EXCLUSIVEADDRUSE`,
  `WLED/outils_wled/commun/serveur.py:17-33`). Client de ce PC : Host limité à `127.0.0.1|localhost|[::1]:<port>`
  (DNS rebinding, `acces_web.py:119-124`). Autre appareil : jeton tiré à chaque démarrage (`secrets.token_urlsafe`),
  donné par `?jeton=` puis posé en cookie `HttpOnly; SameSite=Strict` et retiré de l'adresse par une redirection 303
  (`acces_web.py:357-383`), comparé par `hmac.compare_digest` ; 403 sinon. Les liens réseau (avec jeton) s'affichent
  dans le terminal et sur la page vue depuis ce PC, jamais dans un journal ni un fichier du dépôt. POST : en-tête
  `X-Annuaire: 1` et Origin absente, locale, ou celle de l'hôte visé par un client à jeton (`acces_web.py:385-397`) ;
  corps JSON plafonné à 4 Ko (`serveur.py:47-59`). Pare-feu Windows : règle entrante sur 7610, réseau privé seulement
  (Windows la propose au premier lancement).
- **Second lancement** : bind refusé, `GET /etat` répond `"annuaire": "espresense"` -> ouvre la page, code 0 ; port tenu
  par un autre programme -> message, code 1, sans trace Python.
- **Plans** : `plans.mjs` importe `lignes()` de `.claude/hooks/index_plans.mjs` (même tri) et `prochaines()` de
  `.claude/mods/suivi-plan/hooks/parseur-plan.mjs`, et écrit du JSON ; `plans.py` le lance avec `node`. Importer
  `index_plans.mjs` n'écrit rien (son `main` ne tourne que lancé directement, `:106`).
- **Port 7610** : dans la plage 7000-7995 de Tasmota (§ 5) mais attribué à aucun outil Tasmota
  (`grep -rhoE "_port\([^)]*\)" Tasmota/outils_docs/scripts_python/outils_pc/annuaire_registre.py`) ; présent seulement
  dans une maquette WLED non réalisée (`WLED/outils_docs/annuaire_wled/maquettes_annuaire_wled.html:114`). Choix de
  la conception gardé. Le faux module des bancs prend un port libre (`faux_module.py:78`, port 0).
- Données hors dépôt sous `%LOCALAPPDATA%\outils_espresense` (déjà celui de `idf.py`), déplaçable par
  `OUTILS_ESPRESENSE_DOSSIER` pour les bancs. Bibliothèque standard seulement. Chaque fichier sous 500 lignes.
- La page n'insère jamais de texte par `innerHTML` (titres et étapes des plans, console : `textContent`).

Bancs : `python -m unittest discover -s outils_espresense/tests -t .` (49 tests verts avant ce plan). Aucun vrai
`compile`, `flash` ni accès à un vrai module dans un banc.

Points d'attention (Review Focus) :
1. Port 7610 tenu par un autre programme : code 1 et une phrase, pas de trace Python (banc A1).
2. Requête venue d'un autre site (Host étranger, Origin étrangère, en-tête `X-Annuaire` absent) ou d'un autre appareil
   sans jeton, ou avec un jeton faux : 403, rien lancé ; le jeton ne reste pas dans l'adresse (banc A1).
3. Page fermée pendant une confirmation, ou `compile` à arrêter : « Arrêter » tue tout l'arbre (PowerShell, `idf.py`,
   `esptool`), pas seulement `module.py` (`taskkill /T /F`, banc A1).
4. Invite de `module.py` changée un jour : la page ne montrerait plus les boutons ; un banc lie le marqueur de
   l'annuaire à l'invite réelle de `module.demander` (banc A2).
5. Étape de plan contenant `<script>` : affichée en texte (banc A3 : `innerHTML` absent de `page.html`).

## A1 : Noyau (registre, lanceur, serveur, accès local)

Produit :
- `outils_espresense/annuaire/registre.py` : `modules(racine: Path) -> list[dict]` (`{"env", "etage", "local"}`, trié,
  `modules/*/*/*.cenv` seulement : les modèles de `modules/base/` sont exclus par la profondeur) ;
  `commande(racine: Path, env: str, action: str, option: bool) -> list[str]` (`ValueError` qui nomme le champ refusé) ;
  `OPTIONS = {"flash": "--premier", "regle": "--mdp"}`.
- `outils_espresense/annuaire/lanceur.py` : `class Occupe(Exception)` ; `class Lanceur(dossier: Path)` avec
  `lance(cmd: list[str]) -> None` (`Occupe` si une commande tourne ; console tronquée à chaque lancement ;
  `PYTHONUNBUFFERED=1`, `PYTHONIOENCODING=utf-8`, `CREATE_NO_WINDOW`, `cwd` = racine du dépôt),
  `repond(oui: bool) -> None` (`ValueError` si rien ne tourne), `arrete() -> None` (`taskkill /T /F /PID`, attend la
  fin 5 s au plus), `etat() -> dict` (`{"commande", "en_cours", "code", "console", "attend"}`, console = 64 derniers
  Ko, `attend` = la console finit par `MARQUEUR = "[o/N] "`).
- `outils_espresense/annuaire/acces.py` : `est_local(adresse) -> bool` ; `class Acces(port: int, local: bool)` avec
  `jeton: str`, `liens_reseau() -> list[str]`, `controle(handler) -> bool` (False : 403 ou 303 déjà envoyés),
  `origine_autorisee(handler) -> bool` (port de `acces_web.py:111-124`, `:234-241`, `:280-297`, `:357-397`, sans jeton
  commun ni barre).
- `outils_espresense/annuaire/serveur.py` : `PORT = 7610` ; `cree(port: int, lanceur: Lanceur, acces: Acces) ->
  ThreadingHTTPServer` (adresse exclusive) ; routes `GET /`, `GET /modules`, `GET /etat` (`{"annuaire": "espresense", ...}`),
  `POST /lance` (`{"env", "action", "option"}` -> 200, 400 paramètre refusé, 409 occupé), `POST /repond`
  (`{"oui": bool}`), `POST /arrete` ; `main(argv: list | None = None) -> int` (`--port`, `--local`, `--sans-navigateur`).
- `outils_espresense/annuaire/__main__.py` (appelle `serveur.main`), `outils_espresense/annuaire/page.html` (onglets,
  tuiles, `fetch` avec `X-Annuaire: 1`).

- [x] Banc `tests/test_annuaire_registre.py` : `test_modules_exclut_les_modeles` (dossier temporaire avec
  `modules/rdc/cuisine/esp32s3-rdc-cuisine.cenv` et `modules/base/esp32s3-base.cenv` -> un seul env) ;
  `test_commande_regle_mdp` (la commande finit par `[env, "regle", "--mdp"]`) ; `test_refuse_env_inconnu`,
  `test_refuse_action_inconnue`, `test_refuse_option_sur_compile`, `test_refuse_texte_libre` (`"x & del"`) ->
  `ValueError`. Rouge, code, vert. - preuve : outils_espresense/tests/test_annuaire_registre.py, rouge (module absent) puis 9 tests OK ; outils_espresense/annuaire/registre.py
- [x] Banc `tests/test_annuaire_lanceur.py` (commandes factices `python -c`) : `test_console_et_code` ;
  `test_une_seule_commande` (`Occupe`) ; `test_reponse_par_entree_standard` (`attend` vrai, `repond(True)`, la
  console montre `o` reçu, code 0) ; `test_arrete_tout_l_arbre` (un petit-enfant qui dort : mort après `arrete()`).
  Rouge, code, vert. - preuve : outils_espresense/tests/test_annuaire_lanceur.py, 6 tests OK avec `-W error::ResourceWarning` (code ecrit avant le premier lancement du banc : rouge non observe) ; outils_espresense/annuaire/lanceur.py
- [x] Banc `tests/test_annuaire_serveur.py` (serveur sur un port libre, `Lanceur` dans un dossier temporaire) :
  `test_page_servie` ; `test_host_etranger_403` ; `test_post_sans_en_tete_403` ; `test_post_origine_etrangere_403` ;
  `test_lance_parametre_refuse_400` ; `test_lance_occupe_409` ; avec `est_local` remplacé par un client distant :
  `test_distant_sans_jeton_403`, `test_distant_jeton_faux_403`, `test_distant_jeton_pose_cookie_303` (`Location`
  sans le jeton, `Set-Cookie` `HttpOnly` et `SameSite=Strict`), `test_distant_cookie_ouvre`,
  `test_distant_post_origine_de_son_hote` ; `test_second_lancement_ouvre_la_page` (`main` code 0,
  `webbrowser.open` appelé) ; `test_port_pris_par_un_autre_code_1` (socket nu sur le port : code 1, une ligne, pas de
  `Traceback`). Rouge, code, vert. - preuve : outils_espresense/tests/test_annuaire_serveur.py, rouge (modules absents) puis 17 tests OK ; outils_espresense/annuaire/acces.py, serveur.py
- [x] Page d'accueil : onglets « Outils » et « Plans », squelette de la tuile « Module ». Essai : lancer l'annuaire,
  `curl` de `/`, `/etat`, `/modules`, et un second lancement qui sort en code 0. - preuve : outils_espresense/annuaire/page.html ; essai 2026-12-14 (`--local`) : GET / 200, /modules = [esp32s3-rdc-cuisine], /etat annuaire=espresense, Host etranger 403, POST sans en-tete 403, second lancement « Annuaire deja lance », code 0
- [x] Guide `outils_docs/guides_outils/annuaire.md` (lancement, port, accès, données) et sa ligne dans
  `outils_docs/INDEX.md`. - preuve : outils_docs/guides_outils/annuaire.md ; outils_docs/INDEX.md (ligne « annuaire, port 7610 »)
- [ ] Commit `feat: noyau de l'annuaire des outils (port 7610)` (avec la leçon déjà présente dans `tasks/lessons.md`) ;
  la sortie montre la ligne du hook pre-commit.

## A2 : Outil de module

Consomme : A1 (`registre.modules`, `registre.commande`, `Lanceur`, routes `/lance`, `/repond`, `/arrete`, `/etat`).

- [x] Banc `tests/test_annuaire_module.py` : `test_marqueur_egal_invite_de_module` (`module.demander` avec `input`
  remplacé : l'invite finit par `lanceur.MARQUEUR`) ; `test_regle_par_le_lanceur` (vrai `module.py` dans un
  sous-processus dont `DEPOT` et `INI` pointent un dossier temporaire bâti sur `modules/base/esp32s3-base.cenv`,
  adresse = `faux_module` : la console montre le différentiel avant tout POST sans `?dry` ; « Annuler » -> aucun POST
  d'écriture ; nouveau lancement et « Appliquer » -> `POST /json/template` sans `?dry` reçu). Rouge, code, vert. - preuve : outils_espresense/tests/test_annuaire_module.py (test_marqueur_egal_invite_de_module, test_annuler_puis_appliquer), 2 tests OK ; vert du premier coup, le lanceur d'A1 suffisait (rouge non observe)
- [x] Tuile « Module » : liste des modules, cinq boutons dans l'ordre d'un premier déploiement, case « effacer et
  flasher par câble (module neuf) » pour `flash` et « envoyer aussi les mots de passe » pour `regle`, console
  défilante, boutons « Appliquer » et « Annuler » visibles quand `attend`, « Arrêter » quand `en_cours`, message à part
  pour le code 2 (port série occupé). - preuve : outils_espresense/annuaire/page.html (cases premier et mdp, boutons appliquer, annuler, arreter, message du code 2) ; suite 108 tests OK
- [x] Essai réel sans écriture : `regle` sur `esp32s3-rdc-cuisine` depuis la page ; différentiel (ou « rien a
  changer ») affiché, réponse « Annuler » ; ligne consignée dans `modules/rdc/cuisine/journal.md`. - preuve : essai 2026-12-14 par les requetes de la page (curl /lance, /etat, /repond ; pas de clic au navigateur) : `regle` -> « rien a changer » (module conforme, pas d'invite) ; `regle --mdp` -> console « mqtt_user : envoye (valeur masquee) » puis l'invite, `attend` vrai, reponse Annuler, code 0, aucune sauvegarde avant-reglage ; modules/rdc/cuisine/journal.md, lignes « regle | rien a changer » et « regle | annule »
- [ ] Commit `feat: tuile Module et page Plans de l'annuaire` (un seul commit pour A2 et A3 : `page.html` et `serveur.py` portent les deux).

## A3 : Progression des plans

Produit : `outils_espresense/annuaire/plans.mjs` (argument : dossier des plans ; sortie JSON : liste de `{"nom",
"titre", "statut", "famille", "global", "fait", "total", "prochaines": [{"action", "texte"}]}` dans l'ordre de
`lignes()`, trois prochaines étapes) ; `outils_espresense/annuaire/plans.py` : `plans(depot: Path) -> list[dict]`
(`RuntimeError("node introuvable ...")` sans Node) ; route `GET /plans`.

- [x] Banc `tests/test_annuaire_plans.py` : `test_memes_chiffres_que_readme` (pour chaque plan non clos du dépôt,
  `tasks/README.md` contient `<global> % (<fait>/<total>)` sur la ligne du plan) ; `test_prochaines_dans_l_ordre`
  (plan temporaire) ; `test_page_sans_innerHTML`. Ignorés avec raison si `node` manque. Rouge, code, vert. - preuve : outils_espresense/tests/test_annuaire_plans.py, rouge (plans absent) puis 3 tests OK ; outils_espresense/annuaire/plans.mjs, plans.py
- [x] Onglet « Plans » : une ligne par plan (statut, famille, barre et pourcentage, étapes faites sur le total, trois
  prochaines étapes), plans actifs d'abord, clos repliés. Essai : `curl /plans` comparé à `tasks/README.md`. - preuve : page.html (chargePlans, details des clos) ; essai 2026-12-14 : /plans et tasks/README.md donnent les memes chiffres pour les 7 plans ouverts (annuaire 21 % (5/16), les 6 en pause)
- [ ] Commit : celui d'A2 (`feat: tuile Module et page Plans de l'annuaire`).

## A4 : Bancs et relecture

- [ ] Suite entière verte : `python -m unittest discover -s outils_espresense/tests -t .` (49 + les nouveaux).
- [ ] Relecture finale du code de l'annuaire (agent de relecture, contexte vierge), corrections commitées.
- [ ] `verificateur-plans` sur ce plan ; bilan, `statut: clos`.

## Améliorations restantes
- [ ] [projet] Tâche VS Code `runOn: folderOpen` qui lance l'annuaire (pas de `.vscode/` dans le dépôt aujourd'hui ; souhait connu côté Tasmota).
- [ ] [projet] Pendant `compile` (25 min), montrer la fin de `build/<env>/build_outil.log` : `module.py` n'écrit rien avant la fin.
- [ ] [projet] Genre « outil à page » du registre (port, présence par PID et heure de création, lancement et arrêt) avec le premier outil qui a sa page (`configurateur-env`).
- [ ] [projet] Job Object Windows (les commandes meurent avec l'annuaire) ; aujourd'hui l'annuaire arrête sa commande en cours à sa fermeture normale seulement.
