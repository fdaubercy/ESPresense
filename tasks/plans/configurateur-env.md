---
chantier: configurateur-env
titre: Configurateur d'environnement (port 8620)
objectif: Créer ou modifier un .cenv dans une page à champs, listes, cases et volets, sans éditer le fichier à la main
statut: clos
cree: 2026-12-13
maj: 2026-12-15
famille: outils
parent: annuaire
liens: outil-module
spec: 2026-12-13-squelette-depot-design.md
---
# Configurateur d'environnement (port 8620)

> Pour l'agent qui exécute : skill superpowers:executing-plans ; test d'abord (rouge observé), code, test vert, commit.
> Conception : `docs/superpowers/specs/2026-12-13-squelette-depot-design.md` (§ « Le fichier `.cenv` »).
> Modèle : l'annuaire (`tasks/plans/annuaire.md`, Contexte et A5 ; `outils_espresense/annuaire/`).

## Contexte

But : `python -m outils_espresense.configurateur` sert `http://127.0.0.1:8620/`. La page crée un module (nouveau
`modules/<étage>/<local>/<env>.cenv` tiré du modèle de sa base) ou modifie un module existant, par quatre volets
(Module, Compilation, Réglages, Wi-Fi) ; elle montre le différentiel du fichier avant d'écrire. L'annuaire le lance et
l'arrête depuis sa tuile d'outils à page.

Décisions (détail du canevas, 2026-12-15) :
- **Outil à page séparé, pas un onglet de l'annuaire.** Le canevas disait « page de l'annuaire » ; A5 de l'annuaire a
  depuis bâti le genre « outil à page » pour ce plan (`registre.py`, commentaire de `OUTILS_PAGE`). Premier
  `OutilPage` : processus à part, lancé par `registre.commande_outil`, fiche de présence par `presence.ecrire_fiche`
  sous le nom `NOM` du configurateur, qui doit être égal à `OutilPage.nom` (un banc le lie : A5 a déjà cassé là-dessus).
- **Port 8620**, hors 7000-7995 (Tasmota) et 7810-7819 (WLED) ; absent des outils Tasmota et WLED (grep des
  `_port(...)` et `PORT =` le 2026-12-15) et libre sur ce PC (`netstat -ano`, 2026-12-15).
- **Ce PC seulement** : `acces.Acces(port, local=True)` (Host limité à 127.0.0.1, localhost, [::1]). L'annuaire ne
  donne le lien d'un outil à page qu'à un client de ce PC (`presence.etat_outils`) : pas de jeton à faire suivre.
- **Même garde HTTP que l'annuaire, par import et non par copie.** La classe de requête de `annuaire/serveur.py` est
  sortie en `GestionBase` (en-têtes anti-iframe, corps lu avant le contrôle d'accès, corps refusé vidé par `jette`,
  en-tête `X-Annuaire: 1`, Origin contrôlée) ; l'annuaire et le configurateur en héritent. Corps JSON plafonné à
  16 Ko pour le configurateur (un `.cenv` à 48 réglages dépasse 4 Ko).
- **Validation à la frappe côté serveur.** La page envoie le formulaire à `POST /essai` (délai de 300 ms après la
  dernière frappe) qui rend erreurs par champ et différentiel. Aucune règle portée en JavaScript : une seule source.
