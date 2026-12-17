# Table de partitions par module : conception

Plan : `tasks/plans/partitions.md`. Taille : un petit outil (une page, un module Python, quelques lignes dans l'outil de
module).

## But

Donner à un module une table de partitions plus grande que celle de l'amont, réglée par une page à curseurs, pour
disposer de la flash au-delà de 4 Mo le jour où un usage se présente.

Décisions de l'utilisateur (2026-12-17) :
- pas d'usage précis : être prêt ;
- reprendre la page à curseurs de Tasmota (modèle B, `Tasmota/outils_docs/scripts_python/outils_pc/build_page_memoire.py`) ;
- essai par câble sur le module de la cuisine (carte de 16 Mo, COM9).

## Ce qui ne change pas

- `main/` et les fichiers de l'amont (`partitions_singleapp.csv`, `sdkconfig.defaults`, `build.sh`).
- Un module sans table à lui : même commande de build qu'aujourd'hui.

Hors périmètre : monter la nouvelle partition dans le firmware, construire une image de fichiers, Berry.

## Faits relevés

| Fait | Où | Conséquence |
|---|---|---|
| Le firmware ne monte que la partition nommée `spiffs`, et la formate si le montage échoue | `main/Settings.cpp:379-382` | la déplacer ou la redimensionner perd les réglages, Wi-Fi compris |
| Une mise à jour par le réseau n'écrit que l'application | `main/Updater.cpp`, `main/EspOta.cpp` | une nouvelle table demande un câble |
| `module.py flash` par câble efface toujours la flash (`--premier`) | `outils_espresense/module.py` | il manque un flash par câble sans effacement ; `flasher_cable(effacer=False)` existe déjà |
| Un `app0` de 0x1D0000 désigne un ancien Tasmota dans la télémétrie | `main/main.cpp:9` | jamais moins de 1920 Ko par application |
| ESP-IDF garde le `sdkconfig` du build précédent | `-DSDKCONFIG=build/<env>/sdkconfig` | un `sdkconfig` par taille de flash, sinon la nouvelle taille est ignorée sans erreur |
| ESP-IDF refuse une table qui se chevauche ou dépasse la flash déclarée | `gen_esp32part.py:231`, `:333` | pas de second contrôle à écrire pour le build |
| Au démarrage, la taille de flash vient de l'en-tête du chargeur, que seul le câble écrit ; celui de l'application est ignoré tant que `SPI_FLASH_SIZE_OVERRIDE` reste désactivé | `bootloader_init.c:37`, `cpu_start.c:823` | une mise à jour par le réseau reste sûre avec une table pas encore flashée : pas de blocage |
| Une flash déclarée plus grande que la vraie arrête le démarrage (assertion) | `esp_flash_spi_init.c:409`, `startup_funcs.c:95` | contrôle de la taille réelle obligatoire avant un flash par câble |
| Au-delà de 16 Mo, ESP-IDF exige un adressage 32 bits | `esp_flash_spi_init.c:418` | 32 Mo non proposé |
| esptool avertit seulement quand la flash déclarée dépasse la flash réelle | `esptool/cmds.py:560` | l'outil lit la taille réelle avant d'écrire |

## Où vit la table

Un fichier `modules/<étage>/<local>/partitions.csv`, à côté du `.cenv`. Présent, il est utilisé ; absent, la table de
l'amont s'applique. La taille de flash est la fin de la table : 4, 8 ou 16 Mo.

La clé `flash = 16Mo` de la première proposition disparaît : la page écrit déjà la table entière, et une clé pourrait la
contredire. Le `.cenv` et le configurateur ne changent donc pas.

## Règles de la table

- `nvs`, `otadata`, `app0`, `app1`, `eeprom`, `spiffs` : toujours présentes, dans cet ordre. Seule la taille des
  applications se règle.
- `app0` et `app1` ont la même taille, par pas de 64 Ko, 1920 Ko au minimum et jamais moins que le dernier binaire
  compilé.
