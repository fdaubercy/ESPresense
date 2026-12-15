# Étiquettes QR des modules

```
python -m outils_espresense.etiquettes [--port 8630]
```

À lancer depuis la racine du dépôt, ou depuis l'annuaire (tuile « Etiquettes QR » : « Lancer », puis le lien de sa
page). La page `http://127.0.0.1:8630/` imprime pour un module une étiquette QR que le téléphone lit sans réseau.
Rien n'est écrit dans le dépôt. Si le port est pris, l'outil sort en code 1 avec une ligne. Page de ce PC seulement :
l'IP et la MAC sont des données de la maison.

## Contenu du QR

Une ligne `<libellé> : <valeur>` par information connue, dans cet ordre :

| Ligne | Source |
|---|---|
| Module | nom de l'env (`.cenv`) |
| Piece | `room` rendu par `GET /json` du module ; à défaut, `room` de `[reglages]` du `.cenv` |
| IP | `adresse` du `.cenv`, résolue en mémoire dans `secrets/valeurs.ini` |
| MAC | table ARP de ce PC (`arp -a <ip>`), lue juste après une réponse du module |
| Version | `ver` de `GET /json`, publié seulement par un binaire compilé avec `-DFW_VERSION` |

Une information inconnue est omise, et la page dit pourquoi :
- module jamais flashé par l'outil (pas d'adresse) ;
- dépôt verrouillé (`git-crypt unlock`) ;
- module injoignable, ou occupé (`/json` rend 429) ;
- MAC absente de la table ARP (le module n'est pas sur le même réseau que ce PC) ;
- version non publiée.

Le firmware ne donne pas sa MAC en HTTP, d'où l'ARP. Les builds du fork ne passent pas `-DFW_VERSION`, donc la ligne
Version manque pour l'instant (plan `etiquettes-qr`, « Améliorations restantes »).

## Lisibilité et impression

Le verdict dépend du nombre d'octets du texte (UTF-8) et de la taille imprimée, marge blanche de 4 modules comprise.
Les seuils viennent d'un essai réel du fork Tasmota : un carré élémentaire de 0,45 mm au moins est « lisible », de
0,40 à 0,45 mm « limite », en dessous « trop dense ». Le texte complet (environ 115 octets) demande 25 mm, la taille
par défaut ; à 20 mm il est trop dense.

« Imprimer » est actif pour un verdict lisible ou limite. Imprimer à 100 %, sans ajustement à la page, puis vérifier
que la règle imprimée mesure bien 50 mm.

## Fichiers

- `outils_espresense/etiquettes/` : `verdict.py` (repris de Tasmota), `contenu.py` (lignes, ARP), `serveur.py`,
  `page.html`, `lib/` (qr-code-styling 1.9.2, MIT, copie locale : provenance et règle d'encodage dans
  `lib/LISEZMOI.md`).
- Bancs : `outils_espresense/tests/test_etiquettes_*.py`.
