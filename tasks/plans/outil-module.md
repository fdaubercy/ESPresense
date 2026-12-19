---
chantier: outil-module
titre: Outil de module (sauvegarde, compilation, flash, Wi-Fi, réglages)
objectif: Déployer et régler un module depuis son seul fichier .cenv par une commande python outils_espresense/module.py
statut: clos
cree: 2026-12-13
maj: 2026-12-19
famille: outils
parent: socle-depot
liens: module-cuisine, annuaire, configurateur-env
spec: 2026-12-13-squelette-depot-design.md
---
# Outil de module

> Pour l'agent qui exécute : skill superpowers:executing-plans ou subagent-driven-development ; test d'abord (rouge),
> code, test vert, commit. Conception : `docs/superpowers/specs/2026-12-13-squelette-depot-design.md`, section
> « Outil de module ».

## Contexte

But : `python outils_espresense/module.py <env> <action>` avec les actions `sauvegarde`, `compile`, `flash`, `wifi`,
`regle`. Prérequis : plan `socle-depot` A1 à A4 (build Windows connu, `secrets/valeurs.ini`, `fork_envs.cmake`,
`.cenv` de base).

Architecture : un dossier `outils_espresense/commun/` de petits modules purs (testés sans carte), et `module.py` qui
les enchaîne. Python de l'environnement ESP-IDF (`~/.espressif/python_env/idf5.4_py3.12_env`, qui a `pyserial` et
`esptool`) ; bibliothèque standard sinon, pas de dépendance ajoutée. Bancs `unittest` dans `outils_espresense/tests/`,
lancés par `python -m unittest discover outils_espresense/tests`. Chaque fichier sous 500 lignes.

Faits du firmware sur lesquels l'outil repose (vérifiés le 2026-12-13) :
- `GET /wifi/<main|extras|hardware>` rend `{"values":{...},"defaults":{...}}` (`main/Settings.cpp:276-278`) ;
  les mots de passe reviennent masqués `***###***` (`main/Settings.cpp:25`).
- `POST /wifi/<endpoint>` n'écrit que les clés envoyées (`main/Settings.cpp:326`).
- `POST /json/template?dry` rend `{restart, changes:[{key, from, to}]}` sans écrire ; sans `?dry`, écrit et
  redémarre si quelque chose change (`main/HttpWebServer.cpp:104-106`, `:531`). Les réglages mot de passe en sont
  exclus (`main/Settings.cpp:208`).
- Réglage `update` : URL lue au démarrage suivant (`main/Updater.cpp:219`, `:183`) ; `http://` accepté
  (`sdkconfig.defaults:53`).
- Improv série : trames testées par `test/test_native_improv/test_serial_improv_packets.cpp` (en-tête `IMPROV`,
  version 1, type, longueur, somme de contrôle).

Points d'attention (Review Focus) :
1. Un `@secret:` absent de `secrets/valeurs.ini` : arrêt avant tout envoi, message qui nomme le secret sans valeur.
2. Une valeur secrète présente en clair dans une réponse du module (SSID, broker) : jamais écrite dans une sauvegarde
   ni dans `journal.md`.
3. Module injoignable (IP changée, hors réseau) : `sauvegarde` et `regle` échouent proprement en 5 s, sans rien écrire.
4. Port série tenu par un autre programme (moniteur, autre outil) : message clair, pas de trace Python.
5. Nom d'env incohérent avec `[module]` (`esp32s3-rdc-cuisine` mais `base = esp32`) : refus à la lecture du `.cenv`.

## A1 : Lecture du `.cenv` (`commun/cenv.py`)

Produit : `@dataclass Cenv(env: str, chemin: Path, base: str, port: str, etage: str, local: str, adresse: str,
compilation: dict[str, str], reglages: dict[str, str], wifi: dict[str, str])` ;
`lire_cenv(chemin: Path) -> Cenv` ; `trouver_cenv(env: str, racine: Path) -> Path` (cherche
`modules/*/*/<env>.cenv`, `FileNotFoundError` sinon).

- [x] Banc `tests/test_cenv.py` : `test_lit_modele_esp32s3` (lit `modules/base/esp32s3-base.cenv`, `base ==
  "esp32s3"`, `reglages["auto_update"] == "false"`) ; `test_refuse_base_incoherente` (`esp32s3-rdc-cuisine` avec
  `base = esp32` -> `ValueError` qui cite les deux) ; `test_refuse_section_manquante` (`[module]` absente ->
  `ValueError`) ; `test_trouve_par_env` (dossier temporaire `modules/rdc/cuisine/esp32s3-rdc-cuisine.cenv`). - preuve : outils_espresense/tests/test_cenv.py, 5 tests OK
