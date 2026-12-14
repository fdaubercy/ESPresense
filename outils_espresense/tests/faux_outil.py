"""Faux outil a page pour les bancs de l'annuaire : python -m outils_espresense.tests.faux_outil --port N

Sert une page et depose sa fiche de presence, comme le fera un vrai outil a page (configurateur-env).
"""
import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from outils_espresense.annuaire import presence


class Gestion(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        corps = b'<!doctype html><title>Faux outil</title><p>faux outil'
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(corps)))
        self.end_headers()
        self.wfile.write(corps)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--port', type=int, required=True)
    port = p.parse_args().port
    srv = ThreadingHTTPServer(('127.0.0.1', port), Gestion)
    presence.ecrire_fiche(presence.dossier_presence(presence.dossier_donnees()), 'Faux outil', port)  # = OutilPage.nom du banc
    srv.serve_forever()


if __name__ == '__main__':
    main()
