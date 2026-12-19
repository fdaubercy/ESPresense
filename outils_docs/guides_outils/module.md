# Outil de module

```
python outils_espresense/module.py <env> <action> [--premier|--cable] [--oui] [--mdp]
```

`<env>` est le nom du module (`esp32s3-rdc-cuisine`). L'outil cherche `modules/<étage>/<local>/<env>.cenv` et lit les
secrets dans `secrets/valeurs.ini` (dépôt déverrouillé par git-crypt). Chaque action ajoute une ligne à
`modules/<étage>/<local>/journal.md`. Code de sortie : 0 réussi, 1 échec, 2 port série tenu par un autre programme (action `wifi` ; argparse rend aussi 2 sur une erreur de syntaxe).

## Les actions

| Action | Ce qu'elle fait |
|---|---|
| `sauvegarde` | Lit les trois pages de réglages et le modèle matériel du module, remplace les valeurs sensibles par `@secret:<nom>`, écrit `sauvegardes/<AAAAMMJJ-HHMMSS>_manuelle.json`. |
| `compile` | Compile dans `build/<env>/` avec les defines de `[compilation]`. Journal : `build/<env>/build_outil.log`. |
| `flash --premier` | Sauvegarde `avant-flash` si le module répond déjà, efface toute la flash, puis flashe par le câble (`port`). Lit ensuite 20 s de journal série pour trouver l'IP. Demande confirmation (sauf `--oui`). |
| `flash --cable` | Sauvegarde `avant-flash` si le module répond, puis flashe par le câble sans effacer : seule façon d'écrire une nouvelle table de partitions en gardant les réglages (`partitions.md`). Demande confirmation (sauf `--oui`). |
| `flash` | Sauvegarde `avant-flash`, compile, puis met à jour par le réseau : le PC sert le binaire sur le port 8266, le module le télécharge au redémarrage. Rend la version relue, qui doit être celle du binaire servi : sinon l'action échoue (« mise a jour non appliquee », l'ancien firmware est revenu). La version est `git describe --tags --always` (ex. `v5.0.1-37-g1234567`). Garder `auto_update = false` : un module qui porte une version et cherche les mises à jour se remplace par le firmware officiel. |
| `wifi` | Donne le Wi-Fi de `[wifi]` par Improv sur le port série, attend le redémarrage et range l'IP annoncée. |
| `regle` | Envoie `[reglages]` : essai à blanc, affichage des changements (secrets masqués), confirmation, sauvegarde `avant-reglage`, écriture. |
| `regle --mdp` | Envoie aussi `mqtt_user` et `mqtt_pass` (par `/wifi/main`). Sans `--mdp`, ils ne partent jamais : le module les renvoie masqués, l'outil ne peut pas savoir s'ils ont changé. |

Les sauvegardes automatiques (`avant-flash`, `avant-reglage`) sont purgées au-delà des 5 plus récentes, seulement
après 90 jours. Une sauvegarde `manuelle` n'est jamais purgée.

## Premier déploiement d'un module

1. Copier le modèle de `modules/base/` dans `modules/<étage>/<local>/<env>.cenv`, remplir `port`, `[reglages]` et
   `[wifi]` (valeurs sensibles en `@secret:<nom>`, valeurs dans `secrets/valeurs.ini`).
2. `flash --premier` : effacement et flash par le câble.
3. `wifi` : le module rejoint le réseau, son IP est rangée.
4. `regle --mdp` : réglages et compte MQTT.
5. `sauvegarde` : état de référence.

Ensuite : `regle` après un changement du `.cenv`, `flash` (sans `--premier`) pour une nouvelle version.

## Pièges

- L'IP du module n'est jamais écrite dans le `.cenv` (dépôt public). L'outil la range dans `secrets/valeurs.ini` sous
  `adresse_<env>` et met `adresse = @secret:adresse_<env>` dans le `.cenv`.
- Mise à jour par le réseau : Windows bloque le port 8266 entrant. Règle à créer une fois, dans un PowerShell lancé en
  administrateur :
  `New-NetFirewallRule -DisplayName "ESPresense OTA 8266" -Direction Inbound -Protocol TCP -LocalPort 8266 -Profile Private -Action Allow`.
  Sans elle, `flash` échoue au bout de 120 s (« n a pas demande le binaire »). Un téléchargement commencé n'a pas de
  limite de durée tant qu'il avance ; s'il est coupé, le message donne le pourcentage reçu : flasher alors par câble.
- `wifi` a besoin de pyserial, présent seulement dans le Python d'ESP-IDF : l'outil se relance tout seul avec lui.
- Lancé depuis Git Bash, l'outil retire `MSYSTEM` avant d'appeler ESP-IDF (`export.ps1` et `idf.py` refusent MSys).
- Carte en USB natif (`-cdc`) : ouvrir le port redémarre la carte, et son numéro peut changer entre le mode flash et
  la marche normale. Vérifier `port` après le premier flash.
- Les sauvegardes masquent `known_irks` et `known_macs` (`@secret:?`) : ces clés permettent de suivre un téléphone et
  le dépôt est public. Elles ne se restaurent donc pas depuis une sauvegarde.
- Port série occupé (moniteur ouvert, autre session) : message « COMx est tenu par un autre programme », code 2.
- Le premier build prend plus d'une demi-heure ; exclure `C:\esp`, `~/.espressif` et `build\` de l'antivirus
  Defender l'accélère nettement (`outils_docs/environnement/BUILD_WINDOWS.md`).
