# Configurateur d'env

```
python -m outils_espresense.configurateur [--port 8620]
```

À lancer depuis la racine du dépôt, ou depuis l'annuaire (tuile « Configurateur d'env » : « Lancer », puis le lien
de sa page). La page `http://127.0.0.1:8620/` crée ou modifie le `.cenv` d'un module sans éditer le fichier à la
main. Si le port est pris, l'outil sort en code 1 avec une ligne.

## La page

- **Module** : « Nouveau module » part du modèle de la base choisie (`modules/base/<base>-base.cenv`, commentaires
  compris). Un module existant se choisit dans la liste. L'env (`<base>-<étage>-<local>`) est calculé. Pour un module
  existant, l'étage et le local sont figés (le dossier porte `journal.md` et `sauvegardes/`) ; changer la base
  renomme seulement le `.cenv`. L'adresse n'est pas modifiable : `flash` la remplit.
- **Compilation** : defines `NOM = valeur` (nom en majuscules, valeur facultative), passés au build par
  `fork_envs.cmake`.
- **Réglages** : clés déclarées dans `main/*.cpp`, avec leur libellé. Le contrôle suit le type de la clé (case pour
  `checkbox`, nombre pour `integer` et `floating`, liste pour un `dropdown` qui déclare ses options : le module reçoit
  l'index). Les bornes déclarées (`integer("requery_ms", 30, 3600, ...)`) sont contrôlées. Les clés sensibles se choisissent parmi les noms de
  `secrets/valeurs.ini` (`@secret:<nom>`), jamais par saisie.
- **Wi-Fi** : réseau et mot de passe, choisis parmi les noms de secrets.

Chaque frappe envoie le formulaire au serveur (`POST /essai`), qui renvoie les erreurs sous leur champ et le
différentiel du fichier. Le bouton « Écrire le fichier » n'est actif que sans erreur et avec un différentiel.

## Règles (vérifiées par le serveur)

- Ni retour à la ligne, ni `;`, ni plus de 200 caractères dans une valeur. Une valeur qui contient un secret de
  `secrets/valeurs.ini` est refusée, sans être répétée.
- Le fichier écrit est relu par `lire_cenv` avant d'être remplacé ; les commentaires et les fins de ligne sont
  gardés.
- Si le fichier a changé depuis sa lecture (édité dans VS Code, écrit par `flash`), l'écriture est refusée :
  « Recharger ».
- Un nouveau module dans un dossier qui en a déjà un est refusé. Dépôt verrouillé (`valeurs.ini` illisible) :
  écriture refusée.

## Accès

Ce PC seulement (Host `127.0.0.1`, `localhost` ou `[::1]`). Les POST exigent l'en-tête `X-Annuaire: 1` et une origine
locale. Même garde HTTP que l'annuaire (`GestionBase` de `outils_espresense/annuaire/serveur.py`).

Bancs : `python -m unittest discover -s outils_espresense/tests -t .` (fichiers `test_configurateur_*.py`).
