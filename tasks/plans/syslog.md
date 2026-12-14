---
chantier: syslog
titre: Journaux des modules vers le serveur syslog
objectif: Les journaux de chaque module arrivent dans le serveur syslog de la maison sans modifier le firmware
statut: en-pause
cree: 2026-12-13
maj: 2026-12-13
famille: outils
parent: annuaire
liens: contributions-amont
spec: 2026-12-13-squelette-depot-design.md
---
# Journaux des modules vers le serveur syslog

## Contexte

Canevas : actions à détailler (fichiers, interfaces, bancs) avec la skill superpowers:writing-plans au moment
d'ouvrir le chantier. Conception : `docs/superpowers/specs/2026-12-13-squelette-depot-design.md`.

Le module recopie son journal sur un serveur TCP à un client, port 6053 (`main/Logger.h:6`). Adresse du serveur
syslog : `secrets/reseau-notes.md`.

## A1 : Relais
- [ ] Outil PC qui se connecte au 6053 de chaque module joignable et renvoie chaque ligne en syslog UDP, hôte = env.
## A2 : Récepteur
- [ ] Reprendre ou non la page syslog de Tasmota (filtre par lieu) ; décision avec l'utilisateur.
