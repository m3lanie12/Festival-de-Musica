from clases.artista import Artista

class Banda(Artista):
    def __init__(self, nombre, genero, popularidad, integrantes):
        super().__init__(nombre, genero, popularidad)
        self.integrantes = integrantes


    def actuar(self):
        print(f"La banda {self.nombre} está tocando con sus {self.integrantes} integrantes un poderoso concierto.")

