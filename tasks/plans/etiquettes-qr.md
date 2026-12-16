---
chantier: etiquettes-qr
titre: Étiquettes QR des modules (port 8630)
objectif: Imprimer pour chaque module une étiquette QR lisible (env, pièce, IP, MAC, version) sans toucher au firmware
statut: clos
cree: 2026-12-13
maj: 2026-12-15
famille: outils
parent: annuaire
liens: configurateur-env
spec: 2026-12-13-squelette-depot-design.md
---
# Étiquettes QR des modules (port 8630)

> Pour l'agent qui exécute : skill superpowers:executing-plans ; test d'abord (rouge observé), code, test vert, commit.
> Modèle : le configurateur (`tasks/plans/configurateur-env.md`, Contexte ; `outils_espresense/configurateur/`).
> Reprise : outil d'étiquettes du fork Tasmota (`../Tasmota/outils_docs/guides_outils/etiquettes_qr.md`).

## Contexte

But : `python -m outils_espresense.etiquettes` sert `http://127.0.0.1:8630/`. On choisit un module, la page montre le
texte du QR, le QR et son verdict de lisibilité à la taille demandée, puis imprime l'étiquette à 100 %. L'annuaire le
lance depuis sa tuile d'outils à page. Rien n'est écrit dans le dépôt.

