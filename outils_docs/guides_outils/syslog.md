# Journaux des modules vers le serveur syslog

```
python -m outils_espresense.syslog [--port 8640]
```

À lancer depuis la racine du dépôt, ou depuis l'annuaire (tuile « Relais syslog »). Le relais lit le journal de chaque
module du dépôt (miroir TCP, port 6053) et envoie chaque ligne au serveur syslog du fork Tasmota, sur ce PC (UDP 514, ou
`SYS_LOG_PORT` de `../Tasmota/tasmota/user_config_override.h` s'il change : relancer alors le relais et le serveur).
Les lignes se lisent sur sa page `http://127.0.0.1:7200/`, où l'on filtre par module : le nom affiché est l'env.

Le serveur syslog se lance depuis la tuile « Serveur syslog (Tasmota) » du même annuaire, ou par
`python -m outils_espresense.syslog.recepteur`. Les deux peuvent être lancés dans n'importe quel ordre. Cette tuile
démarre le script du dépôt Tasmota voisin (`../Tasmota/outils_docs/guides_outils/syslog_tasmota.md`), avec son journal
sur disque et une page limitée à ce PC ; il reçoit aussi les cartes Tasmota. S'il tourne déjà, lancé par l'annuaire de
Tasmota, la tuile reste sur « Arrêté » ; « Lancer » répond alors « Port 7200 deja pris » et ne fait rien de plus. Lancé d'ici, il s'arrête avec l'annuaire ESPresense.

## Page d'état

`http://127.0.0.1:8640/`, page de ce PC seulement : une ligne par module, avec le nombre de lignes envoyées et l'heure
de la dernière.

| État | Sens |
|---|---|
| premier essai | le relais vient de démarrer |
| connecte | journal lu en direct |
| coupe | connexion fermée : module redémarré, ou journal pris par un autre lecteur ; nouvel essai après 30 s |
| injoignable | module éteint ou hors réseau ; nouvel essai toutes les 30 s |
| sans adresse | module jamais flashé par l'outil, ou dépôt verrouillé (`git-crypt unlock`) |

« Serveur syslog absent au dernier envoi » : personne n'écoutait le port syslog quand la dernière ligne est partie. Une
fois le serveur lancé, les lignes passent sans toucher au relais ; le message disparaît à la ligne suivante.

## À savoir

- **Un seul lecteur du journal par module** : le dernier connecté au port 6053 chasse le précédent. Arrêter le relais
  avant de lire ce port avec un autre programme, sinon il revient au bout de 30 s. Un second relais est refusé
  (port déjà pris, code 1) ; ne pas le forcer avec un autre `--port`, les deux se chasseraient.
- **Lignes perdues** : tout ce que le module écrit pendant que le relais ou le serveur syslog est arrêté, pendant les
  30 s qui suivent une coupure, et au démarrage du module avant son Wi-Fi (console série seulement).
- Un module sans nouvelles peut rester « connecte » jusqu'à 90 s après une coupure de courant.
- Un module ajouté au dépôt est pris en compte au lancement suivant du relais.
- La page de Tasmota ne connaît pas le lieu des modules ESPresense : filtrer par env.
- Une ligne peut porter l'identifiant d'un téléphone : le relais n'en affiche aucune. Elles sont dans la page et le
  journal du serveur syslog, sur ce PC. Lancé par l'annuaire de Tasmota, ce serveur ouvre aussi sa page au réseau, avec
  jeton.

## Fichiers

- `outils_espresense/syslog/` : `relais.py` (lecture du 6053, trame RFC 5424, sévérité), `serveur.py` (page d'état),
  `recepteur.py` (lancement du serveur syslog de Tasmota).
- Bancs : `outils_espresense/tests/test_syslog_*.py`.
