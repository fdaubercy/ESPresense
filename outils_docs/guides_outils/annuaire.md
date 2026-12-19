# Annuaire des outils

```
python -m outils_espresense.annuaire [--port 7610] [--local] [--sans-navigateur]
```

À lancer depuis la racine du dépôt. La page `http://127.0.0.1:7610/` s'ouvre dans le navigateur. Si l'annuaire tourne
déjà, un second lancement ouvre sa page et sort en code 0. Si le port est tenu par un autre programme, il sort en
code 1 (`--port` pour en prendre un autre).

Lancement automatique : la tâche VS Code « Annuaire ESPresense » (`.vscode/tasks.json`, `runOn: folderOpen`) le lance à
chaque ouverture du dossier. VS Code demande une fois d'autoriser les tâches automatiques (commande « Tasks: Manage
Automatic Tasks »).

## Onglets

- **Outils**, tuile « Module » : choix d'un module (`modules/<étage>/<local>/<env>.cenv`) et des cinq actions de
  l'outil de module (`outils_docs/guides_outils/module.md`). Le flash passe par le réseau, par câble en gardant les
  réglages (`--cable`, après une nouvelle table de partitions) ou par câble après effacement (`--premier`) ; par câble,
  il ne compile pas : lancer `compile` avant. Une seule commande tourne à la fois. Quand l'outil demande
  confirmation (différentiel de `regle`, flash par câble), la page affiche « Appliquer » et
  « Annuler ». « Arrêter » tue la commande et tous ses sous-processus. Chaque commande vit dans un Job Object
  Windows : un esptool ou un `idf.py` resté après la mort de `module.py` compte encore comme « en cours » et
  s'arrête avec elle, et tout meurt avec l'annuaire. Pendant `compile` et `flash`, le volet « Journal de
  compilation » montre la fin de `build/<env>/build_outil.log` (`flash_outil.log` pour un flash par câble).
- **Outils**, outils à page : un outil qui sert sa propre page sur son port (registre `OUTILS_PAGE` : le configurateur
  d'env, `outils_docs/guides_outils/configurateur.md` ; les étiquettes QR, `outils_docs/guides_outils/etiquettes.md` ; le relais syslog,
  et le serveur syslog de Tasmota, `outils_docs/guides_outils/syslog.md`). L'annuaire le lance, donne le lien de sa page quand sa fiche de présence est
  vivante (PID vivant, processus né avant la fiche), et ne l'arrête que s'il l'a lancé lui-même.
- **Plans** : progression des plans de `tasks/plans/`, mêmes chiffres que `tasks/README.md` (Node requis).

## Accès

- Depuis ce PC : sans jeton. Une requête dont l'en-tête Host ne nomme pas `127.0.0.1`, `localhost` ou `[::1]` est
  refusée (403).
- Depuis un autre appareil du réseau : le lien avec jeton affiché dans le terminal, ou en bas de la page vue depuis le
  PC. Le jeton change à chaque démarrage. Il est posé en cookie puis retiré de l'adresse. `--local` coupe cet accès.
  Windows demande une règle de pare-feu au premier lancement : réseau privé seulement.
- Les POST exigent l'en-tête `X-Annuaire: 1` et une origine locale (ou celle de l'hôte visé, pour un client à jeton).

## Données

Sous `%LOCALAPPDATA%\outils_espresense` (déplaçable par `OUTILS_ESPRESENSE_DOSSIER`). La console de la dernière
commande est dans `consoles\module.log` (un outil à page : `consoles\<id>.log`), les fiches de présence dans
`presence\<port>.json`. Rien n'est écrit dans le dépôt, sauf ce qu'écrit l'outil de module lui-même
(`journal.md`, `sauvegardes/`).

Bancs : `python -m unittest discover -s outils_espresense/tests -t .` (fichiers `test_annuaire_*.py`).
