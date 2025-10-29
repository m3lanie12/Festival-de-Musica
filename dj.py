from clases.artista import Artista

class DJ(Artista):
    def __init__(self, nombre, genero, popularidad, estilo):
        super().__init__(nombre, genero, popularidad)
        self.estilo = estilo

    def actuar(self):
        print(f"{self.nombre} mezcla música de estilo {self.estilo}, descontrolando a la pipol.")