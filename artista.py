class Artista:
    def __init__(self, nombre, genero, popularidad):
        self.nombre = nombre
        self.genero = genero
        self.popularidad = popularidad

    def presentarse(self):
        print(f"Hola, soy {self.nombre}, un artista de {self.genero}.")

    def actuar(self):
        pass            # Método a implementar en subclases

    def despedirse(self):
        print(f"Gracias por escucharme, soy {self.nombre}. Hasta la próxima :D.")