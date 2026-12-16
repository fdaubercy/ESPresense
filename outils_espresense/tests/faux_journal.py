"""Faux miroir TCP du journal d'un module, comme main/Logger.cpp : un seul client, une nouvelle connexion ferme
l'ancienne, envoi non bloquant (ce qui ne passe pas est perdu)."""
import socket, threading


class FauxJournal:
    def __init__(self):
        self.srv = socket.socket()
        self.srv.bind(('127.0.0.1', 0))
        self.srv.listen(1)
        self.port = self.srv.getsockname()[1]
        self.client, self.connexions = None, 0
        self._verrou = threading.Lock()
        threading.Thread(target=self._accepter, daemon=True).start()

    def _accepter(self):
        while True:
            try:
                c, _ = self.srv.accept()
            except OSError:
                return
            c.setblocking(False)
            with self._verrou:
                if self.client:
                    self.client.close()
                self.client = c
                self.connexions += 1

    def ecrire(self, octets: bytes):
        with self._verrou:
            if self.client:
                try:
                    self.client.send(octets)
                except BlockingIOError:
                    pass
                except OSError:
                    self.client.close()
                    self.client = None

    def couper(self):
        with self._verrou:
            if self.client:
                self.client.close()
                self.client = None

    def fermer(self):
        self.srv.close()
        self.couper()
