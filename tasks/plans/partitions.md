---
chantier: partitions
titre: Table de partitions par module (port 8650)
objectif: Régler dans une page la table de partitions d'un module et la flasher par câble sans perdre ses réglages
statut: clos
cree: 2026-12-13
maj: 2026-12-17
famille: outils
parent: annuaire
liens: berry-etude, outil-module
spec: 2026-12-17-partitions-design.md
---
# Table de partitions par module (port 8650)

> Pour l'agent qui exécute : skill superpowers:executing-plans, dans la session ; test d'abord (rouge observé), code,
> vert, commit. Modèle de page et de serveur : `outils_espresense/etiquettes/` et `configurateur/`.

## Contexte

Conception approuvée par l'utilisateur le 2026-12-17 (lire la spec), essai par câble sur la cuisine compris.

Règles communes :
- `main/`, `partitions_singleapp.csv`, `sdkconfig.defaults` et `build.sh` ne changent pas. Sans `partitions.csv`, la
  commande de build est identique à celle d'aujourd'hui.
- Bibliothèque standard seulement ; fichiers sous 500 lignes ; la page n'insère jamais de texte par `innerHTML`.
- Les règles de la table sont dans `commun/partitions.py` seulement ; la page affiche ce que renvoie le serveur.
- Pas de commit sans accord avant l'essai sur la carte : le garde de commit réserve `SANS_GRAPHIFY=1` à un accord de l'utilisateur
  donné sur le moment. Commit du code avec cet accord, sinon après `/graphify --update`.
- IP d'exemple en 192.168.100.x ; aucune MAC ni nom d'usine dans le plan, les bancs ou le journal.

Interfaces (noms fixés) :
- `outils_espresense/commun/partitions.py` :
  - `Partition(nom, type, sous_type, debut, taille)` (dataclass gelée, tailles en octets) ;
  - `lire_csv(texte) -> list[Partition]` et `texte_csv(table) -> str` ; `fin(table) -> int` ;
  - `composer(amont, flash_mo, app_ko, ajouts) -> list[Partition]`, `ajouts = [{"nom", "sous_type", "taille_ko"}]`, la
    dernière prend le reste ; `ValueError` avec un message lisible ;
  - `decomposer(amont, table) -> dict` (`{"flash_mo", "app_ko", "ajouts"}`), `ValueError` si la table n'est pas de
    cette forme ;
  - `table_module(dossier, amont_csv) -> list[Partition] | None` (None : pas de `partitions.csv`).
- `outils_espresense/commun/idf.py` : `commande_build(env, base, defs, flash_mo=0)`, `commande_module(cenv) -> tuple`
  (écrit le fragment, appelée par `compiler` et `flasher_cable`), `amont()`, `table_de(cenv)`.
- `outils_espresense/commun/flash.py` : `taille_flash_reelle(port) -> int` (octets), `places_sur_la_carte(port, fichier) -> dict`,
  `verifier_flash(cenv, effacer) -> None`.
- `outils_espresense/partitions/serveur.py` : `PORT = 8650`, `NOM = 'Partitions'`, `cree(port, racine)`, `main(argv)`.

