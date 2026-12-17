# Aiguillage de la documentation du fork

Une situation, le fichier à lire, et rien d'autre. Les règles de travail sont dans `CLAUDE.md`.

| Situation | Lire |
|---|---|
| Compiler ou flasher sous Windows (ESP-IDF 5.4.4, PowerShell) | `outils_docs/environnement/BUILD_WINDOWS.md` |
| Créer un module, remplir un `.cenv` | `modules/base/` : `esp32-base`, `esp32s3-base` (carte branchée par un convertisseur série CH34x/CP210x), `esp32s3-cdc-base` (carte branchée par son USB natif) ; conception § « Le fichier `.cenv` » |
| Déployer ou régler un module (sauvegarde, compile, flash, wifi, regle) | `outils_docs/guides_outils/module.md` (plan `outil-module`) |
| Lancer un outil depuis une page, voir l'avancement des plans (annuaire, port 7610) | `outils_docs/guides_outils/annuaire.md` (plan `annuaire`) |
| Créer ou modifier le `.cenv` d'un module dans une page (configurateur, port 8620) | `outils_docs/guides_outils/configurateur.md` (plan `configurateur-env`) |
| Imprimer l'étiquette QR d'un module (port 8630) | `outils_docs/guides_outils/etiquettes.md` (plan `etiquettes-qr`) |
| Lire le journal d'un module sans câble, l'envoyer au serveur syslog (port 8640) | `outils_docs/guides_outils/syslog.md` (plan `syslog`) |
| Régler la table de partitions d'un module, utiliser plus de 4 Mo de flash (port 8650) | `outils_docs/guides_outils/partitions.md` (plan `partitions`) |
| Un secret à ajouter ou à utiliser | `secrets/valeurs.ini` (ne jamais l'afficher), `scripts/secrets/scan.py` |
| Un commit refusé par le hook pre-commit | sortie de `python scripts/secrets/scan.py --index` (fichier:ligne et nature) |
| Organisation de la maison, lieux, pièces | `outils_docs/connaissances/REPRISES_DEPOTS_VOISINS.md` § 1 |
| Adresses du broker, du syslog, des Pi | `secrets/reseau-notes.md` (chiffré) |
| Ce que Tasmota, WLED et serveurs-pi ont déjà appris (annuaire, QR, syslog, Windows) | `outils_docs/connaissances/REPRISES_DEPOTS_VOISINS.md` |
| Manuel ou brochage d'une carte | `outils_docs/materiel/<carte>/` |
| Choix de conception du squelette | `docs/superpowers/specs/2026-12-13-squelette-depot-design.md` |
| Plans en cours | `tasks/README.md`, puis `tasks/plans/<chantier>.md` (format `tasks/plans/_FORMAT.md`) |
| Erreurs déjà commises | `tasks/lessons.md` (chercher par mot-clé) |
| Règles de l'amont (build, UI, tests, HIL, mémoire des empreintes) | `AGENTS.md`, `BUILDING.md`, `TESTING.md`, `CONTRIBUTING.md` |