- [x] Rouge, puis `configparser` (commentaires `;`), règle : `env` commence par `base + "-"` (ou égale `base` pour
  les fichiers de `modules/base/`), puis vert. - preuve : outils_espresense/commun/cenv.py (lire_cenv, trouver_cenv) ; test_cenv 5/5 OK
- [x] Commit `feat: lecture des fichiers .cenv des modules`. - preuve : commit « feat: lecture des fichiers .cenv des modules » (branche outil-module)

## A2 : Secrets et masquage (`commun/secrets.py`)

Consomme : `Cenv`. Produit : `charger_valeurs(chemin: Path) -> dict[str, str]` (section `[valeurs]`) ;
`resoudre(valeurs: dict[str, str], secrets: dict[str, str]) -> dict[str, str]` ; `masquer(etat: dict, secrets:
dict[str, str], cles_sensibles: frozenset[str]) -> dict` ; constantes `CLES_SENSIBLES = frozenset({"wifi-ssid",
"mqtt_host", "mqtt_pass", "wifi-password", "ap-password"})` et `CLES_MOT_DE_PASSE = frozenset({"mqtt_user",
"mqtt_pass", "wifi-password", "ap-password"})` (réglages `pstring` du firmware, `main/main.cpp:186,201-202` : masqués
`***###***` en lecture, exclus des modèles, envoyés à part par `POST /wifi/main`).

