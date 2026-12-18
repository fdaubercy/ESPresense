---
chantier: fichiers-firmware
titre: Montage de la partition « fichiers » par le firmware
objectif: Monter en LittleFS la partition fichiers des modules qui ont leur table, et afficher son espace libre
statut: clos
cree: 2026-12-17
maj: 2026-12-18
famille: firmware
parent: 
liens: partitions, berry-etude
spec: 2026-12-17-partitions-design.md
---
# Montage de la partition « fichiers » par le firmware

## Contexte

Suite du plan `partitions`. Choix de l'utilisateur du 2026-12-17 : « montage seul ». Le firmware monte la partition et
montre l'espace libre ; il n'y écrit rien d'autre que l'en-tête du système de fichiers au premier démarrage.

- Code à part dans `main/Fichiers.cpp`, avec un appel dans `main.cpp` et un dans `HttpWebServer.cpp` : peu de conflits à
  prévoir aux synchros avec l'amont.
- Sans partition `fichiers`, rien n'est monté et `/json` ne change pas.
- L'espace libre est dans le journal de démarrage (port série) et dans `/json`. Pas d'affichage dans l'interface du
  module : il faudrait régénérer `main/ui_*.h`, source de conflits à chaque synchro.
- Composant `joltwallet/littlefs` (licence MIT), téléchargé par le gestionnaire de composants d'ESP-IDF.

## A1 : Code et compilation

- [x] `main/Fichiers.cpp`, les deux appels, la dépendance dans `main/idf_component.yml`. - preuve : `main/Fichiers.cpp:14`,
  `main/main.cpp:589`, `main/HttpWebServer.cpp:78`, `main/idf_component.yml:7`
- [x] Compilation de `esp32s3-rdc-cuisine` ; taille du binaire comparée à 1 551 440 octets (limite 1920 Ko). - preuve :
  `modules/rdc/cuisine/journal.md`, 2026-12-17 06:21 : 1 580 544 octets, soit 28 Ko de plus

## A2 : Essai sur la cuisine

- [x] Mise à jour par le réseau, `/json` donne `fichiers` avec un total de 12 Mo. - preuve : `modules/rdc/cuisine/journal.md`,
  2026-12-17 06:22 : 12 574 720 octets libres sur 12 582 912
- [x] Réglages inchangés, mémoire libre comparée à celle d'avant. - preuve : sauvegardes `20261217-062122_avant-flash.json` et
  `20261217-062413_manuelle.json`, 31 clés sur 31 ; mémoire libre dans la même plage (journal, 06:22)
- [x] Second démarrage : la partition est remontée, l'espace libre est le même. - preuve : journal, 2026-12-17 06:24 : en-tête
  LittleFS lu sur la carte identique avant et après un démarrage, donc pas de reformatage

## A3 : Clôture

- [x] Guide `outils_docs/guides_outils/partitions.md` mis à jour. - preuve : `outils_docs/guides_outils/partitions.md:11`
- [x] `/graphify --update`, bilan, `controleur-secrets`, commit. - preuve : bilan ci-dessous, commit « feat: le firmware monte la
  partition fichiers »

## Améliorations restantes

- [x] [projet] Le jour où le firmware écrit dans `fichiers` : relire l'espace libre à chaque appel (`main/Fichiers.cpp`, relevé
  une seule fois au montage), et décider si une partition illisible doit encore être formatée sans prévenir. Formatage
  gardé : une partition vierge, au premier démarrage après un flash de table, ne se monte pas autrement. - preuve :
  `main/Fichiers.cpp:34` ; `modules/rdc/cuisine/journal.md`, 2026-12-18 09:46 : `fichiers` toujours dans `/json`, mêmes valeurs
- [x] [projet] Compiler un env `esp32` de base pour vérifier sa taille : les 28 Ko s'ajoutent à toutes les puces. - preuve :
  build du 2026-12-18 (`build/esp32/build.log`, non suivi) : 1 455 680 octets, 26 % libres sous 1920 Ko ;
  `idf.py size-components` : LittleFS 24 064 octets, dont 140 de RAM statique

## Bilan

- **Ce qui a marché** : un fichier à part et deux appels d'une ligne dans le code de l'amont. Lire l'en-tête sur la carte a
  départagé « remontée » et « reformatée », ce que l'espace libre seul ne pouvait pas faire.
- **Ce qui a raté** : le commit de clôture de `partitions` a été refusé, car des fichiers avaient changé après graphify.
- **Règle retenue** (`tasks/lessons.md`) : finir toutes les éditions du lot avant de lancer graphify.
- **Non vérifié** : compilation pour `esp32` (faite le 2026-12-18, voir « Améliorations restantes ») ; formatage d'une partition abîmée
  après usage ; tests hôte de l'amont (`test/run.sh`) non relancés, aucun ne compile les fichiers modifiés.
- **Cases ouvertes** : aucune dans les actions.
