# Cherche des secrets dans ce qui part en clair, sans jamais afficher de valeur (fichier:ligne et nature seulement).
# Adapte de serveurs-pi/scripts/secrets/scan.py. Valeurs : secrets/valeurs.ini (section [valeurs]) et, s'il est present,
# ../serveurs-pi/secrets/valeurs-connues.txt (meme cle git-crypt, memes secrets de la maison).
# Usage :
#   python scripts/secrets/scan.py             fichiers en clair de l'arbre (suivis ou non ignores)
#   python scripts/secrets/scan.py --index     contenu indexe (hook pre-commit) + en-tete GITCRYPT des fichiers proteges
#   python scripts/secrets/scan.py <chemins>   ces fichiers seulement
# Code 1 si quelque chose est trouve, 2 si secrets/valeurs.ini manque.
import configparser, os, re, subprocess, sys

DEPOT = os.environ.get('SCAN_DEPOT') or os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
VALEURS = os.path.join(DEPOT, 'secrets', 'valeurs.ini')
VOISIN = os.path.join(DEPOT, '..', 'serveurs-pi', 'secrets', 'valeurs-connues.txt')
LONGUEUR_MIN = 6  # en dessous (port 1883...), trop de faux positifs
MOTIFS = [('clé Google', r'AIza[0-9A-Za-z_-]{35}'), ('jeton Telegram', r'\b\d{8,10}:[A-Za-z0-9_-]{35}\b'),
          ('clé privée', r'-----BEGIN [A-Z ]*PRIVATE KEY-----'), ('empreinte bcrypt', r'\$2[aby]\$\d\d\$[./A-Za-z0-9]{53}'),
          ('empreinte de mot de passe', r'\$[1567]\$[^\s:$]{1,16}\$[./A-Za-z0-9+=]{20,}')]
MOTIFS = [(n, re.compile(r)) for n, r in MOTIFS]


def git(*a, entree=None):
    return subprocess.run(['git', '-C', DEPOT, *a], capture_output=True, input=entree).stdout


def proteges(chemins):
    # chemins par l'entree standard : en arguments, des milliers de fichiers depassent la ligne de commande de Windows
    if not chemins: return set()
    champs = git('check-attr', '--stdin', '-z', 'filter', entree='\0'.join(chemins).encode() + b'\0').decode('utf-8', 'replace').split('\0')
    return {champs[i] for i in range(0, len(champs) - 2, 3) if champs[i + 2] == 'git-crypt'}


def valeurs_connues():
    lues = configparser.ConfigParser(interpolation=None)
    lues.read(VALEURS, encoding='utf-8')
    vals = [v.strip() for v in lues['valeurs'].values()] if lues.has_section('valeurs') else []
    if os.path.exists(VOISIN) and not os.environ.get('SCAN_SANS_VOISIN'):
        vals += open(VOISIN, encoding='utf-8').read().splitlines()
    return [v for v in vals if len(v) >= LONGUEUR_MIN]


def main(args):
    if not os.path.exists(VALEURS):
        print('secrets/valeurs.ini absent (depot verrouille ? git-crypt unlock)'); return 2
    valeurs = valeurs_connues()
    index = '--index' in args
    explicites = [a for a in args if not a.startswith('--')]
    if explicites: chemins = explicites
    elif index: chemins = git('diff', '--cached', '--name-only', '--diff-filter=ACMR', '-z').decode().split('\0')
    else: chemins = git('ls-files', '-co', '--exclude-standard', '-z').decode().split('\0')
    chemins = [c for c in chemins if c]
    proteges_ = proteges(chemins)
    trouve = 0
    for c in chemins:
        if c in proteges_:
            # un fichier protege n'est jamais lu en clair ; dans l'index il doit etre chiffre
            if index and git('cat-file', '-p', ':' + c)[:10] != b'\0GITCRYPT\0':
                print(f"{c} : NON CHIFFRÉ dans l'index alors que .gitattributes le protège"); trouve += 1
            continue
        data = git('cat-file', '-p', ':' + c) if index else open(os.path.join(DEPOT, c), 'rb').read()
        if b'\0' in data[:8192]: continue
        for n, ligne in enumerate(data.decode('utf-8', 'replace').splitlines(), 1):
            natures = ['valeur secrète connue' for v in valeurs if v in ligne][:1] + [nom for nom, rx in MOTIFS if rx.search(ligne)]
            for nature in natures:
                print(f'{c}:{n} : {nature}'); trouve += 1
    print(f'{len(chemins)} fichier(s) examiné(s), {trouve} trouvaille(s)' + ('' if trouve else ' : rien en clair'))
    return 1 if trouve else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
