"""Ecriture du .cenv par le configurateur : ligne a ligne, jamais ConfigParser.write (il efface les commentaires).

Textes lus et ecrits sans traduction des fins de ligne (newline='') : la copie de travail Windows est en CRLF, une
ecriture en LF changerait chaque ligne du fichier.
"""
import difflib, hashlib, os, re, tempfile
from pathlib import Path

from outils_espresense.commun.cenv import lire_cenv

RETIRABLES = ('compilation', 'reglages')  # en [module] et [wifi], une cle absente de la requete est gardee (adresse)


def lire(chemin: Path) -> str:
    with open(chemin, encoding='utf-8', newline='') as f:
        return f.read()


def _nouvelle_ligne(corps: str, valeur: str) -> str:
    """Remplace la valeur entre « = » et le commentaire en ligne (« ; » precede d'un blanc, comme configparser)."""
    prefixe, reste = corps.split('=', 1)
    c = re.search(r'\s;', reste)
    if (reste[:c.start()] if c else reste).strip() == valeur:
        return corps  # valeur inchangee : ligne intacte, alignement compris
    base = f'{prefixe}= {valeur}'
    if not c:
        return base.rstrip()
    colonne = len(prefixe) + 1 + c.end() - 1  # colonne du « ; » d'origine, gardee si la valeur tient avant
    return base + ' ' * max(1, colonne - len(base)) + reste[c.end() - 1:]


def rendre(texte: str, sections: dict) -> str:
    fin = '\r\n' if '\r\n' in texte else '\n'
    sortie, section, restants, debut = [], None, [], 0

    def fermer():  # cles nouvelles en fin de section, avant ses lignes vides
        i = len(sortie)
        while i > debut and not sortie[i - 1].strip():
            i -= 1
        if restants and i and not sortie[i - 1].endswith('\n'):
            sortie[i - 1] += fin
        sortie[i:i] = [f'{k} = {v}'.rstrip() + fin for k, v in restants]

    for ligne in texte.splitlines(keepends=True):
        corps = ligne.rstrip('\r\n')
        entete = re.match(r'\[([^\]]+)\]', corps)
        if entete:
            fermer()
            section = entete.group(1).strip()
            restants = list(sections.get(section, []))
            sortie.append(ligne)
            debut = len(sortie)
            continue
        if section in sections and corps[:1] not in ('', ' ', '\t', ';', '#') and '=' in corps:
            cle = corps.split('=', 1)[0].strip()
            voulu = dict(sections[section])
            if cle in voulu:
                restants = [(k, v) for k, v in restants if k != cle]
                ligne = _nouvelle_ligne(corps, voulu[cle]) + ligne[len(corps):]
            elif section in RETIRABLES:
                continue
        sortie.append(ligne)
    fermer()
    return ''.join(sortie)


def differentiel(avant: str, apres: str, de: str, vers: str) -> str:
    return '\n'.join(difflib.unified_diff(avant.splitlines(), apres.splitlines(), de, vers, lineterm=''))


def empreinte(texte: str) -> str:
    return hashlib.sha256(texte.encode('utf-8')).hexdigest()


def verifier(texte: str, env: str) -> None:
    """Le texte relu par lire_cenv, sous le nom de son env (ValueError sinon)."""
    if not re.fullmatch(r'[\w-]+', env):
        raise ValueError(f'nom d env invalide : {env!r}')
    with tempfile.TemporaryDirectory() as d:
        chemin = Path(d) / f'{env}.cenv'
        with open(chemin, 'w', encoding='utf-8', newline='') as f:
            f.write(texte)
        lire_cenv(chemin)


def ecrire(chemin: Path, texte: str, ancien: Path | None) -> None:
    """Ecriture atomique (fichier voisin puis os.replace) ; `ancien` supprime s'il differe (changement de base)."""
    chemin = Path(chemin)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    temporaire = chemin.with_name(chemin.name + '.tmp')
    try:
        with open(temporaire, 'w', encoding='utf-8', newline='') as f:
            f.write(texte)
            f.flush()
            os.fsync(f.fileno())
        os.replace(temporaire, chemin)
    except OSError:  # pas de .cenv.tmp laisse dans modules/
        temporaire.unlink(missing_ok=True)
        raise
    if ancien is not None and Path(ancien).resolve() != chemin.resolve():
        try:
            Path(ancien).unlink()
        except OSError:  # ancien verrouille : retirer le nouveau rend l'etat d'origine plutot que deux .cenv
            chemin.unlink(missing_ok=True)
            raise
