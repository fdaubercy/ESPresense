---
chantier: syslog
titre: Journaux des modules vers le serveur syslog (port 8640)
objectif: Les journaux de chaque module arrivent dans le serveur syslog de la maison sans modifier le firmware
statut: clos
cree: 2026-12-13
maj: 2026-12-16
famille: outils
parent: annuaire
liens: contributions-amont
spec: 2026-12-13-squelette-depot-design.md
---
# Journaux des modules vers le serveur syslog (port 8640)

> Pour l'agent qui exécute : skill superpowers:executing-plans ; test d'abord (rouge observé), code, test vert, commit.
> Modèle : les étiquettes QR (`tasks/plans/etiquettes-qr.md`, Contexte ; `outils_espresense/etiquettes/serveur.py`).

## Contexte

But : `python -m outils_espresense.syslog` se connecte au miroir TCP 6053 de chaque module du dépôt (`main/Logger.cpp`,
`tcpTask`) et renvoie chaque ligne en syslog UDP vers le serveur de Tasmota, qui l'affiche sur sa page 7200 et l'écrit
dans son journal. L'annuaire le lance et l'arrête depuis une tuile.

Décisions (2026-12-16) :
- **Récepteur : la page de Tasmota telle quelle** (choix de l'utilisateur). Aucun fichier du dépôt Tasmota n'est touché.
  Un module y est filtrable par son env ; la page ne lui donne pas de lieu (elle ne connaît que les cartes de son dépôt).
- **Lancement à la demande** (choix de l'utilisateur), sur ce PC. Ce qu'un module écrit pendant que le relais ou le
  serveur syslog est arrêté est perdu : pas de tampon, pas de rejeu.
- **Destination : ce PC, port `SYS_LOG_PORT` de Tasmota** (514 aujourd'hui), lu au lancement comme le fait le serveur
  syslog. Le relais n'écoute jamais ce port.
- **Trame** RFC 5424 : `<PRI>1 - <env> espresense - - - <ligne>`, PRI = 128 + sévérité (local0). Horodatage `-` : la
  page date à la réception. Trame vérifiée avec `analyse()` de Tasmota le 2026-12-16.
- **Sévérité** d'après le début de la ligne : `E (` et `[ERROR]` 3, `W (` 4, `I (` 6, `D (` et `V (` 7, sinon 6.
- **Un miroir n'a qu'un client**, le dernier connecté chasse le précédent. Après toute coupure ou tout échec, le relais
  attend 30 s avant de revenir : sans ce délai, il se battrait en boucle avec un autre lecteur. Le port 8640, pris en
  exclusif, interdit un second relais sur ce PC.
- **Module qui redémarre sans fermer la connexion** : keepalive TCP (`SIO_KEEPALIVE_VALS`, 30 s puis toutes les 5 s),
  sinon la lecture resterait bloquée.
- **Récepteur absent** : socket UDP connectée, non bloquante ; après chaque `send`, un `recv` lève
  `ConnectionResetError` si personne n'écoute (essai du 2026-12-16 sur ce PC). `send` seul ne dit rien.
- **Console et page d'état** : env, état et comptes seulement. Jamais une ligne relayée (elle peut porter
  l'identifiant d'un téléphone, et la console du lanceur n'a pas de rotation), jamais une IP.
- **Page d'état minimale** sur 8640 (texte brut) : la tuile de l'annuaire marche sans changer l'annuaire.
- Débit mesuré sur la cuisine : 1 ligne de 93 caractères en 20 s.
- Bibliothèque standard seulement ; fichiers sous 500 lignes.
- Commits : un seul `/graphify --update`, à la clôture (A4) ; commits de lot avec `SANS_GRAPHIFY=1` (accord de
  l'utilisateur, 2026-12-16). Plan validé le 2026-12-16, exécution dans la session.

Écarté (YAGNI) : lieu dans la page de Tasmota, option d'adresse du récepteur, choix des modules, démarrage automatique,
relais sur un Pi, syslog natif dans le firmware (plan `contributions-amont`).

Interfaces (noms fixés pour tout le plan) :
- `outils_espresense/syslog/relais.py` : `PORT_JOURNAL = 6053`, `ATTENTE = 30`,
  `LIGNE_MAX = 1024` (octets) ;
  `severite(ligne: str) -> int` ; `trame(env: str, ligne: str) -> bytes` ;
  `decouper(tampon: bytes) -> tuple[list[str], bytes]` (lignes complètes sans `\r` ni lignes vides, décodées
  `errors='replace'`, puis le reste ; un reste de plus de `LIGNE_MAX` octets sort en une ligne finie par ` [coupe]`) ;
  `class Relais(env: str, adresse: Callable[[], str], recepteur: tuple, port=PORT_JOURNAL, attente=ATTENTE)` avec
  `boucler(arret: threading.Event) -> None` et `etat() -> dict` (`{"env", "etat", "lignes", "derniere", "recepteur"}`,
  `etat` : `premier essai | connecte | coupe | injoignable | sans adresse`, `derniere` : heure ou `None`, `recepteur` : `False` si
  absent). `adresse()` est rappelée à chaque connexion et lève `KeyError` si l'adresse est vide ou illisible.
- `outils_espresense/syslog/serveur.py` : `PORT = 8640`, `NOM = 'Relais syslog'` ; `adresse_de(env: str, racine: Path,
  ini: Path) -> str` (`lire_cenv`, `charger_valeurs`, `resoudre`) ; `cree(port: int, relais: list) -> _Serveur`, route
  `GET /` ; `main(argv) -> int` (`--port`) : un fil `daemon` par module de `registre.modules`.
- `registre.OUTILS_PAGE` : `OutilPage('syslog', 'Relais syslog', 'Envoyer les journaux des modules au serveur syslog '
  '(page 7200 de Tasmota)', 'outils_espresense.syslog', 8640)`.

Bancs : `python -m unittest discover -s outils_espresense/tests -t .` (215 tests verts avant ce plan). Faux miroir dans
`tests/faux_journal.py`, fidèle à `Logger.cpp` : `listen(1)`, une nouvelle connexion ferme l'ancienne, envoi non
bloquant. Faux récepteur : socket UDP sur un port éphémère. `attente` courte et ports injectés.

Points d'attention (Review Focus) :
1. Un autre lecteur prend le 6053 : le relais attend son délai, pas de bataille (A1).
2. Serveur syslog lancé après le relais, ou arrêté puis relancé : les lignes suivantes passent, sans relancer (A1).
3. Un module injoignable ou sans adresse n'empêche pas les autres d'être relayés (A3).
4. Ligne coupée entre deux paquets TCP, ou sans fin de ligne : ni perte, ni tampon qui grossit (A1).
5. Aucune IP ni ligne relayée dans la console ou la page d'état (A3).

## A1 : Cœur du relais

Produit : `outils_espresense/syslog/__init__.py` (vide), `relais.py`, `outils_espresense/tests/faux_journal.py`.

- [x] Banc `tests/test_syslog_relais.py`, fonctions pures : `test_severite` (les sept cas du Contexte) ; `test_trame`
  (octets exacts : `trame('esp32s3-rdc-cuisine', 'E (12) wifi: é')` = `b'<131>1 - esp32s3-rdc-cuisine espresense - - - '
  b'E (12) wifi: \xc3\xa9'`) ; `test_decouper` (deux lignes `\r\n` et un reste ; `é` coupé entre deux appels ; octet
  invalide remplacé ; reste de 1025 octets rendu avec ` [coupe]`). Rouge, code, vert. - preuve : outils_espresense/tests/test_syslog_relais.py, rouge (module absent) puis 4 tests OK ; outils_espresense/syslog/relais.py
- [x] Banc, `Relais` contre le faux miroir : `test_relaye` (2 lignes reçues en UDP, `lignes == 2`, `etat == 'connecte'`) ;
  `test_reconnexion` (le miroir ferme : `coupe`, puis reconnecté et relayé) ; `test_pas_de_bataille` (un second client
  chasse le relais, aucune reconnexion avant `attente`) ; `test_injoignable` ; `test_sans_adresse` (`KeyError`) ;
  `test_recepteur_absent_puis_revenu` (`recepteur` `False`, puis `True` et ligne reçue ; un seul message par
  changement) ; `test_arret` (`boucler` rend la main en moins de 2 s). Rouge, code, vert. - preuve : même fichier, 7 tests ; un rouge utile (état initial « injoignable » affiché avant tout essai, remplacé par « premier essai »), puis 11 tests OK trois fois de suite
- [x] Commit `feat: relais du journal TCP des modules vers syslog`. - preuve : commit 56d0625

## A2 : Récepteur
- [x] Reprendre ou non la page syslog de Tasmota (filtre par lieu) ; décision avec l'utilisateur. - preuve : réponse du 2026-12-16, « Page Tasmota telle quelle » et « À la demande », notée dans le Contexte

## A3 : Commande, état et tuile de l'annuaire

Produit : `serveur.py`, `__main__.py`, entrée de `registre.OUTILS_PAGE`.

- [x] Banc `tests/test_syslog_serveur.py` : `test_etat` (deux relais, un connecté et un injoignable : une ligne chacun,
  texte brut, sans IP) ; `test_recepteur_absent` (la page dit de lancer le serveur syslog de Tasmota) ;
  `test_host_reseau` et `test_autre_origine` (403) ; `test_adresse_de` (référence `@secret:` résolue ; `adresse =` vide
  et `valeurs.ini` en octets non UTF-8 : `KeyError`) ; `test_console_muette` (sortie de `main` : ni IP, ni texte d'une
  ligne relayée) ; `test_port_pris` (code 1, aucune connexion au miroir) ; `test_nom_lie` (`OUTILS_PAGE` `syslog` =
  `NOM`, `PORT`, module). Rouge, code, vert. Le port est pris avant de lancer les fils. - preuve : outils_espresense/tests/test_syslog_serveur.py, rouge (module absent) puis 9 tests OK ; outils_espresense/syslog/serveur.py
- [x] Suite complète verte, puis commit `feat: relais syslog dans l'annuaire (port 8640)`. - preuve : suite 235 tests OK (2026-12-16) ; commit 8210a80

## A3b : Bouton du serveur syslog dans l'annuaire

Demande de l'utilisateur du 2026-12-16 (« il faudrait un bouton pour le démarrer d'ici »), après un premier essai où la
page 7200 était arrêtée. Produit : `outils_espresense/syslog/recepteur.py` (`PORT = 7200`,
`NOM = 'Serveur syslog (Tasmota)'`, `main(argv, script=SCRIPT) -> int`), entrée `serveur-syslog` de `OUTILS_PAGE`. Le
script de Tasmota est lancé tel quel avec `--http <port> --journal --local --sans-navigateur`.

- [x] Banc `tests/test_syslog_recepteur.py` (faux script : options exactes, fiche déposée une fois la page ouverte,
  échec transmis, déjà lancé ailleurs, dépôt Tasmota absent, nom lié). Rouge, code, vert. - preuve : outils_espresense/tests/test_syslog_recepteur.py, rouge (module absent) puis 5 tests OK
- [x] Essai réel par un annuaire d'essai : lancer, lien, lignes de la cuisine, arrêter. - preuve : essai du 2026-12-16, tuile « marche » avec le lien 7200, 4 lignes de esp32s3-rdc-cuisine reçues, port 7200 fermé après l'arrêt ; « les deux tuiles marchent » (utilisateur, même jour)
- [x] Commit `feat: bouton du serveur syslog dans l'annuaire`. - preuve : commit d4d3a29

## A4 : Essai réel, guide et clôture

- [x] Essai réel : serveur syslog de Tasmota et relais lancés, `GET http://127.0.0.1:7200/modules` montre
  `esp32s3-rdc-cuisine` avec `nb` > 0. Arrêt et relance du serveur syslog : le compte repart sans toucher au relais.
  Comptes seulement dans `modules/rdc/cuisine/journal.md`, jamais le texte d'une ligne. - preuve : modules/rdc/cuisine/journal.md, ligne du 2026-12-16 04:08 ; `/modules` du serveur syslog : 2 lignes reçues, puis 2 autres après son arrêt et sa relance, page 8640 « Serveur syslog absent » entre les deux
- [x] Tuile de l'annuaire : lancer, ouvrir, arrêter (à vous), et les lignes de la cuisine lues sur la page 7200. - preuve : « oui c bon » de l'utilisateur le 2026-12-16 ; relais lancé par l'annuaire, 2 lignes de esp32s3-rdc-cuisine comptées sur 7200 et sur 8640
- [x] Guide `outils_docs/guides_outils/syslog.md` (lancement, un seul lecteur du 6053, ce qui est perdu, délai de 30 s) ;
  ligne dans `outils_docs/INDEX.md`, renvoi dans `annuaire.md`, § 8 de `REPRISES_DEPOTS_VOISINS.md` à jour. - preuve : outils_docs/guides_outils/syslog.md ; ligne « Lire le journal d'un module » de outils_docs/INDEX.md ; annuaire.md:25-26 ; REPRISES_DEPOTS_VOISINS.md:232-234
- [x] Relecture finale (agent Opus) et corrections ; suite complète verte. - preuve : relecture de 389ed5d..8210a80 et d'A3b (0 critique, 1 important, 10 mineurs) ; corrigés : « absent » affiché à tort (test_recepteur_absent, test_recepteur_absent_module_parti, rouges puis verts), port 7200 pris par un autre programme (test_deja_lance_ailleurs, idem), deux bancs fragiles, banc test_un_fil_par_module, guide ; suite 242 tests OK (2026-12-16)
- [x] `/graphify --update`, bilan, `statut: clos`, agent `controleur-secrets`, commit de clôture. - preuve : graphify-out/graph.json (4061 nœuds) ; section Bilan ; commit `docs: cloture du plan syslog` (celui qui porte cette ligne)

## Améliorations restantes
- [x] [projet] Le port UDP suit `SYS_LOG_PORT` du dépôt Tasmota (514 à défaut), au lieu d'être fixe dans le relais. - preuve : outils_espresense/syslog/recepteur.py `port_syslog`, banc test_port_syslog rouge puis vert, suite 243 tests OK (2026-12-16)

## Bilan

- **Ce qui a marché** : décider le récepteur et le lancement avant d'écrire le plan ; vérifier sur ce PC, avant le code,
  la détection d'un récepteur UDP absent et la trame lue par `analyse()` de Tasmota ; un port exclusif et 30 s d'attente
  contre la bataille de lecteurs.
- **Ce qui a raté** : le premier essai de l'utilisateur est tombé sur une page 7200 arrêtée, car le plan laissait le
  serveur syslog à lancer ailleurs (d'où A3b). La page d'état annonçait « absent » d'après un envoi ancien (relecture).
- **Règle retenue** (`tasks/lessons.md`) : un outil qui dépend d'un autre programme se lance avec lui au même endroit ; un
  état connu seulement à l'envoi s'affiche avec sa date ou sa condition.
- **Cases ouvertes** : aucune (le port UDP fixe a été traité le jour même, à la demande de l'utilisateur).
