---
chantier: berry-etude
titre: Étude : Berry dans ESPresense
objectif: Décider, par un essai jetable, si un moteur Berry sur ESP32-S3 avec PSRAM apporte assez pour être intégré
statut: clos
cree: 2026-12-13
maj: 2026-12-19
famille: firmware
parent: 
liens: partitions, contributions-amont
spec: 2026-12-13-squelette-depot-design.md
---
# Étude : Berry dans ESPresense

## Contexte

Contrainte de l'amont (`AGENTS.md`) : la mémoire des empreintes BLE est un budget fixe ; toute mémoire ajoutée
réduit le nombre d'empreintes. Le binaire de la cuisine fait 1 580 544 octets (journal, 2026-12-17 06:21) : il reste
376 Ko sous la limite de 1920 Ko. La taille de Berry compilé reste à mesurer.

Choix de l'utilisateur du 2026-12-17 : l'essai porte sur le calcul de distance réglé par un script, sur la carte de la
cuisine (ESP32-S3, 16 Mo de flash, 8 Mo de PSRAM que le firmware n'active pas).

Voies proposées le même jour :
- A, retenue : le script calcule à côté du firmware, sur les mêmes trames. La détection ne dépend pas du script.
- B, écartée : le script remplace le calcul. Chaque trame attendrait le script et il n'y aurait plus de référence.
- C, écartée : mesures brutes rejouées sur le PC. Meilleure voie si le seul but est d'améliorer la distance, mais elle ne dit
  rien du coût de Berry.

Forme de l'essai : branche locale `essai-berry`, jamais poussée, jamais fusionnée telle quelle.
- `BleFingerprint::seen()` copie chaque mesure dans une file, sans jamais attendre. Une tâche à part, seule à toucher la
  machine Berry, appelle la fonction `distance` du script.
- Le script est lu dans `/fichiers/distance.be` et remplacé par `POST /berry`, sans reflasher. `GET /berry` rend les mesures et
  les deux distances. Rien ne part en MQTT. Cette page n'a pas de mot de passe, comme les autres pages du module : à revoir
  avant toute intégration.
- Moteur copié de Tasmota (commit f6701b406, `lib/libesp32/berry`), sans ses modules ; sa mémoire est prise en PSRAM.

## Seuils de décision

Fixés avant les mesures. Les cinq tenus : intégrer. Un seul manqué : attendre, avec la cause. Deux ou plus : abandonner.

| Mesure | Seuil |
|---|---|
| Binaire avec Berry | au moins 150 Ko libres sous 1920 Ko, pour absorber les synchros de l'amont |
| RAM interne prise par la PSRAM et Berry | 16 Ko au plus, soit 8 % des 197 Ko libres aujourd'hui |
| Temps de calcul du script | moins de 10 % d'un cœur au débit de trames de la cuisine |
| Fiabilité sur 30 min | aucune trame perdue, aucun redémarrage, PSRAM stable |
| Script fautif (erreur, boucle sans fin) | détection et Wi-Fi intacts, script coupé et remplaçable sans câble |

## A1 : Préparation
- [x] Branche `essai-berry`, sauvegarde des réglages de la cuisine, dossier de build de `master` mis de côté pour le retour. - preuve :
  `20261217-185709_manuelle.json`, `build/esp32s3-rdc-cuisine-master/`
- [x] Composant `components/berry` et `main/BerryEssai.cpp`, activés par `ESSAI_BERRY` dans `[compilation]`. - preuve : code rangé
  dans `git stash` (« essai berry-etude 2026-12-17 »), 108 fichiers, non commité

## A2 : PSRAM seule
- [x] Compilation avec la PSRAM, sans Berry : taille du binaire. - preuve : `modules/rdc/cuisine/journal.md`, 2026-12-17 20:19 :
  1 588 848 octets, 8 Ko de plus que `master`
- [x] Flash de la cuisine : 8 Mo vus au démarrage, RAM interne libre, débit de trames. - preuve : `modules/rdc/cuisine/journal.md`,
  2026-12-17 20:34 : 8 388 608 octets vus, 190 Ko libres (196 sur `master`, avec 2 empreintes de moins), 25 trames/s

## A3 : Berry
- [x] Compilation avec Berry : taille du binaire. - preuve : `modules/rdc/cuisine/journal.md`, 2026-12-17 20:45 : 1 703 824 octets
- [x] Script simple : temps par appel, RAM interne, PSRAM, pertes, comparaison des deux distances. - preuve : `modules/rdc/cuisine/journal.md`, 2026-12-17 20:58
- [x] Script changé sans reflasher, avec un calcul plus lourd (médiane sur 15 s) : mêmes mesures. - preuve : `modules/rdc/cuisine/journal.md`, 2026-12-17 21:01
- [x] Script en erreur, puis en boucle sans fin : la détection continue, le script est coupé, puis remplacé. Vrai sauf pour une
  boucle qui attrape l'interruption. - preuve : `modules/rdc/cuisine/journal.md`, 2026-12-17 21:03 et 21:39
- [x] 30 min de marche : pertes, redémarrages, mémoire au début et à la fin. - preuve : `modules/rdc/cuisine/journal.md`, 2026-12-17 21:35

## A4 : Retour et décision
- [x] Cuisine remise sur `master`, réglages identiques à ceux de la sauvegarde d'A1, script effacé de `fichiers`. - preuve :
  `20261217-214800_manuelle.json` comparé à `20261217-185709_manuelle.json` ; `fichiers` revenu à 12 574 720 octets libres
- [x] Bilan chiffré à l'utilisateur : intégrer, attendre ou abandonner. - preuve : décision de l'utilisateur du 2026-12-18,
  « abandonne Berry et clos le plan »

## Résultats

| Mesure | Seuil | Résultat | Tenu |
|---|---|---|---|
| Binaire avec Berry | 150 Ko libres | 256 Ko libres (Berry seul : 112 Ko) | oui |
| RAM interne prise | 16 Ko | environ 13 Ko, à nombre d'empreintes égal | oui |
| Temps de calcul | moins de 10 % d'un cœur | lissage 2,6 % ; médiane sur 15 s 19,8 % | non, pour le script lourd |
| 30 min de marche | 0 perte, 0 redémarrage | 35 600 trames, 0 perte, 0 redémarrage, PSRAM stable | oui |
| Script fautif | coupé et remplaçable sans câble | oui, sauf une boucle qui attrape l'interruption : elle bloque la tâche Berry et revient au redémarrage | non |

Deux seuils manqués : la règle ci-dessus donne « abandonner ». Pistes non essayées : fournir la médiane en C++ au script, et
arrêter la tâche Berry depuis l'extérieur, sans relancer un script bloqué au démarrage.

## Améliorations restantes

- [x] [projet] `module.py flash` : le délai de 120 s coupe un téléchargement lent mais en cours, et le message accuse le pare-feu. - preuve : `outils_espresense/tests/test_flash.py:258` (lent mais en cours), `:266` (coupé, pourcentage sans pare-feu), `:63` (coupure vue par le serveur) ; 283 bancs des outils verts le 2026-12-19

Autres usages de Berry proposés le 2026-12-17, à mettre en place seulement si la décision d'A4 est « intégrer ».

- [ ] [projet] Décoder une balise ou un capteur BLE que le firmware ne connaît pas, et publier sa mesure en MQTT.
- [ ] [projet] Agir sur place : un appareil choisi passe sous une distance, une LED ou un relais s'allume. Limite : le firmware
  redémarre après environ 40 s sans Wi-Fi. Faisable aussi dans Node-RED.
- [ ] [projet] Présence plus fine : durées et seuils d'entrée et de sortie par appareil. Faisable aussi dans Node-RED.
- [ ] [projet] Croiser présence et capteur local : mouvement sans téléphone connu, publier « visiteur ». Faisable aussi dans
  Node-RED.
- [ ] [projet] Historique des passages dans la partition `fichiers` (12 Mo), même broker arrêté.

## Bilan

Décision du 2026-12-18 : Berry abandonné, comme le veut la règle fixée avant les mesures (deux seuils manqués).

Ce qui a marché : Berry tient dans le binaire (256 Ko libres) et prend environ 13 Ko de RAM interne grâce à la PSRAM. Un
script se remplace sans câble, et en 31 min la détection n'a perdu aucune trame. Les seuils écrits avant les mesures ont
rendu la décision immédiate.

Ce qui a raté : un calcul un peu lourd (médiane sur 15 s) prend 20 % d'un cœur, et un script qui attrape son interruption
bloque la tâche Berry jusqu'au reflash par câble. Côté outils : un `%llu` a fait redémarrer la carte (newlib nano), et le
flash par réseau a été coupé à 120 s avec un message qui accusait le pare-feu.

Règle retenue : un essai jetable se juge sur des seuils écrits avant de mesurer ; le code reste hors de l'historique
(`git stash`) tant que la décision n'est pas prise. Leçons techniques dans `tasks/lessons.md` (2026-12-18).

Cases ouvertes :
- `module.py flash`, délai de 120 s et message du pare-feu : corrigée le 2026-12-19 (les 120 s ne valent plus que jusqu'à la demande du binaire).
- Présence plus fine et action locale sur une distance : faites dans le plan `node-red-presence` (A3, A4) ; visiteur détecté : reporté vers ce plan, encore ouvert.
- Balise BLE inconnue décodée, historique dans `fichiers` : abandonnées avec Berry ; elles demanderaient du C++ dans le
  firmware.
- Meilleur calcul de distance : la voie C (mesures brutes rejouées sur le PC) reste possible, sans plan destinataire.
- Code de l'essai : gardé dans `git stash` et la branche locale `essai-berry` jusqu'à ce que l'utilisateur demande de les
  supprimer.
