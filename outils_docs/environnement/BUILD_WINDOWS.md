# Compiler et flasher ESPresense sous Windows (ESP-IDF 5.4.4)

L'amont compile par `./build.sh <env>` et flashe par `tools/flash.sh` : deux scripts bash qui ne tournent pas sous
Windows (`export.sh`, `lsof`). On rejoue leur logique dans PowerShell. L'outil de module (plan `outil-module`) le fera
seul ; ce guide sert à la main et en cas de panne.

## Installation (faite le 2026-12-13)

```powershell
git -c core.longpaths=true clone -b v5.4.4 --recursive --shallow-submodules --depth 1 https://github.com/espressif/esp-idf C:\esp\v5.4.4\esp-idf
C:\esp\v5.4.4\esp-idf\install.ps1 esp32,esp32s3      # ajouter esp32c3,esp32c6 le jour où une telle carte arrive
```

Outils dans `%USERPROFILE%\.espressif\` (chaînes `xtensa-esp-elf`, `riscv32-esp-elf`, env Python
`idf5.4_py3.12_env`). Version de l'amont : `IDF_VERSION` de `.github/workflows/build.yml`.

## Compiler un env

```powershell
. C:\esp\v5.4.4\esp-idf\export.ps1
$env:IDF_TARGET = 'esp32s3'           # d'après le préfixe de l'env : esp32, esp32s3, esp32c3, esp32c6
idf.py -B build/esp32s3 "-DSDKCONFIG=build/esp32s3/sdkconfig" "-DSDKCONFIG_DEFAULTS=sdkconfig.defaults" "-DFW_ENV=esp32s3" build
```

- Variante `-cdc` : `-DSDKCONFIG_DEFAULTS=sdkconfig.defaults;sdkconfig.cdc` ; `-verbose` : `;sdkconfig.verbose`.
- Defines d'un module : `-DFORK_DEFS=A=1;B=2` (lus par `fork_envs.cmake`). Pour les retirer d'un dossier déjà
  configuré : `-DFORK_DEFS=` (valeur vide ; `idf.py` refuse `-U`), sinon le cache CMake les garde.
- Sortie : `build/<env>/espresense.bin` ; la dernière ligne de taille doit rester sous `0x1e0000` (1920 Ko).
- Mesures du 2026-12-13 : premier build `esp32s3` en 36 min (1227 étapes, tout ESP-IDF), binaire de 1 551 264
  octets, 21 % libres.

## Pièges

- `idf_tools.py` et `install.ps1` refusent Git Bash (MSYS) : toujours PowerShell.
- Un `sdkconfig` déjà présent dans `build/<env>/` masque un changement de `sdkconfig.defaults*` : supprimer
  `build/<env>/sdkconfig*` après avoir changé de fragments (un module qui a sa table de partitions utilise
  `sdkconfig-<n>Mo`).
- Lenteur du premier build : l'antivirus inspecte chaque objet. Exclure de Microsoft Defender (droits
  administrateur) `C:\esp`, `%USERPROFILE%\.espressif` et le dossier `build\` du dépôt divise le temps.
- Journal d'un build : le rediriger dans `build/<env>/`, jamais à la racine du dépôt.

## Flasher par câble

```powershell
idf.py -B build/esp32s3 -p COM9 flash                  # depuis le même environnement que le build
python -m esptool --chip esp32s3 -p COM9 erase-flash   # premier flash d'une carte neuve (efface tout)
```

Le log série se lit sans redémarrer la carte en ouvrant le port avec DTR et RTS bas (comme `tools/serial_log.py`).
