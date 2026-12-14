---
description: Prepare la passation vers une nouvelle conversation (plan actif, lecons, memoire, mini-export lu par /reprise-session)
argument-hint: "[sujet court de la session]"
---

Prepare la passation de cette conversation vers une nouvelle. Sujet : `$ARGUMENTS` (sinon, le deduire).
But : que la conversation suivante reparte **a froid** avec le minimum de contexte, sans rien perdre.
Ne rien commiter (proposer `/commite` a la fin). Rester bref : ce qui est ecrit sera relu en entier.

## 1. Inventaire : lecture seule

- Lister les demandes de l'utilisateur dans cette conversation, dans l'ordre.
- Pour chacune : statut ✅ finalisee / 🔶 partielle / ❌ a faire, avec une **preuve verifiable**
  (hash de commit, fichier:ligne, sortie de commande, de build ou de test, journal serie `build/<env>/serial.log`). Pas de ✅ sans preuve.
- Reperer toute action interrompue en cours d'execution (build, edition non relue, script lance).
- `git status --short` : fichiers modifies non commites, et qui les a modifies (cette session ou l'utilisateur).

## 2. Plan actif (`tasks/plans/*.md`, `statut: actif`, format `tasks/plans/_FORMAT.md`)

- Cocher les etapes faites ET verifiees dans cette session, chacune avec ` - preuve : ...` ; mettre a jour `maj:`.
- Verser ce qui reste hors du plan dans « Ameliorations restantes », etiquete `[conversation]` ou `[projet]`.
- Plan a 100 % : `statut: clos`, avec sa section `## Bilan` (voir le format). Dans le mini-export, ajouter la ligne
  `Plan : tasks/plans/<x>.md : N %`.
- Si le plan a un fichier de reprise (champ `reprise:`, `tasks/reprise-*.md`) : mettre a jour son encadre de tete
  « SI TU REPRENDS A FROID » (etat, **prochaine action**, ce qui reste, decisions tranchees dans cette session) en remplacant
  ce qui est perime au lieu d'empiler.

## 3. Lecons et memoire

- `tasks/lessons.md` : ajouter (append uniquement) chaque correction de l'utilisateur pas encore notee,
  au format `[AAAA-MM-JJ] | ce qui s'est mal passe | regle a suivre`.
- Memoire du projet : creer ou mettre a jour un fichier seulement pour un fait durable et non derivable
  du depot (decision, preference, piege d'environnement), et son pointeur dans `MEMORY.md`.

## 4. Mini-export de passation

Ecrire `tasks/export-session-AAAA-MM-JJ-<sujet>.md` (c'est la que `/reprise-session` le cherche),
**60 lignes au plus**. Ce fichier est local : le depot est public, il ne se commite ni ne se pousse jamais.

```
# Passation : <sujet> : <date heure>
Branche : <branche> · Dernier commit : <hash titre> · Non commites : <liste courte>

| # | Demande | Statut | Preuve | Reste a faire |
|---|---------|--------|--------|---------------|

## Actions interrompues
## Prochaine action (une seule, precise)
## A lire en premier (fichiers, dans l'ordre)
## Pieges rencontres dans cette session
```

Ne jamais y ecrire une valeur secrete (mot de passe Wi-Fi ou MQTT, jeton) : seulement le nom du fichier ou de la cle.

## 5. Compte rendu a l'utilisateur

- Fichiers mis a jour (plan, reprise, lecons, memoire, export).
- Ce qui n'est pas commite : proposer `/commite`.
- La ligne a coller dans la nouvelle conversation : `/reprise-session <chemin absolu du depot>`