- **Listes fermées, prises dans le dépôt** :
  - bases = modèles `modules/base/<base>-base.cenv` (`envs.cmake` n'énumère rien, il teste des préfixes) ;
  - lieux = `LIEUX = ('rdc', 'etage2', 'bureau', 'cave', 'garage', 'jardin')` (CLAUDE.md du dépôt ; seul endroit à
    compléter quand un lieu s'ajoute) ;
  - clés de réglage = déclarations de `main/*.cpp` (`string|pstring|integer|floating|checkbox|dropdown("cle", défaut,
    "Libellé")`, 54 clés le 2026-12-15, dont 7 en majuscules des capteurs I2C ; `std::string("disabled")` écarté en A5) avec leur type et leur libellé ; pas besoin d'un module en ligne ;
  - secrets = noms de `secrets/valeurs.ini` (`charger_valeurs(...).keys()`) ; jamais une valeur dans une réponse.
- **Champs** : `env = <base>-<etage>-<local>` est calculé, jamais saisi ; `local` en `[a-z0-9]+` ; `port` vide ou
  `COM<n>` ; `adresse` n'est pas un champ (rempli par `flash`, `flash.ecrire_adresse`), gardé tel quel. Clé de
  `CLES_SENSIBLES` et clés de `[wifi]` : liste des noms de secrets (`@secret:<nom>`), jamais une saisie. `mqtt_user`
  reste une saisie (un nom de compte n'est pas un secret, spec). `checkbox` -> case (`true`/`false`) ;
  `integer`/`floating` -> nombre ; autres -> texte.
- **Module existant** : étage et local figés (le dossier porte `journal.md` et `sauvegardes/`) ; changer la base
  renomme seulement le `.cenv` dans le même dossier (spec : changer de carte ne renomme que le `.cenv`).
- **Écriture ligne à ligne, jamais `ConfigParser.write`** (il efface les commentaires `;` des `.cenv`). Fonction pure
  texte -> texte, pour que le différentiel montre exactement ce qui sera écrit : valeur remplacée entre `=` et `;`
  (comme `flash.ecrire_adresse`), commentaire gardé, clé nouvelle ajoutée en fin de section, clé retirée supprimée
  (Compilation et Réglages seulement ; en Module et Wi-Fi, une clé absente de la requête est gardée). Pas de reprise
  de `secrets.ecrire_valeur` : une seule section, la ligne entière remplacée, écriture immédiate. Nouveau module :
  texte de départ = le modèle de sa base, commentaires compris. Le texte produit repasse par `lire_cenv` avant
  écriture ; écriture atomique (fichier voisin puis `os.replace`).
- **Différentiel** : `difflib.unified_diff`, de l'ancien fichier (ou du modèle pour un nouveau module) au nouveau.
- **Empreinte** : `GET /cenv` et `POST /essai` rendent le sha256 du fichier de départ ; `POST /ecris` le renvoie et
  reçoit 409 si le fichier a changé entre-temps (édité dans VS Code, écrit par `flash`).
- Secrets en clair : toute valeur qui contient une valeur de `secrets/valeurs.ini` (longueur >= `LONGUEUR_MIN`) est
  refusée sans être répétée. Dépôt verrouillé (`valeurs.ini` illisible) : la page le dit et `POST /ecris` refuse (409).
- Bibliothèque standard seulement ; chaque fichier sous 500 lignes ; la page n'insère jamais de texte par `innerHTML`.
- Commits : pas de `/graphify --update` avant la clôture (leçon du 2026-12-14). Le hook `garde_commit` refuse un
  commit si `graph.json` est plus ancien que ses fichiers : commits de lot avec `SANS_GRAPHIFY=1` (accordé par
  l'utilisateur pour ce plan, réponse « a » du 2026-12-15), graphify et commit de clôture en A4.

Interfaces (noms fixés pour tout le plan) :
- `outils_espresense/configurateur/listes.py` : `LIEUX` ; `modeles(racine: Path) -> list[str]` (bases triées) ;
  `cles_firmware(racine: Path) -> dict[str, dict]` (`{"cle": {"type": str, "libelle": str}}`, première déclaration
  gardée) ; `listes(racine: Path, ini: Path) -> dict` (`{"modeles", "lieux", "cles", "secrets", "modules",
  "verrouille": bool}`, `modules` = `registre.modules(racine)`).
- `outils_espresense/configurateur/formulaire.py` : `valider(d: dict, racine: Path, noms: set, connues: list) ->
  tuple[str, dict, list]` -> `(env, sections, erreurs)` ; `sections = {"module": [(cle, valeur)], "compilation": [...],
  "reglages": [...], "wifi": [...]}` ; `erreurs = [{"champ": "module.local" | "reglages.2" | "wifi.ssid" ...,
  "message": str}]`.
- `outils_espresense/configurateur/ecriture.py` : `rendre(texte: str, sections: dict) -> str` ;
  `differentiel(avant: str, apres: str, de: str, vers: str) -> str` ; `empreinte(texte: str) -> str` ;
  `verifier(texte: str, env: str) -> None` (`lire_cenv` sur une copie temporaire, `ValueError`) ;
  `ecrire(chemin: Path, texte: str, ancien: Path | None) -> None` (dossier créé, atomique, `ancien` supprimé s'il
  diffère de `chemin`).
- Requête de la page (`/essai`, `/ecris`) : `{"origine": env | null, "empreinte": str | null, "module": {"base",
  "etage", "local", "port"}, "compilation": [[nom, valeur]], "reglages": [[cle, valeur]], "wifi": {"ssid", "mdp"}}`
  (listes de paires : une clé en double est une erreur, pas un écrasement silencieux).
- `outils_espresense/configurateur/serveur.py` : `PORT = 8620`, `NOM = "Configurateur d'env"` ; `proposer(d, racine,
  ini) -> dict` (`{"env", "chemin", "diff", "erreurs", "empreinte"}`, `chemin` relatif au dépôt avec `/`) ;
  `cree(port: int, racine: Path, ini: Path) -> ThreadingHTTPServer` ; routes `GET /`, `GET /listes`,
  `GET /cenv?env=` (`{"module", "compilation", "reglages", "wifi", "empreinte"}`), `POST /essai`, `POST /ecris`
  (200, 400 erreurs, 409 empreinte changée, cible déjà existante ou dépôt verrouillé) ; `main(argv) -> int` (`--port`).

Bancs : `python -m unittest discover -s outils_espresense/tests -t .` (132 tests verts avant ce plan). Bancs dans un
dossier temporaire bâti sur les vrais `modules/base/*.cenv` et le vrai `main/` (leçon du 2026-12-14) ; jamais
d'écriture dans `modules/` du dépôt ni de lecture du vrai `secrets/valeurs.ini` (un `valeurs.ini` factice).

Points d'attention (Review Focus) :
1. Valeur avec retour à la ligne, `;` ou plus de 200 caractères ; nom de define hors `[A-Z_][A-Z0-9_]*` : refus nommant
   le champ (une ligne ou un define injecté dans le `.cenv` ou `FORK_DEFS`) (banc A1).
2. Valeur littérale pour une clé de `CLES_SENSIBLES` ou de `[wifi]`, ou valeur contenant un secret connu : refus, et
   la valeur n'apparaît pas dans la réponse (banc A1).
3. `.cenv` modifié à la main entre l'essai et l'écriture : 409, fichier intact (banc A3).
4. Nouveau module sur un env qui existe déjà, ou changement de base vers un env pris : 409, rien écrasé (banc A3).
5. Commentaires du `.cenv` (en ligne et en tête) gardés après une modification ; requête venue d'un autre site : 403
   (bancs A2 et A3).

## A1 : Listes et validation

Produit : `outils_espresense/configurateur/__init__.py` (vide), `listes.py`, `formulaire.py` (voir Interfaces).

- [x] Banc `tests/test_configurateur_listes.py` : `test_modeles_du_depot` (`["esp32", "esp32s3", "esp32s3-cdc"]`) ;
  `test_cles_du_firmware` (sur le vrai `main/` : `room` string, `mqtt_pass` pstring, `auto_update` checkbox,
  `max_dist` floating ; libellé de `auto_update` = `"Automatically update"`) ; `test_noms_sans_valeurs`
  (`valeurs.ini` factice : la sortie JSON de `listes` contient les noms et aucune valeur) ; `test_depot_verrouille`
  (`ini` absent : `secrets == []`, `verrouille` vrai). Rouge, code, vert. - preuve : outils_espresense/tests/test_configurateur_listes.py, rouge (module absent) puis 5 tests OK ; outils_espresense/configurateur/listes.py
- [x] Banc `tests/test_configurateur_formulaire.py` : `test_env_calcule` (`esp32s3` + `rdc` + `salon` ->
  `esp32s3-rdc-salon`) ; `test_refuse_base_lieu_local` (base hors modèles, lieu hors `LIEUX`, local `"Salon"`,
  `"a-b"`) ; `test_refuse_port` (`"/dev/ttyUSB0"`) ; `test_refuse_injection` (valeur `"x\n[wifi]"`, `"a;b"`, 201
  caractères, define `"qr texte"`) ; `test_refuse_cle_inconnue_et_double` ; `test_sensible_exige_secret`
  (`mqtt_pass = "clair"` et `wifi.mdp = "clair"` refusés, `@secret:nom_absent` refusé, `mqtt_user = "espresense"`
  accepté) ; `test_secret_connu_refuse_sans_le_repeter` (valeur connue dans `room` : erreur sur `reglages.0`, la
  valeur absente du message) ; `test_types` (`auto_update = "oui"` et `requery_ms = "x"` refusés) ;
  `test_existant_etage_local_figes`. Rouge, code, vert. - preuve : outils_espresense/tests/test_configurateur_formulaire.py (plus test_forme_refusee), rouge (module absent) puis 10 tests OK ; outils_espresense/configurateur/formulaire.py
- [x] Commit du lot (`feat: listes et validation du configurateur d'env`), selon le choix fait pour graphify. - preuve : commit daf51b5 (SANS_GRAPHIFY=1 ; hook : « 7 fichier(s) examiné(s), 0 trouvaille(s) » ; controleur-secrets : rien à signaler)

## A2 : Écriture du `.cenv`

Consomme : A1 (`sections`).

- [x] Banc `tests/test_configurateur_ecriture.py` : `test_remplace_en_gardant_le_commentaire` (sur le vrai
  `modules/base/esp32s3-base.cenv` : `room` rempli, le commentaire `; nom de la piece...` toujours sur sa ligne,
  en-tête intact) ; `test_ajoute_et_retire` (réglage ajouté en fin de `[reglages]`, define retiré de `[compilation]`,
  `adresse` gardée sans être dans `sections`) ; `test_rien_a_changer` (`rendre` du texte relu = même texte,
  différentiel vide) ; `test_verifier_relit_par_lire_cenv` ; `test_ecrire_nouveau_dossier_et_renommage` (dossier
  `modules/rdc/salon/` créé ; changement de base : nouveau nom, ancien fichier supprimé, `journal.md` voisin intact) ;
  `test_differentiel` (en-têtes `de`/`vers`, ligne `-`/`+` de `room`). Rouge, code, vert. - preuve : outils_espresense/tests/test_configurateur_ecriture.py (plus test_garde_les_fins_de_ligne : copie de travail en CRLF, et test_empreinte), rouge (module absent) puis 8 tests OK ; outils_espresense/configurateur/ecriture.py (fonction `lire` ajoutée : lecture sans traduction des fins de ligne)
- [x] Commit du lot (`feat: ecriture du .cenv par le configurateur`), selon le choix fait pour graphify. - preuve : commit e21ab03 (SANS_GRAPHIFY=1 ; hook : « 4 fichier(s) examiné(s), 0 trouvaille(s) » ; controleur-secrets : rien à signaler)

## A3 : Serveur et page

Consomme : A1, A2 ; `annuaire.acces.Acces`, `GestionBase`, `_Serveur`, `jette`.

- [x] Sortir `GestionBase` de `annuaire/serveur.py` (méthodes `repondre(code, donnees, type_)` et
  `lire_post(acces, taille_max) -> dict | None` : `None` = réponse 400/403/413 déjà envoyée) ; la `Gestion` de
  l'annuaire en hérite. Les 132 tests restent verts, sans retouche des bancs de l'annuaire. - preuve : outils_espresense/annuaire/serveur.py (class GestionBase, lire_post ; Gestion de l'annuaire en hérite) ; test_annuaire_serveur et test_annuaire_module : 30 tests OK sans retouche
- [x] Banc `tests/test_configurateur_serveur.py` (serveur sur un port libre, dépôt temporaire, `valeurs.ini`
  factice) : `test_page_servie_sans_iframe` (`X-Frame-Options: DENY`) ; `test_host_etranger_403` ;
  `test_post_sans_en_tete_403` ; `test_post_origine_etrangere_403` (rien écrit) ; `test_listes` ;
  `test_cenv_existant` (valeurs et empreinte) ; `test_essai_nouveau_module` (différentiel depuis le modèle, rien
  écrit) ; `test_ecris_nouveau_module` (fichier créé, `lire_cenv` le relit) ; `test_ecris_erreurs_400` (rien écrit) ;
  `test_modifie_existant_et_empreinte_changee_409` ; `test_cible_existante_409` ; `test_verrouille_409` ;
  `test_port_pris_code_1` (une ligne, pas de `Traceback`) ; `test_nom_egal_outil_page` (`registre.OUTILS_PAGE`
  contient l'outil `configurateur` de `nom == serveur.NOM`, `port == serveur.PORT`, `module ==
  "outils_espresense.configurateur"`). Rouge, code, vert. - preuve : outils_espresense/tests/test_configurateur_serveur.py, rouge (module absent) puis 16 tests OK (plus test_cenv_modele et test_modifie_existant_et_empreinte_changee_409) ; outils_espresense/configurateur/serveur.py. Écarts : `proposer` rend (réponse, privé) pour ne pas renvoyer le texte à la page ; réponse augmentée de `conflit` et `verrouille` ; `GET /cenv?base=` (modèle d'une base, pour préremplir un nouveau module) ; `listes` rend aussi `sensibles`
- [x] `outils_espresense/configurateur/__main__.py` (appelle `serveur.main`), `page.html` : liste « Nouveau module »
  ou module existant, volets `<details>` Module, Compilation, Réglages, Wi-Fi ; lignes ajoutables et supprimables en
  Compilation et Réglages ; contrôle par type de clé ; erreurs sous leur champ ; différentiel dans un `<pre>` ;
  bouton « Écrire » actif seulement sans erreur et avec un différentiel non vide ; `fetch` avec `X-Annuaire: 1`.
  Banc `test_page_sans_innerHTML`. - preuve : outils_espresense/configurateur/__main__.py, page.html ; test_page_sans_innerHTML OK ; essai Playwright 2026-12-15 (Chrome) : saisie rdc/salon -> env esp32s3-rdc-salon, différentiel de etage, local, room, « Écrire » actif, rien écrit ; local « Salon 2 » -> erreur sous le champ, « Écrire » inactif ; module de la cuisine -> étage et local figés, « Rien à changer. » ; console sans erreur hormis favicon.ico (neutralisé par `<link rel="icon" href="data:,">`)
- [x] Ligne `OutilPage("configurateur", NOM, "Créer ou modifier le .cenv d'un module", "outils_espresense.configurateur",
  8620)` dans `registre.OUTILS_PAGE`. Essai réel : l'annuaire lance l'outil, le lien s'affiche, `GET /listes` répond ;
  `POST /essai` d'un module `rdc/salon` montre le différentiel sans rien écrire (`git status` propre) ; l'annuaire
  l'arrête. - preuve : outils_espresense/annuaire/registre.py (OUTILS_PAGE) ; essai 2026-12-15 (annuaire --local) : /outils « arrete » puis /outil/lance -> « marche http://127.0.0.1:8620/ » ; /listes : 3 modèles, 6 lieux, 55 clés, 6 noms de secrets ; /essai rdc/salon : différentiel aligné sur les commentaires du modèle ; `git status modules/` vide ; /outil/arrete -> « arrete »
- [x] Guide `outils_docs/guides_outils/configurateur.md` (lancement, port, listes, écriture) et sa ligne dans
  `outils_docs/INDEX.md` ; commit du lot (`feat: page du configurateur d'env (port 8620)`), selon le choix fait pour
  graphify. - preuve : outils_docs/guides_outils/configurateur.md ; outils_docs/INDEX.md (ligne « configurateur, port 8620 ») ; guide de l'annuaire à jour (OUTILS_PAGE) ; suite 171 tests OK ; commit du lot ci-dessous

## A4 : Relecture et clôture

- [x] Suite entière verte : `python -m unittest discover -s outils_espresense/tests -t .` (132 + les nouveaux). - preuve : Ran 175 tests, OK (2026-12-15, après les corrections de la relecture) ; après A5 : Ran 181 tests, OK
- [x] Relecture finale du code du configurateur (agent de relecture, contexte vierge), corrections avec leur banc. - preuve : relecture 2026-12-15 (agent Opus, lecture seule, 171 tests relancés) résumée ci-dessous ; bancs test_refuse_caracteres_de_controle, test_define_sans_crochet_ni_barre, test_message_ne_recopie_pas_la_valeur, test_types (5 cas de plus), test_refuse_port (chiffres Unicode), test_ecrire_desactive_a_la_frappe : 20 rouges puis verts ; suite 175 tests OK
  Relecture 2026-12-15 : rien de critique ; pas de contournement d'accès, d'injection de chemin ni de XSS ; secrets,
  empreinte et conflits conformes. Corrigé : sauts de ligne Unicode (`\x0b`, `\x85`, `\u2028`…) acceptés, que
  `splitlines` coupe et pas configparser (le `.cenv` se corrompait à l'édition suivante) -> `isprintable` ; `[`, `]`
  ou `\` dans un define (liste CMake : un `[` non fermé avale le define suivant) ; `dropdown` sans index, `nan`,
  `inf`, `1_000`, chiffres Unicode (valeur et port) ; « Écrire » actif pendant les 300 ms avant le différentiel ;
  message d'erreur qui recopiait la valeur après `@secret:`. Reportés : « Améliorations restantes ».
- [x] `verificateur-plans` sur ce plan ; bilan ; `statut: clos` ; `/graphify --update` puis commit de clôture. - preuve : verificateur-plans 2026-12-15 (voir A5) ; `statut: clos` ; /graphify --update 2026-12-15 : 21 fichiers re-extraits (14 code par AST, 7 documents par un sous-agent, couverture complète), « graph.json ecrit True » (3730 nœuds, 7360 arêtes, 193 communautés nommées ; force=True après contrôle : les 39 nœuds perdus viennent tous des fichiers re-extraits) ; commit de clôture « fix: corrections de la relecture, ameliorations et cloture du plan configurateur-env » (SANS_GRAPHIFY=1 : seule cette case a changé après graphify)

## A5 : Améliorations reportées (demande de l'utilisateur, 2026-12-15)

Rouvert avant la clôture : l'utilisateur demande les trois « Améliorations restantes ».

Produit : `listes.cles_firmware` lit tous les arguments d'une déclaration (`{"type", "libelle", "min", "max",
"options"}` : libellé = dernier argument s'il est une chaîne ; bornes = littéraux entiers de `integer`/`floating` à
cinq arguments ; options = liste `{"...", "..."}` d'un `dropdown`, sinon `None`) ; `formulaire._type` contrôle bornes
et index ; la page montre une liste pour un `dropdown` à options. `GestionBase.lire_post` : `RecursionError` -> 400.
`ecriture.ecrire` : fichier temporaire retiré si `os.replace` échoue ; nouveau fichier retiré si l'ancien ne peut
pas l'être (état d'origine rendu).

- [x] Libellés, bornes et options : bancs `test_declarations_completes` (listes) et `test_bornes_et_index`
  (formulaire) ; rouge, code, vert. - preuve : listes._arguments et cles_firmware (libellé = dernier argument, bornes, options), formulaire._type ; bancs rouges (1 + 6 sous-cas) puis verts ; faux positif `std::string("disabled")` de DHT.cpp écarté (`(?<!std::)`, banc rouge puis vert : 54 clés réelles) ; test_types ajusté (`requery_ms` 30..3600, `batt_gauge` 2 options) ; page : liste « 0 : AXP192, 1 : BQ27220 » vue dans Playwright, libellé de `requery_ms` juste, console sans erreur
- [x] JSON très imbriqué : bancs `test_json_trop_imbrique_400` (configurateur et annuaire) ; rouge, code, vert. - preuve : annuaire/serveur.py (GestionBase.lire_post : `except (ValueError, RecursionError)`) ; 2 bancs en erreur (connexion coupée) puis verts
- [x] Renommage sûr : bancs `test_replace_en_echec_sans_tmp` et `test_ancien_verrouille_rend_l_etat_d_origine`
  (écriture) ; rouge, code, vert. - preuve : configurateur/ecriture.py (ecrire : .tmp retiré si os.replace échoue ; nouveau fichier retiré si l'ancien est verrouillé) ; 2 bancs rouges puis verts
- [x] Suite entière verte, `verificateur-plans`, bilan mis à jour. - preuve : Ran 181 tests, OK (2026-12-15) ; verificateur-plans 2026-12-15 : preuves A1 à A3 vraies, un nom de banc corrigé dans A3, doublon A5 / « Améliorations restantes » levé, index --verifier code 0 ; Bilan ci-dessous

## Améliorations restantes
- [x] [projet] Libellés des `dropdown` faux dans la page (`listes.DECLARATION` prend la 2e option de la liste) ; bornes min et max des `integer(nom, min, max, ...)` non contrôlées (relecture 2026-12-15, affichage seulement). Fait en A5.
- [x] [projet] JSON très imbriqué (`[` x 15000) : `RecursionError` dans `GestionBase.lire_post`, connexion coupée sans réponse ; annuaire et configurateur, client déjà autorisé seulement (relecture 2026-12-15). Fait en A5.
- [x] [projet] Changement de base : si `unlink` de l'ancien `.cenv` échoue (fichier verrouillé sous Windows), deux `.cenv` restent dans le dossier ; un `os.replace` en échec laisse un `.cenv.tmp` (relecture 2026-12-15). Fait en A5.

## Bilan

Ce qui a marché :
- Validation à la frappe côté serveur : une seule source de règles, la page n'affiche que ce que `POST /essai` rend ;
  essai Playwright conforme (erreur sous son champ, différentiel, module existant figé).
- Écriture ligne à ligne relue par `lire_cenv` : commentaires, alignement et CRLF de la copie de travail gardés ;
  « rien à changer » rend le fichier octet pour octet.
- Genre « outil à page » de l'annuaire (A5) réutilisé tel quel : lancement, lien et arrêt par l'annuaire, sans
  retouche ; garde HTTP partagée par `GestionBase`, bancs de l'annuaire verts sans changement.

Ce qui a raté :
- Règle « ni retour à la ligne » écrite pour `\r\n` seulement : `splitlines` coupe sur huit autres caractères que
  configparser garde dans la valeur (vu par la relecture, corrigé avec banc).
- Le comptage des clés du plan (48) ignorait les clés en majuscules des capteurs I2C (55).

Règle retenue (remontée dans `tasks/lessons.md`, 2026-12-15) : un texte relu par `splitlines` et par un autre analyseur
se valide par `isprintable()`, pas par une liste de caractères.

Rouvert avant la clôture pour A5 (les trois améliorations, à la demande de l'utilisateur) :
- Marché : bornes et options lues dans `main/` (le module reçoit un index valide, une valeur hors bornes est
  refusée) ; écriture qui rend l'état d'origine quand l'ancien `.cenv` est verrouillé.
- Raté : `std::string("disabled")` comptait comme réglage depuis A1, vu seulement en contrôlant les libellés vides.

Cases ouvertes : aucune. Les trois « Améliorations restantes » sont faites en A5.

