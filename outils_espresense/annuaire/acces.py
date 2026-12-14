"""Acces a l'annuaire : ce PC sans jeton, un autre appareil du reseau avec jeton.

Porte de WLED/outils_wled/commun/acces_web.py (:111-124, :234-241, :280-297, :357-397), sans jeton commun ni barre.
- Ce PC : Host doit nommer la boucle locale et notre port (parade au DNS rebinding).
- Autre appareil : jeton tire a chaque demarrage, donne par ?jeton= puis pose en cookie HttpOnly SameSite=Strict et
  retire de l'adresse (historique, Referer) ; 403 sinon.
- POST : origine absente, locale, ou (client a jeton) celle de l'hote vise.
"""
import hmac, secrets, socket
from urllib.parse import parse_qsl, urlencode, urlsplit

PAGE_REFUSEE = ('<!doctype html><html lang=fr><meta charset=utf-8><title>Accès refusé</title>'
                '<p>Accès refusé : ouvrez le lien avec jeton affiché par l\'annuaire sur le PC.</p>').encode('utf-8')


def est_local(adresse) -> bool:
    """Adresse cliente de ce PC (boucle locale IPv4, IPv6, ou IPv4 projetee en IPv6)."""
    ip = str(adresse[0] if isinstance(adresse, tuple) else adresse)
    if ip.startswith('::ffff:'):
        ip = ip[7:]
    return ip.startswith('127.') or ip == '::1'


def ips_reseau() -> list:
    try:
        ips = {i[4][0] for i in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET)}
    except OSError:
        return []
    return sorted(ip for ip in ips if not ip.startswith(('127.', '169.254.', '0.')))


def _port(handler) -> int:
    return handler.server.server_address[1]


class Acces:
    def __init__(self, port: int, local: bool = False):
        self.port = int(port)
        self.local = bool(local)
        self.hote = '127.0.0.1' if self.local else '0.0.0.0'
        self.jeton = secrets.token_urlsafe(18)
        self.cookie = f'jeton_{self.port}'  # les cookies ignorent le port : un nom par outil

    def liens_reseau(self) -> list:
        return [] if self.local else [f'http://{ip}:{self.port}/?jeton={self.jeton}' for ip in ips_reseau()]

    def _jeton_valide(self, donne) -> bool:
        return isinstance(donne, str) and hmac.compare_digest(donne.encode('utf-8'), self.jeton.encode('utf-8'))

    def _jeton_cookie(self, handler):
        for morceau in (handler.headers.get('Cookie', '') or '').split(';'):
            nom, _, valeur = morceau.strip().partition('=')
            if nom == self.cookie:
                return valeur
        return None

    def _refuse(self, handler) -> bool:
        handler.close_connection = True  # corps non lu : la connexion ne doit pas resservir
        handler.send_response(403)
        handler.send_header('Content-Type', 'text/html; charset=utf-8')
        handler.send_header('Content-Length', str(len(PAGE_REFUSEE)))
        handler.end_headers()
        handler.wfile.write(PAGE_REFUSEE)
        return False

    def controle(self, handler) -> bool:
        """En tete de do_GET / do_POST. True : continuer ; False : reponse deja envoyee (403 ou 303)."""
        if est_local(handler.client_address):
            p = _port(handler)
            hote = (handler.headers.get('Host', '') or '').strip().lower()
            return hote in {f'127.0.0.1:{p}', f'localhost:{p}', f'[::1]:{p}'} or self._refuse(handler)
        url = urlsplit(handler.path)
        params = parse_qsl(url.query, keep_blank_values=True)
        donne = dict(params).get('jeton')
        if self._jeton_valide(donne) and handler.command == 'GET':
            reste = urlencode([(k, v) for k, v in params if k != 'jeton'])
            handler.send_response(303)
            handler.send_header('Location', url.path + ('?' + reste if reste else ''))
            handler.send_header('Set-Cookie', f'{self.cookie}={self.jeton}; HttpOnly; SameSite=Strict; Path=/')
            handler.send_header('Content-Length', '0')
            handler.end_headers()
            return False
        if self._jeton_valide(donne) or self._jeton_valide(self._jeton_cookie(handler)):
            return True
        return self._refuse(handler)

    def origine_autorisee(self, handler) -> bool:
        """Origines admises pour un POST : jamais le Host d'un client de ce PC (le DNS rebinding le controle)."""
        p = _port(handler)
        admises = {f'http://127.0.0.1:{p}', f'http://localhost:{p}'}
        if not est_local(handler.client_address) and handler.headers.get('Host'):
            admises.add(f'http://{handler.headers["Host"]}')
        origine = handler.headers.get('Origin', '')
        return not origine or origine in admises
