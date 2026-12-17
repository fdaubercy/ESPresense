"""Table de partitions d'un module : python -m outils_espresense.partitions [--port 8650]

Guide : outils_docs/guides_outils/partitions.md. Une page (page.html) qui regle et ecrit
modules/<etage>/<local>/partitions.csv ; aucun flash n'est lance d'ici. Ce PC seulement (Acces local), meme garde HTTP
que l'annuaire (GestionBase). Les regles sont dans commun/partitions.py ; la page affiche ce que POST /essai renvoie.
"""
import argparse, threading
from dataclasses import asdict
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from outils_espresense.annuaire import presence, registre
from outils_espresense.annuaire.acces import Acces
from outils_espresense.annuaire.serveur import GestionBase, _Serveur, port_valide
from outils_espresense.commun import partitions as regles
from outils_espresense.commun.cenv import trouver_cenv
from outils_espresense.commun.idf import DEPOT
from outils_espresense.configurateur.ecriture import differentiel, ecrire, empreinte

PORT = 8650
NOM = 'Partitions'  # = OutilPage.nom de registre.OUTILS_PAGE (fiche de presence)
TAILLE_MAX = 4096
AJOUTS_MAX = 8
PAGE = Path(__file__).with_name('page.html')
AMONT = 'partitions_singleapp.csv'
DEPLACE = ("spiffs change de place : « flash --cable » refusera si la carte l'a ailleurs, car réglages et Wi-Fi seraient "
           "perdus. Il faudra alors « flash --premier », puis « wifi » et « regle --mdp ».")


