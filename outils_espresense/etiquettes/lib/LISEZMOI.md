# qr-code-styling : bibliothèque de dessin des QR codes

Utilisée par la page des étiquettes QR (`outils_espresense/etiquettes/page.html`, port 8630). Copie locale, jamais
chargée d'un CDN. Reprise du fork Tasmota (`outils_docs/etiquettes_qr/lib/`, commit 860aa21ae) le 2026-12-15, depuis
l'objet git (`git -C ../Tasmota show HEAD:outils_docs/etiquettes_qr/lib/qr-code-styling.min.js`).

| | |
|---|---|
| Paquet | npm `qr-code-styling` 1.9.2 |
| Licence | MIT, Copyright (c) 2019 Denys Kozak : `LICENSE-qr-code-styling.txt` (à garder avec le fichier) |
| sha256 du `.js` (fins de ligne LF) | `429de523c7563fc0647e618f5a8ea567d5a16412a13ef5d6a082b4502f5a54f9` (banc `test_lib_intacte`) |

Règle d'encodage (vérifiée côté Tasmota le 2026-11-12) : la bibliothèque n'écrit pas d'UTF-8, elle garde
`255 & charCodeAt`. La page lui donne les octets UTF-8 et force le mode octet :
`data: String.fromCharCode(...new TextEncoder().encode(texte))`, `qrOptions: {mode: "Byte", errorCorrectionLevel: "M"}`.
Sans cela, le dessin ne correspond plus aux octets comptés par `verdict.py`.