- [x] Banc `tests/test_secrets.py` : `test_resout_reference` (`{"mqtt_pass": "@secret:mqtt_pass"}` -> la valeur) ;
  `test_secret_absent` (`KeyError` dont le message contient `mqtt_pass` et pas la valeur d'un autre secret) ;
  `test_masque_valeur_connue` (une valeur égale à un secret, sous une clé quelconque, devient `@secret:<nom>`) ;
  `test_masque_cle_sensible_inconnue` (`wifi-ssid` sans secret correspondant -> `@secret:?`) ;
  `test_masque_garde_valeur_masquee` (`***###***` reste tel quel) ;
  `test_masque_recursif` (dictionnaires imbriqués `{"values": {...}}`). - preuve : outils_espresense/tests/test_secrets.py, 10 tests OK
- [x] Rouge, code, vert, commit `feat: resolution et masquage des secrets des modules`. - preuve : outils_espresense/commun/secrets.py ; commit « feat: resolution et masquage des secrets des modules »

## A3 : Dialogue HTTP avec le module (`commun/module_http.py`)

Produit : `lire_reglages(adresse: str) -> dict[str, dict]` (clés `main`, `extras`, `hardware` -> leurs `values`) ;
`lire_modele(adresse: str) -> dict` ; `essayer_modele(adresse: str, reglages: dict) -> list[dict]` (les `changes`) ;
`appliquer_modele(adresse: str, reglages: dict) -> bool` (vrai si redémarrage) ; `ecrire(adresse: str, page: str,
cles: dict[str, str]) -> None` ; `ModuleInjoignable(Exception)`. `urllib.request`, délai 5 s.

- [x] Banc `tests/test_module_http.py` avec un faux module (`http.server` sur un port libre, réponses du firmware
  recopiées des faits du Contexte) : `test_lit_trois_pages` ; `test_essai_ne_fait_que_dry` (le faux module voit
  `?dry`) ; `test_ecrit_seulement_les_cles` (corps POST = les clés données, en `x-www-form-urlencoded`) ;
  `test_injoignable` (port fermé -> `ModuleInjoignable` en moins de 6 s). - preuve : outils_espresense/tests/test_module_http.py + faux_module.py, 6 tests OK
- [x] Rouge, code, vert, commit `feat: dialogue HTTP avec un module ESPresense`. - preuve : outils_espresense/commun/module_http.py ; commit « feat: dialogue HTTP avec un module ESPresense »

## A4 : Compilation (`commun/idf.py`)

Produit : `IDF_EXPORT = Path(r"C:\esp\v5.4.4\esp-idf\export.ps1")` ; `commande_build(env: str, base: str,
fork_defs: list[str]) -> list[str]` (pure, reproduit `build.sh` : cible d'après le préfixe de `base`, `sdkconfig.cdc`
si `-cdc`, `sdkconfig.verbose` si `-verbose`, `-B build/<env>`, `-DFW_ENV=<env>` : le nom de l'env du module, d'où
`FIRMWARE="<env>"`, `-DFORK_DEFS=<a;b>` si non vide) ; `environnement_idf() -> dict[str, str]` (lance PowerShell :
`export.ps1` puis vide l'environnement, mis en cache dans `%LOCALAPPDATA%\outils_espresense\idf_env.json`, invalidé
si `export.ps1` change) ; `compiler(cenv: Cenv) -> Path` (rend `build/<env>/espresense.bin`, `RuntimeError` si la
taille dépasse `0x1E0000`).

- [x] Banc `tests/test_idf.py` : `test_cible_s3` (`base="esp32s3"` -> `IDF_TARGET=esp32s3`, pas de `sdkconfig.cdc`) ;
  `test_cible_cdc` (`esp32s3-cdc` -> `sdkconfig.defaults;sdkconfig.cdc`) ; `test_fork_defs`
  (`["QR_TEXTE=\"x\""]` présent une fois) ; `test_sans_fork_defs` (aucun `-DFORK_DEFS`) ; `test_fw_env_est_le_module`. - preuve : outils_espresense/tests/test_idf.py, 11 tests OK (dont test_sans_msys)
- [x] Rouge, code, vert ; essai réel : `compiler()` sur `modules/base/esp32s3-base.cenv` sort un binaire. - preuve : essai reel 2026-12-14 : compiler(esp32s3) -> build/esp32s3/espresense.bin 1 551 264 octets (0x17aba0), lance depuis Git Bash
- [x] Commit `feat: compilation d'un module depuis son .cenv`. - preuve : commit « feat: compilation d'un module depuis son .cenv »

## A5 : Sauvegarde (`commun/sauvegarde.py` et action `sauvegarde`)

Consomme : A2, A3. Produit : `nom_sauvegarde(origine: str, quand: datetime) -> str`
(`AAAAMMJJ-HHMMSS_<origine>.json`, origines `manuelle|avant-flash|avant-reglage`) ; `sauvegarder(cenv, origine) ->
Path` (écrit `{"reglages": lire_reglages(...), "modele": lire_modele(...)}` passé par `masquer`) ;
`purger(dossier: Path, maintenant: datetime) -> list[Path]` (garde 5 automatiques, supprime au-delà de 90 jours,
jamais une `manuelle`).

- [x] Banc `tests/test_sauvegarde.py` : `test_nom` ; `test_aucun_secret_ecrit` (faux module qui renvoie le SSID et le
  broker en clair -> fichier sans ces valeurs, avec `@secret:`) ; `test_purge_garde_manuelles` ; `test_purge_garde_5`. - preuve : outils_espresense/tests/test_sauvegarde.py, 4 tests OK
- [x] Rouge, code, vert, commit `feat: sauvegarde des reglages d'un module`. - preuve : outils_espresense/commun/sauvegarde.py ; commit « feat: sauvegarde des reglages d'un module »

## A6 : Flash par câble et par URL (action `flash`)

Produit : `flasher_cable(cenv, binaire: Path, effacer: bool) -> str` (esptool `erase-flash` si `effacer`, puis
`idf.py -B build/<env> -p <port> flash` ; lit le journal série 20 s avec DTR et RTS bas, rend l'IP trouvée et
l'écrit dans `[module] adresse`) ; `flasher_url(cenv, binaire: Path, port_http: int = 8266) -> None` (sert
`binaire` par `http.server` sur toutes les interfaces le temps d'un seul GET, écrit `update=http://<ip du
PC>:<port>/<env>.bin` sur la page qui porte `update`, redémarre le module, attend son retour 120 s au plus, relit la
version). `--premier` sur la ligne de commande = câble + effacement ; sinon URL. Sauvegarde `avant-flash` d'abord
si le module répond.

- [x] Banc `tests/test_flash.py` : `test_url_annoncee` (l'URL écrite contient l'IP du PC et le nom du binaire) ;
  `test_serveur_rend_le_binaire_puis_s_arrete` ; `test_ip_extraite_du_journal` (ligne de journal de démarrage
  recopiée d'un vrai `serial.log` au premier essai). - preuve : outils_espresense/tests/test_flash.py, 4 tests OK (ligne d'IP prise de main/main.cpp:293-294, a remplacer par un vrai journal au premier flash)
- [x] Règle de pare-feu Windows entrante sur 8266, réseau privé, documentée dans `outils_docs/guides_outils/module.md`. - preuve : outils_docs/guides_outils/module.md § Pieges (commande New-NetFirewallRule, a lancer par l'utilisateur en administrateur)
- [x] Rouge, code, vert, commit `feat: flash d'un module par cable ou par URL`. - preuve : outils_espresense/commun/flash.py ; commit « feat: flash d'un module par cable ou par URL »

## A7 : Wi-Fi par Improv (`commun/improv.py` et action `wifi`)

Produit : `trame_wifi(ssid: str, mdp: str) -> bytes` (RPC `Command_Wifi`) ; `lire_reponse(octets: bytes) -> dict` ;
`envoyer_wifi(port: str, ssid: str, mdp: str, delai: float = 30) -> str` (rend l'URL ou l'IP renvoyée par le module).

- [x] Banc `tests/test_improv.py` : `test_entete_et_somme` (mêmes règles que `test/test_native_improv` : en-tête
  `IMPROV`, version 1, somme de contrôle sur tout le paquet) ; `test_trame_wifi_longueurs` ; `test_lit_etat_provisionne`
  (trame `BuildStateResponse(0x04)` recopiée du banc C++). - preuve : outils_espresense/tests/test_improv.py, 5 tests OK
- [x] Port occupé -> message « COM9 est tenu par un autre programme », code 2. - preuve : essai reel 2026-12-14, COM9 tenu par un 2e processus : « COM9 est tenu par un autre programme » ; code 2 dans module.py main()
- [x] Rouge, code, vert, commit `feat: reglage du Wi-Fi d'un module par Improv`. - preuve : outils_espresense/commun/improv.py ; commit « feat: reglage du Wi-Fi d'un module par Improv »

## A8 : Réglages (action `regle`) et ligne de commande

Produit : `module.py` (`argparse` : `env`, `action`, `--premier`, `--oui` pour ne pas demander de confirmation) ;
`journaliser(cenv, action: str, resultat: str)` (une ligne datée dans `modules/<étage>/<local>/journal.md`, passée par
`masquer`).

- [x] Banc `tests/test_regle.py` : `test_dry_puis_ecrit` (faux module : un `?dry`, affichage du diff, puis un POST réel
  seulement après confirmation) ; `test_mots_de_passe_a_part` (`mqtt_user` et `mqtt_pass` jamais dans le modèle,
  envoyés seuls par `ecrire(..., "main", ...)`) ; `test_rien_a_faire` (diff vide -> aucun POST) ; `test_journal_sans_secret`. - preuve : outils_espresense/tests/test_regle.py, 4 tests OK
- [x] Rouge, code, vert ; `python -m unittest discover outils_espresense/tests` tout vert. - preuve : `python -m unittest discover -s outils_espresense/tests -t .` : Ran 49 tests, OK
- [x] `outils_docs/guides_outils/module.md` (créé) : les cinq actions, l'ordre d'un premier déploiement, les pièges. - preuve : outils_docs/guides_outils/module.md (relu ecriture-naturelle)
- [x] Commit `feat: outil de module en ligne de commande`. - preuve : commit « feat: outil de module en ligne de commande »

## Améliorations restantes

- [x] [projet] Page de l'outil dans l'annuaire (plan `annuaire`). - preuve : tuile « Module » de `outils_espresense/annuaire/page.html` (plan `annuaire`, A2) ; flash par câble sans effacement ajouté le 2026-12-19 (`outils_espresense/annuaire/registre.py:12`, `outils_espresense/tests/test_annuaire_registre.py`, 43 bancs de l'annuaire verts)

## Vérification

Bancs verts ; un déploiement complet de la cuisine (plan `module-cuisine`) est l'essai réel.

## Bilan

- Ce qui a marché : TDD tâche par tâche (52 bancs), compilation réelle par l'outil (1 551 264 octets, identique au build
  manuel), port occupé essayé sur COM9, relecture finale par un relecteur neuf avant la fusion.
- Ce qui a raté : le faux module acceptait ce que le firmware refuse (valeur vide renvoyée, types non vérifiés) ; 49
  bancs verts cachaient deux pannes certaines (`flash` par URL, `regle`), trouvées par la relecture et corrigées
  (commit 5913cdb).
- Règle retenue : un faux d'appareil reproduit les refus du vrai et un banc part d'un vrai fichier du dépôt
  (`tasks/lessons.md`, 2026-12-14).
- Cases ouvertes : « Page de l'outil dans l'annuaire » reportée au plan `annuaire` (action A2, tuile « Module ») ; dix
  défauts mineurs de la relecture notés sans correction (exceptions non journalisées, port 8266 déjà pris, écriture de
  `valeurs.ini` non atomique, etc.), à reprendre au premier déploiement (plan `module-cuisine`).