Décisions (2026-12-15) :
- **Pas de firmware** (choix de l'utilisateur, 2026-12-15 : « étiquette seule »). Le canevas prévoyait un define
  `QR_TEXTE` et une page de l'UI : abandonnés. Toucher `ui/` oblige à commiter les en-têtes `main/ui_*.h` régénérés,
  que l'amont a changés dans 37 commits (conflit à chaque synchro), et un define écrit dans un `.cenv` public ne peut
  porter ni IP ni MAC.
- **Origine de chaque ligne du QR** (texte seul, aucun lien : le téléphone le lit sans réseau) :
  - `Module` : nom de l'env (`.cenv`) ;
  - `Pièce` : `room` de `GET /json` du module ; repli sur `room` de `[reglages]` du `.cenv` ;
  - `IP` : `adresse` du `.cenv`, résolue en mémoire dans `secrets/valeurs.ini` (`secrets.resoudre`) ;
  - `MAC` : table ARP du PC (`arp -a <ip>`), lue juste après une réponse du module. Le firmware ne donne pas sa MAC en
    HTTP (`serializeInfo`, `main/HttpWebServer.cpp:68` : `room`, `board`, `ver`, `firm`) ; elle n'est que dans la
    découverte MQTT (`main/mqtt.cpp:236`), et le broker demande un « oui » par action. La ligne ARP retenue est celle
    qui commence par l'IP exacte : une IP hors du sous-réseau n'a pas de ligne, donc pas de MAC inventée (celle du
    routeur). Sortie de `arp` en cp850 : décodée `errors='replace'`, analysée par une regex de MAC, jamais par ses
    en-têtes français ;
  - `Version` : `ver` de `GET /json`, présent seulement si le binaire a `-DFW_VERSION` (`envs.cmake:20`, CI de l'amont).
    Les builds du fork ne le passent pas (`flash.py:122`) : la ligne est omise et la page le dit.
  Une ligne sans valeur est omise ; chaque manque est expliqué dans la page (`manque`), jamais inventé.
- **Taille par défaut 25 mm.** Texte type (5 lignes, 115 octets) : version 7, 45 modules ; 0,377 mm à 20 mm (trop
  dense), 0,472 mm à 25 mm (lisible). Calcul fait le 2026-12-15 avec le verdict de Tasmota.
- **Reprise de Tasmota, par copie** : `etiquettes_qr_verdict.py` (capacités ISO/IEC 18004 mode octet, seuils 0,45 et
  0,40 mm calés sur un essai réel, marge de 4 modules) avec ses bancs ; `qr-code-styling.min.js` 1.9.2 (MIT, sha256
  `429de523c7563fc0647e618f5a8ea567d5a16412a13ef5d6a082b4502f5a54f9`) avec sa licence, copié depuis l'objet git
  (`git -C ../Tasmota show HEAD:outils_docs/etiquettes_qr/lib/qr-code-styling.min.js`, jamais la copie de travail :
  autocrlf). Aucun CDN.
- **Règle d'encodage** (LISEZMOI de Tasmota) : la bibliothèque n'écrit pas d'UTF-8. La page lui donne
  `String.fromCharCode(...new TextEncoder().encode(texte))` avec `qrOptions: {mode: "Byte", errorCorrectionLevel: "M"}`,
  sinon le dessin ne correspond plus aux octets comptés par le verdict. Le texte vient toujours d'un JSON.
- **Marge** : la taille imprimée comprend la marge blanche de 4 modules de chaque côté (`verdict.MARGE`) ; le code
  dessiné mesure `taille × modules / (modules + 8)`, centré dans un carré blanc de la taille.
- **Outil à page, ce PC seulement** : `OutilPage` (comme le configurateur), `Acces(port, local=True)`, garde HTTP
  `GestionBase` importée de l'annuaire. IP et MAC sont des données de la maison : jamais servies au réseau, jamais
  écrites dans un fichier, un journal ou une preuve de ce plan.
- **Port 8630** : hors 7000-7995 (Tasmota) et 7810-7819 (WLED), libre sur ce PC (`netstat -ano`, 2026-12-15).
- Bibliothèque standard seulement ; fichiers sous 500 lignes ; la page n'insère jamais de texte par `innerHTML`.
- Commits : un seul `/graphify --update`, à la clôture (A4). Commits de lot avec `SANS_GRAPHIFY=1` (accord de
  l'utilisateur pour ce plan, 2026-12-15). Plan validé le 2026-12-15, exécution dans la session.

Écarté (YAGNI) : style et image au centre, gabarit, planche A4, suivi des impressions, fiche en ligne, nom sous le code.

Interfaces (noms fixés pour tout le plan) :
- `outils_espresense/etiquettes/verdict.py` : `CAPACITE`, `MARGE = 4`, `SEUIL_LISIBLE = 0.45`, `SEUIL_LIMITE = 0.40` ;
  `version(octets: int, niveau: str) -> int | None` ; `verdict(octets: int, taille_mm: float, niveau: str = 'M') ->
  dict` (`{"octets", "version", "modules", "module_mm", "niveau"}`, niveau `lisible | limite | trop_dense | trop_long`).
  Seul écart avec Tasmota : `verdict` prend des octets (la page les compte par `TextEncoder`), `correction` retirée.
- `outils_espresense/commun/module_http.py` : `lire_info(adresse: str) -> dict` = `_requete(adresse, '/json')`.
- `outils_espresense/etiquettes/contenu.py` : `mac_arp(sortie: str, ip: str) -> str | None` (`AA:BB:CC:DD:EE:FF`) ;
  `lire_arp(ip: str) -> str` (`subprocess.run(['arp', '-a', ip], capture_output=True, timeout=5)`, `''` sur erreur) ;
  `etiquette(cenv: Cenv, secrets: dict | None, lire_json=lire_info, arp=lire_arp) -> dict` -> `{"env", "lignes":
  [[libelle, valeur]], "texte", "manque": [str]}` ; `texte` = lignes jointes par `\n`, format `<libellé> : <valeur>` ;
  `secrets` à `None` = dépôt verrouillé.
- `outils_espresense/etiquettes/serveur.py` : `PORT = 8630`, `NOM = "Etiquettes QR"` ; `cree(port: int, racine: Path,
  ini: Path, lire_json=lire_info, arp=lire_arp) -> _Serveur` ; routes `GET /` (page), `GET /qr.js`, `GET /modules`
  (`registre.modules(racine)`), `GET /etiquette?env=` (`etiquette(...)`, 404 env inconnu), `GET /verdict?octets=&mm=`
  (entier 1-3000, taille 10-100 mm, sinon 400) ; `main(argv) -> int` (`--port`).
- `registre.OUTILS_PAGE` : `OutilPage('etiquettes', 'Etiquettes QR', "Imprimer l'etiquette QR d'un module",
  'outils_espresense.etiquettes', 8630)`.

Bancs : `python -m unittest discover -s outils_espresense/tests -t .` (181 tests verts avant ce plan). Dossier
temporaire bâti sur les vrais `modules/base/*.cenv`, `valeurs.ini` factice, faux module (`tests/faux_module.py`) qui
rend le `/json` réel (`room`, `board`, `firm`, sans `ver`), sortie `arp` injectée (127.0.0.1 n'a pas de ligne ARP).

Points d'attention (Review Focus) :
1. Module injoignable ou `429` : étiquette partielle (pièce du `.cenv`, ni MAC ni version) et raison dans `manque` (A2).
2. IP absente de la table ARP, ou présente seulement comme sous-chaîne d'une autre (`192.168.100.2` contre
   `192.168.100.20`) : pas de MAC (A2).
3. `ver` absent du `/json` : ligne Version omise, raison dans `manque` (A2).
4. Aucun fichier écrit sous le dépôt pendant une requête ; aucune IP ni MAC dans la sortie du serveur (A3).
5. Requête venue d'un autre site ou Host du réseau : 403 (A3).

## A1 : Verdict et bibliothèque repris de Tasmota

Produit : `outils_espresense/etiquettes/__init__.py` (vide), `verdict.py`, `lib/qr-code-styling.min.js`,
`lib/LICENSE-qr-code-styling.txt`, `lib/LISEZMOI.md` (provenance, sha256, règle d'encodage).

- [x] Banc `tests/test_etiquettes_verdict.py` : bancs de `test_etiquettes_qr_verdict.py` de Tasmota portés sur
  `verdict(octets, ...)` ; `test_texte_type` (115 octets : `trop_dense` à 20 mm, `lisible` à 25 mm, version 7) ;
  `test_lib_intacte` (sha256 du `.js` lu en octets avec `\r\n` -> `\n` = empreinte ci-dessus). Rouge, code, vert. - preuve : outils_espresense/tests/test_etiquettes_verdict.py, rouge (module absent) puis 4 tests OK ; outils_espresense/etiquettes/verdict.py
- [x] Commit `feat: verdict et bibliotheque QR repris de Tasmota`. - preuve : commit 04c2b0d

## A2 : Contenu de l'étiquette

Produit : `contenu.py`, `module_http.lire_info` (voir Interfaces).

- [x] Banc `tests/test_etiquettes_contenu.py` : `test_mac_arp` (sortie Windows réelle avec tirets -> `AA:BB:...` ;
  `192.168.100.2` absent mais `192.168.100.20` présent -> `None` ; « Aucune entrée ARP trouvée. » -> `None`) ;
  `test_complet` (faux `/json` avec `ver`, ARP injecté : 5 lignes dans l'ordre Module, Pièce, IP, MAC, Version,
  `manque == []`) ; `test_sans_version` (`/json` réel sans `ver`) ; `test_injoignable` (`lire_json` lève
  `ModuleInjoignable` : Module, Pièce du `.cenv`, IP ; ARP jamais appelé) ; `test_sans_adresse` (`adresse =` vide) ;
  `test_verrouille` (`secrets=None` : pas d'IP, raison dans `manque`). Rouge, code, vert. - preuve : outils_espresense/tests/test_etiquettes_contenu.py, rouge (module absent) puis 10 tests OK (dont test_piece_du_module, test_occupe, test_secret_absent) ; outils_espresense/etiquettes/contenu.py ; lire_arp essayé sur ce PC (sortie lue, rien affiché)
- [x] Commit `feat: contenu des etiquettes QR (module, ARP)`. - preuve : commit 22e676b

## A3 : Serveur, page et tuile de l'annuaire

Produit : `serveur.py`, `__main__.py`, `page.html`, entrée de `registre.OUTILS_PAGE`.

- [x] Banc `tests/test_etiquettes_serveur.py` : `test_modules` ; `test_etiquette` (faux module, ARP injecté) ;
  `test_env_inconnu` (404) ; `test_verdict_bornes` (`octets=0`, `mm=5`, `mm=abc` -> 400) ; `test_qr_js` (type
  JavaScript, même sha256) ; `test_autre_origine` et `test_host_reseau` (403) ; `test_rien_ecrit` (arbre du dossier
  temporaire identique avant et après les requêtes) ; `test_nom_lie` (`OUTILS_PAGE` `etiquettes` = `NOM`, `PORT`,
  module). Rouge, code, vert. - preuve : outils_espresense/tests/test_etiquettes_serveur.py, rouge (module absent) puis 12 tests OK ; outils_espresense/etiquettes/serveur.py ; suite complete 207 tests OK
- [x] Page : liste des modules, taille (10-100 mm, défaut 25), lignes et `manque`, QR dessiné (règle d'encodage et
  marge du Contexte), verdict à chaque changement de taille (`/verdict`, délai 300 ms), bouton Imprimer
  (`@media print` : l'étiquette seule à sa taille en mm et une règle de 50 mm, consigne « imprimer à 100 % »). Essai
  par `playwright-cli` depuis le scratchpad sur un faux module : QR rendu, aperçu d'impression. - preuve : outils_espresense/etiquettes/page.html ; essai playwright-cli du 2026-12-15 : verdict « Lisible : carré de 0,472 mm (version 7, 45 modules, 115 octets) », SVG de 45 colonnes, cadre de 25 mm, console sans erreur, aperçu d'impression = étiquette seule et règle de 50 mm
- [x] Commit `feat: page des etiquettes QR (port 8630)`. - preuve : commit f9eed47

## A4 : Essai réel, nettoyage et clôture

- [x] Essai sur le module de la cuisine : étiquette imprimée à 25 mm, règle à 50 mm, lue au téléphone (à vous) ;
  résultat dans `modules/rdc/cuisine/journal.md`, sans IP ni MAC. - preuve : dernière ligne de modules/rdc/cuisine/journal.md (règle juste et code lu, confirmé par l'utilisateur le 2026-12-15)
- [x] Nettoyage du canevas : lignes `; QR_TEXTE` des `.cenv` (`modules/base/*.cenv`, `esp32s3-rdc-cuisine.cenv`) et
  spec (lignes 116 et 194) alignées sur la décision du 2026-12-15. - preuve : grep QR_TEXTE vide dans modules/ et docs/ ; docs/superpowers/specs/2026-12-13-squelette-depot-design.md:193 ; suite 207 tests OK
- [x] Guide `outils_docs/guides_outils/etiquettes.md`, ligne dans `outils_docs/INDEX.md`, renvoi dans
  `outils_docs/guides_outils/annuaire.md`. - preuve : outils_docs/guides_outils/etiquettes.md ; ligne « Imprimer l'étiquette QR » de outils_docs/INDEX.md ; outils_docs/guides_outils/annuaire.md:24-25
- [x] Relecture finale (agent Opus) et corrections ; suite complète verte. - preuve : relecture de 6adcda8..f9eed47 (0 critique, 2 importants) ; suite 210 tests OK (2026-12-15) ; corrections, bancs rouges puis verts :
  - dépôt verrouillé : `valeurs.ini` chiffré est binaire, `charger_valeurs` le rend en `KeyError` (`test_secrets.py::test_depot_verrouille` ; vaut aussi pour le configurateur) ;
  - module lent puis changement de module : la page affichait l'étiquette de l'autre (essai playwright-cli : cuisine affichée avec salon choisi, puis salon après correction) ;
  - MAC à zéros ou à `ff` ignorée (`test_mac_arp`) ; `/json` inattendu et pièce inconnue expliqués (`test_reponse_inattendue`, `test_sans_piece`).
- [x] Annuaire : la console d'un outil arrêté débordait de sa tuile (vu par l'utilisateur). - preuve : outils_espresense/annuaire/page.html, `pre.aide` ; mesure playwright-cli : contenu de 547 px dans une tuile de 286 px avant, 286 px après
- [x] `/graphify --update`, `controleur-secrets`, commit de clôture, bilan. - preuve : commit de clôture (graphify-out/ et bilan dans le même commit)

## A5 : Version publiée par les builds du fork

Demande de l'utilisateur du 2026-12-15 (amélioration restante reprise). Version = `git describe --tags --always`, dans
`commande_build` (compile, flash par URL et par câble). Vérifié avant : une version active `checkForUpdates`
(`main/Updater.cpp:67`), mais `auto_update` vaut `false` par défaut (`main/defaults.h:130`) et dans tous les `.cenv`.

- [x] `-DFW_VERSION` dans `commande_build` ; `flash` échoue si la version relue n'est pas celle du binaire. - preuve : `test_idf.py::test_version_publiee`, `test_flash.py::TestVersionRelue`, rouges puis verts ; suite 213 tests OK (2026-12-15)
- [x] Build réel de la cuisine : la version est dans le binaire, sous la taille de la partition. - preuve : build du 2026-12-15, 1551440 octets sur 1966080, `ESPresense/v5.0.1-38-g942330c` dans espresense.bin
- [x] Flash par URL de la cuisine : version relue, ligne Version dans l'étiquette. - preuve : modules/rdc/cuisine/journal.md (2026-12-15) ; étiquette de 5 lignes, 116 octets, 0,472 mm à 25 mm, lisible
- [x] Faux échec de `flash` vu à ce premier essai : l'outil attend la version du binaire jusqu'à 120 s. - preuve : `test_flash.py::test_ancien_firmware_repond_encore`, `test_module_perdu` ; suite 215 tests OK

## Améliorations restantes
Aucune : la version des builds du fork est faite en A5.

## Bilan

Ce qui a marché :
- Verdict, seuils et bibliothèque repris de Tasmota : la taille par défaut (25 mm), calculée avant tout code, s'est
  lue au premier essai réel.
- MAC prise dans la table ARP du PC : aucun changement de firmware, aucun fichier de l'amont touché.
- Genre « outil à page » de l'annuaire réutilisé pour la deuxième fois sans retouche du serveur.

Ce qui a raté :
- Banc « dépôt verrouillé » vert pour une mauvaise raison : texte au lieu d'un fichier binaire (vu par la relecture).
- Course entre deux modules dans la page : risque d'imprimer la mauvaise étiquette (vu par la relecture).
- Une vraie IP de la maison écrite en exemple dans ce plan, retirée avant le commit (vue par `controleur-secrets`).
- Deux étapes faites laissées décochées, relevées par l'utilisateur.

Règles retenues : remontées dans `tasks/lessons.md` (2026-12-15).

Rouvert avant la clôture pour A5 (version des builds, à la demande de l'utilisateur) :
- Marché : `flash` prouve la mise à jour par la version relue.
- Raté : premier flash annoncé en échec à tort, l'ancien firmware répondant encore pendant le téléchargement.

Cases ouvertes : aucune.