À surveiller (chaque ligne a son banc dans l'action citée) :
- `partitions.csv` retouché à la main et incohérent : refus clair avant le build (A1).
- `partitions.csv` supprimé après un build en 16 Mo : le build suivant revient à 4 Mo (A2).
- Taille de flash illisible ou plus petite que la table : rien n'est écrit sur la carte (A2).
- Fichier changé entre le diff et l'écriture : refus (A3).
- Réponse lente du module précédent après un changement de choix : ignorée (A3, numéro de tour).

## A1 : Règles de la table

- [x] Banc `tests/test_partitions.py` rouge : table de l'amont relue et réécrite à l'identique ; `composer(amont, 4, 1920,
  [])` rend la table de l'amont ; 16 Mo avec `fichiers` : 0x400000, 12 288 Ko, fin 0x1000000, `spiffs` inchangé ;
  1984 Ko : `spiffs` inchangé ; 2048 Ko : `eeprom` en 0x410000, `spiffs` en 0x411000 ; refus : 1856 Ko, pas hors de
  64 Ko, flash de 32 Mo, 16 Mo sans ajout, ajout en 4 Mo sans place, nom en double ou invalide, sous-type inconnu ;
  `decomposer` inverse de `composer` ; table incohérente refusée par `table_module`. - preuve : import en échec le 2026-12-17, puis `outils_espresense/tests/test_partitions.py`
- [x] Code de `commun/partitions.py`, bancs verts. - preuve : 13 bancs verts (2026-12-17), `outils_espresense/commun/partitions.py`
- [x] Table de 16 Mo acceptée par `gen_esp32part.py --flash-size 16MB`. - preuve : applications de 1920 et de 2048 Ko, `fichiers` relue à 0x400000 (12M) et à 0x420000 (12160K)

## A2 : Build et flash par câble

- [x] Bancs rouges. `test_idf.py` : sans table, commande inchangée ; `flash_mo=16` : `sdkconfig-16Mo` et fragment en
  dernier ; fragment écrit avec des `/` ; binaire comparé à `app0` de la table. `test_flash.py` : « Detected flash size:
  16MB » lu ; « Unknown », absence de ligne ou 4 Mo pour une table de 16 Mo refusés sans appel à `idf_py`.
  `test_module.py` : `--cable` appelle `flasher_cable(effacer=False)` après une sauvegarde ; `--cable --premier` refusé. - preuve : 5 erreurs attendues le 2026-12-17, `commande_module` absente
- [x] Code de `idf.py`, `flash.py`, `module.py`, bancs verts. `--cable` reste en ligne de commande (l'annuaire n'a
  qu'une option par action). - preuve : 58 bancs verts (idf, flash, module, partitions, regle)
- [x] `idf.py reconfigure` réel sur la cuisine, sans table, avec la table de 16 Mo, puis sans : `flash_args` porte
  `--flash_size` 4MB, 16MB, puis 4MB. - preuve : sortie du 2026-12-17, `sdkconfig-16Mo` désigne `modules/rdc/cuisine/partitions.csv`
- [x] Compilation complète de la cuisine avec la table de 16 Mo, binaire sous `app0`. - preuve : `modules/rdc/cuisine/journal.md`, 2026-12-17, 1551440 octets ; un premier essai a échoué à 00:48 sur une lecture de fichier par `kconfgen` (« Bad file descriptor », lu dans `build_outil.log`, écrasé depuis par la relance qui a réussi)

## A3 : Page et annuaire

- [x] Bancs `tests/test_partitions_serveur.py` rouges : `/modules`, `/table?env=` ; `POST /essai` (table, diff, alertes,
  bornes, empreinte) ; `POST /ecris` crée, modifie, puis supprime le fichier quand la table redevient celle de l'amont ;
  empreinte périmée 409 ; requête mal typée 400 ; alerte quand `spiffs` bouge ; minimum relevé par le binaire compilé ;
  en-têtes anti-iframe, hôte et origine étrangers refusés. - preuve : module `outils_espresense.partitions` absent (2026-12-17)
- [x] `partitions/serveur.py`, `page.html`, `__main__.py`, tuile dans `annuaire/registre.py`, bancs verts. - preuve : 66 bancs verts (partitions, serveur, annuaire)
- [x] Page vue dans un navigateur sur un dépôt temporaire : curseurs, ajout, diff, écriture, retour à l'amont, clair et
  sombre. - preuve : session playwright-cli du 2026-12-17, aucune erreur de console, pas de débordement à 390 px
- [x] Guide `outils_docs/guides_outils/partitions.md`, lignes de `INDEX.md`, `module.md` et `materiel/README.md`. - preuve : `outils_docs/guides_outils/partitions.md`, `outils_docs/INDEX.md`

## A4 : Essai sur la cuisine

- [x] Relecture du code par un agent neuf avant de toucher à la carte, corrections. - preuve : rapport du 2026-12-17 ; `--cable` lit la table de la carte et refuse si `spiffs` est ailleurs (`commun/flash.py`, `verifier_flash`), formulaire figé pendant les lectures ; 279 bancs verts
- [x] Autres sessions prévenues, carte sur COM9, `sauvegarde` de départ. - preuve : `modules/rdc/cuisine/sauvegardes/20261217-010749_manuelle.json` ; MAC de la carte égale à celle de la cuisine (comparée sans affichage)
- [x] Table de 16 Mo écrite par la page, `flash --cable`, réglages égaux à la sauvegarde de départ. - preuve : `modules/rdc/cuisine/journal.md`, 2026-12-17 01:21 et 01:24 : 31 clés sur 31, sauf la version
- [x] Table relue sur la carte (`esptool read_flash 0x8000 0xC00`) : `fichiers` à 0x400000, 12 Mo. - preuve : `modules/rdc/cuisine/journal.md`, 2026-12-17 01:24
- [x] Publication MQTT reprise (avec votre oui pour écouter le broker), puis mise à jour par le réseau réussie. - preuve : `modules/rdc/cuisine/journal.md`, 2026-12-17 01:26 (MQTT) et 01:28 (démarrage sur `app1`)

## A5 : Clôture

- [x] Commit du code (après l'essai ou avant, selon l'accord de l'utilisateur). - preuve : `6542dc9`, avant l'essai et sans graphify, avec le « oui » de l'utilisateur du 2026-12-17 (la version du firmware devait changer)
- [x] Agent `verificateur-plans`, leçons dans `tasks/lessons.md`. - preuve : rapport du 2026-12-17, corrections reportées ici ; quatre leçons du 2026-12-17
- [x] `/graphify --update`, bilan, `statut: clos`, agent `controleur-secrets`, commit de clôture. - preuve : bilan ci-dessous, commit « docs: cloture du plan partitions »

## Améliorations restantes

- [x] [conversation] `.claude/agents/` ne nommait que `build/<env>/sdkconfig` : `sdkconfig*` partout, un module qui a sa
  table utilise `sdkconfig-<n>Mo`. - preuve : `diagnostic-synchro-fork.md:69`, `analyste-journaux-build.md:49`, et la
  règle « ne jamais lire en brut » des cinq agents, qui avait le même trou
- [x] [conversation] Monter `fichiers` dans le firmware : plan `fichiers-firmware` (choix de l'utilisateur du
  2026-12-17 : montage seul en LittleFS, espace libre affiché, rien d'écrit dedans). - preuve : plan `fichiers-firmware`, clos

## Bilan

- **Ce qui a marché** : lire ESP-IDF avant de décider. La taille de flash vient du chargeur, donc aucune mise à jour par le
  réseau n'est à bloquer. La relecture par un agent neuf avant l'essai a trouvé deux défauts que les bancs ne voyaient pas.
- **Ce qui a raté** : la première version de la page promettait de garder les réglages sans connaître la table de la carte.
  Une compilation a échoué sur une erreur de lecture passagère.
- **Règle retenue** (`tasks/lessons.md`) : une promesse sur l'état d'une carte se vérifie en lisant la carte.
- **Preuves non conservées** : les sorties des bancs, d'ESP-IDF et du navigateur datent de la conversation du 2026-12-17 ;
  les bancs se relancent par `python -m unittest discover -s outils_espresense/tests -t .`.
- **Non vérifié** : carte en USB natif (`-cdc`), où chaque lecture d'esptool redémarre la carte ; retour réel d'une carte de
  16 Mo à la table de l'amont ; refus d'un binaire trop grand par `esp_https_ota` (lu dans le code seulement).
- **Cases ouvertes** : aucune dans les actions.