def etat(racine: Path, env: str) -> dict:
    """Table en place : celle du module, ou celle de l'amont (aussi quand partitions.csv est illisible : `erreur`)."""
    chemin = trouver_cenv(env, racine).parent / regles.NOM_FICHIER
    amont = regles.lire_csv((Path(racine) / AMONT).read_text(encoding='utf-8'))
    texte = chemin.read_bytes().decode('utf-8', 'replace') if chemin.is_file() else None
    erreur = table = None
    try:
        table = regles.table_module(chemin.parent, Path(racine) / AMONT)
    except ValueError as e:
        erreur = str(e)
    binaire = Path(racine) / 'build' / env / 'espresense.bin'
    return {'chemin': chemin, 'amont': amont, 'texte': texte, 'erreur': erreur, 'table': table or amont,
            'binaire_ko': -(-binaire.stat().st_size // regles.KO) if binaire.is_file() else 0}


def lire_forme(d: dict) -> dict:
    """{"flash_mo", "app_ko", "ajouts"} de la requete, types verifies (ValueError) ; les regles sont dans composer."""
    entier = lambda v: type(v) is int and 0 <= v <= 65536  # type() : un booleen n'est pas une taille
    ajouts = d.get('ajouts')
    if not (entier(d.get('flash_mo')) and entier(d.get('app_ko')) and isinstance(ajouts, list)
            and len(ajouts) <= AJOUTS_MAX and all(
                isinstance(a, dict) and isinstance(a.get('nom'), str) and isinstance(a.get('sous_type'), str)
                and entier(a.get('taille_ko')) for a in ajouts)):
        raise ValueError(f'flash_mo, app_ko et ajouts ({AJOUTS_MAX} au plus) attendus')
    return {'flash_mo': d['flash_mo'], 'app_ko': d['app_ko'],
            'ajouts': [{k: a[k] for k in ('nom', 'sous_type', 'taille_ko')} for a in ajouts]}


def proposer(racine: Path, e: dict, forme: dict) -> dict:
    """Ce que donnerait l'ecriture ; "action" = rien, ecrire ou supprimer (table redevenue celle de l'amont)."""
    amont, pas = e['amont'], regles.PAS // regles.KO
    app_max, ajouts_max = regles.bornes(amont, **forme)
    r = {'table': [], 'csv': '', 'diff': '', 'action': 'rien', 'alertes': [], 'erreur': None,
         'app_min': max(amont[2].taille // regles.KO, -(-e['binaire_ko'] // pas) * pas), 'app_max': app_max,
         'ajouts_max': ajouts_max, 'empreinte': empreinte(e['texte'] or '')}
    try:
        table = regles.composer(amont, **forme)
        if table != amont and forme['app_ko'] < e['binaire_ko']:  # revenir a l'amont : le build controlera la taille
            raise ValueError(f"applications : le dernier binaire fait {e['binaire_ko']} Ko")
    except ValueError as err:
        return {**r, 'erreur': str(err)}
    r['table'] = [{k: v for k, v in asdict(p).items() if k != 'type'} for p in table]
    r['csv'] = regles.texte_csv(table)
    if table == amont:
        r['action'] = 'supprimer' if e['texte'] is not None else 'rien'
    elif e['texte'] is None or e['erreur'] or table != e['table']:
        r['action'] = 'ecrire'
    if r['action'] != 'rien':
        rel = e['chemin'].relative_to(racine).as_posix()
        r['diff'] = differentiel(regles.texte_csv(amont) if e['texte'] is None else e['texte'], r['csv'],
                                 AMONT if e['texte'] is None else rel, AMONT if r['action'] == 'supprimer' else rel)
    if table[5].debut != amont[5].debut or table[5].debut != e['table'][5].debut:
        r['alertes'].append(DEPLACE)
    return r


def cree(port: int, racine: Path = DEPOT) -> _Serveur:
    acces = Acces(port, local=True)
    verrou = threading.Lock()  # deux /ecris simultanes : l'empreinte est relue sous le verrou

    class Gestion(GestionBase):
        def lire_etat(self, env) -> dict | None:
            """None si la reponse (400, 404) est deja envoyee."""
            try:
                if not isinstance(env, str):
                    raise ValueError('env attendu')
                return etat(racine, env)
            except FileNotFoundError:
                self.repondre(404, {'erreur': 'module introuvable'})
            except ValueError as e:
                self.repondre(400, {'erreur': str(e)})
            return None

        def do_GET(self):
            if not acces.controle(self):
                return
            url = urlsplit(self.path)
            if url.path == '/':
                return self.repondre(200, PAGE.read_bytes(), 'text/html; charset=utf-8')
            if url.path == '/modules':
                return self.repondre(200, registre.modules(racine))
            if url.path == '/table':
                e = self.lire_etat(parse_qs(url.query).get('env', [''])[0])
                if e is None:
                    return
                return self.repondre(200, {
                    'amont': e['texte'] is None, 'forme': regles.decomposer(e['amont'], e['table']),
                    'erreur': e['erreur'], 'binaire_ko': e['binaire_ko'], 'empreinte': empreinte(e['texte'] or ''),
                    'flashs': regles.FLASHS, 'sous_types': regles.SOUS_TYPES})
            self.repondre(404, {'erreur': 'introuvable'})

        def do_POST(self):
            d = self.lire_post(acces, TAILLE_MAX)
            if d is None:
                return
            chemin = urlsplit(self.path).path
            if chemin not in ('/essai', '/ecris'):
                return self.repondre(404, {'erreur': 'introuvable'})
            try:
                forme = lire_forme(d)
            except ValueError as e:
                return self.repondre(400, {'erreur': str(e)})
            with verrou:
                e = self.lire_etat(d.get('env'))
                if e is None:
                    return
                r = proposer(racine, e, forme)
                if chemin == '/essai':
                    return self.repondre(200, r)
                if r['erreur']:
                    return self.repondre(400, r)
                if d.get('empreinte') != r['empreinte']:
                    return self.repondre(409, {**r, 'erreur': 'fichier modifié depuis sa lecture : recharger la page'})
                try:
                    if r['action'] == 'ecrire':
                        ecrire(e['chemin'], r['csv'], None)
                    elif r['action'] == 'supprimer':
                        e['chemin'].unlink()
                except OSError as err:
                    return self.repondre(500, {**r, 'erreur': f'écriture impossible : {err}'})
            self.repondre(200, r)

    return _Serveur(('127.0.0.1', port), Gestion)


def main(argv: list | None = None) -> int:
    p = argparse.ArgumentParser(description='Table de partitions des modules (guide : outils_docs/guides_outils/partitions.md)')
    p.add_argument('--port', type=port_valide, default=PORT)
    a = p.parse_args(argv)
    try:
        srv = cree(a.port)
    except OSError:
        print(f'Port {a.port} deja pris (partitions deja lance ?) : http://127.0.0.1:{a.port}/')
        return 1
    presence.ecrire_fiche(presence.dossier_presence(presence.dossier_donnees()), NOM, a.port)
    print(f'Partitions -> http://127.0.0.1:{a.port}/', flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        srv.server_close()
    return 0