- `eeprom` reste en 0x3F0000 et `spiffs` en 0x3F1000 tant que les applications tiennent avant (1984 Ko chacune au plus :
  l'amont laisse 128 Ko libres après `app1`). Au-delà, les deux suivent la fin d'`app1`.
- Partitions ajoutées : après `spiffs`, par pas de 64 Ko, sous-type `littlefs`, `spiffs`, `fat` ou `coredump`. La dernière
  absorbe la place restante.
- La table finit exactement à la fin de la flash.

Table proposée au départ pour 16 Mo : celle de l'amont, puis `fichiers` (`littlefs`) de 0x400000 à la fin, soit 12 Mo.

## La page

`python -m outils_espresense.partitions`, port 8650, avec sa tuile dans l'annuaire. Mêmes gardes que le configurateur
(ce PC seulement, `GestionBase`, en-têtes anti-iframe).

```
Module [ esp32s3-rdc-cuisine v ]   Flash [ 16 Mo v ]   table de l'amont
[nvs|   app0   |   app1   |sp|              fichiers                  ]
Partition   Adresse    Taille                      Ko
app0+app1   0x010000   o------------------------   1920   binaire : 1515 Ko
eeprom      0x3F0000   fixe                           4
spiffs      0x3F1000   fixe : réglages du module     60
fichiers    0x400000   ------------------------o  12288   [supprimer]
[Ajouter une partition]
Contrôles : réglages conservés par un flash par câble sans effacement
[Écrire la table]  [Revenir à la table de l'amont]   diff affiché en dessous, à chaque réglage
```

- Repris de Tasmota : le ruban, un curseur et un champ par partition, la compensation, « Voir le diff » avant « Écrire »,
  l'empreinte qui refuse l'écriture si le fichier a changé entre-temps.
- Laissé de côté : occupation de la RAM, « Lire sur la carte », bibliothèque de tables nommées, import et export de CSV,
  blocage des mises à jour par le réseau. Un binaire trop grand pour l'ancienne table est refusé par le module, qui garde
  son firmware (`EspOta.cpp`, `partition_target.c:74`).
- Les règles sont côté serveur ; la page affiche ce qu'il renvoie. Si `spiffs` bouge, elle prévient que les réglages
  seront perdus et donne la suite : `flash --premier`, `wifi`, `regle --mdp`.
- « Écrire » ne touche que `partitions.csv`. Aucun flash n'est lancé depuis la page.

## Build et flash

- Build : si le module a une table, l'outil génère `build/<env>/partitions.sdkconfig` (nom de la table, taille de flash),
  l'ajoute en dernier à `SDKCONFIG_DEFAULTS` et utilise `build/<env>/sdkconfig-<taille>`.
- Taille maximale du binaire : celle d'`app0` dans la table du module, 1920 Ko sans table.
- `--cable` lit aussi la table de la carte et refuse si `spiffs` n'y est pas à la même place : la page ne connaît que le
  fichier, pas ce qui est flashé (relecture du 2026-12-17).
- `module.py <env> flash --cable` : flash par câble sans effacement, après une sauvegarde des réglages. Avec
  `--cable` comme avec `--premier`, l'outil lit d'abord la taille réelle de la flash et refuse une table plus grande.

## Approches

| Approche | Compromis | Décision |
|---|---|---|
| Table fixe de 16 Mo choisie par une clé | la plus courte, mais une seule table possible | remplacée : l'utilisateur veut la page |
| Page à curseurs sur son propre port | même forme que les autres outils du dépôt | proposée |
| Onglet dans le configurateur | une page de moins, mais deux fichiers écrits et deux jeux de règles dans le même outil | écartée |
| Copie de la page de Tasmota telle quelle | liée à PlatformIO, au safeboot et à Berry | écartée, seuls les gestes sont repris |

## Vérification

- Bancs : règles de la table, aller-retour lecture et écriture du CSV, table de l'amont relue depuis
  `partitions_singleapp.csv`, commande de build avec et sans table, refus d'une flash trop petite, serveur (accès local,
  empreinte, en-têtes).
- Table générée acceptée par `gen_esp32part.py` d'ESP-IDF.
- Page ouverte dans un navigateur : réglage, diff, écriture, retour à la table de l'amont.
- Cuisine : sauvegarde, `flash --cable` avec la table de 16 Mo, réglages identiques à la sauvegarde, publication MQTT
  reprise, puis une mise à jour par le réseau. La cuisine garde ensuite cette table ; revenir en arrière demande un
  second flash par câble.

## Choix laissés au plan

Découpage des fichiers (moins de 500 lignes chacun), noms des fonctions, couleurs (celles des pages existantes).
