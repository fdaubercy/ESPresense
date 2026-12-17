# Table de partitions d'un module

```
python -m outils_espresense.partitions [--port 8650]
```

À lancer depuis la racine du dépôt, ou depuis l'annuaire (tuile « Partitions »). La page `http://127.0.0.1:8650/`, de ce
PC seulement, règle la table d'un module et l'écrit dans `modules/<étage>/<local>/partitions.csv`. Sans ce fichier, le
module garde la table de l'amont (4 Mo, `partitions_singleapp.csv`).

Le firmware monte une partition nommée `fichiers`, de sous-type `littlefs`, sur `/fichiers` (`main/Fichiers.cpp`, ajout du
fork) et donne son espace libre dans `/json` (`fichiers`, en octets). Il n'y range encore rien. Au démarrage, si elle est
illisible, il la formate. Ses réglages restent dans `spiffs`. Toute autre partition ajoutée est ignorée.

## Régler, puis flasher

1. Choisir le module et la flash de sa carte (4, 8 ou 16 Mo). Au-delà de 4 Mo, une partition `fichiers` prend la place.
2. Régler les curseurs. `app0` et `app1` gardent la même taille. La dernière partition ajoutée prend le reste.
3. Lire le diff, puis « Écrire la table ». Rien n'est envoyé à la carte.
4. Brancher la carte : `python outils_espresense/module.py <env> flash --cable`. L'outil lit d'abord la table de la carte
   et refuse, sans rien écrire, si `spiffs` n'y est pas à la même place.

Une mise à jour par le réseau (`flash` sans option) n'écrit jamais la table : elle reste possible avant ou après, tant que
le firmware tient dans l'`app0` de la carte.

## Quand les réglages sont perdus

Les réglages et le Wi-Fi du module sont dans `spiffs`. Elle garde sa place tant que les applications font 1984 Ko au plus.
Au-delà elle se décale : la page prévient et `flash --cable` refuse. Le module doit alors repartir à vide :
`flash --premier`, puis `wifi` et `regle --mdp`.

« Revenir à la table de l'amont » supprime `partitions.csv` ; la carte garde sa table jusqu'au prochain flash par câble.

## Pièges

- Flash annoncée plus grande que la vraie : le firmware s'arrête au démarrage. L'outil lit la taille de la puce avant
  tout flash par câble et refuse une table trop grande. Un flash lancé à la main avec `idf.py` n'a pas ce contrôle.
- `partitions.csv` retouché à la main : s'il sort des règles de la page, la compilation le refuse.
- Le premier build d'une nouvelle taille de flash recompile tout. Son `build/<env>/sdkconfig-<n>Mo` est à supprimer
  comme `sdkconfig` quand l'amont change ses `sdkconfig.defaults*`.

## Fichiers

- `outils_espresense/commun/partitions.py` : règles de la table, lecture et écriture du CSV.
- `outils_espresense/partitions/` : `serveur.py`, `page.html`.
- `outils_espresense/commun/idf.py` (`commande_module`) et `flash.py` (`verifier_flash`) : build et contrôle de la puce.
- Bancs : `outils_espresense/tests/test_partitions*.py`, `test_idf.py`, `test_flash.py`.
