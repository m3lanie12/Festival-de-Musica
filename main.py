from clases.cantante import Cantante
from clases.banda import Banda
from clases.dj import DJ
from funciones.festival import iniciar_festival

def agregar_artistas():
    tipo = input("¿Qué tipo de artista deseas agregar? (cantante/banda/dj): ").strip().lower()
    nombre = input("Nombre del artista o banda: ")
    genero = input("Género musical: ")
    popularidad = int(input("Nivel de popularidad (1-100): "))

    if tipo == "cantante":
        cancion_mas_popular = input("Canción más popular: ")
        return Cantante(nombre, genero, popularidad, cancion_mas_popular)
    elif tipo == "banda":
        integrantes = int(input("Número de integrantes: "))
        return Banda(nombre, genero, popularidad, integrantes)
    elif tipo == "dj":
        estilo = input("Estilo de música: ")
        return DJ(nombre, genero, popularidad, estilo)  
    else:
        print("Tipo de artista no válido.")
        return None
    
def main():
    lista_artistas = []

    while True:
        print("\nMENU PARA EL FESTIVAL MUSICAL")
        print("1. Agregar artista")
        print("2. Eliminar artista")
        print("3. Iniciar festival")
        print("4. Mostrar lista de artistas")
        print("5. Salir")
        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            artista = agregar_artistas()
            if artista:
                lista_artistas.append(artista)
                print(f"Artista {artista.nombre} agregado al festival.")
        elif opcion == "2":
            if lista_artistas:
                print("n\Lista de artistas:")
                for i, artista in enumerate(lista_artistas):
                    print(f"{i + 1}. {artista.nombre} ({artista.genero})")
                indice = int(input("Ingresa el número del artista a eliminar: ")) 
                if 1 <= indice <= len(lista_artistas):
                    eliminado = lista_artistas.pop(indice - 1)
                    print(f"Artista {eliminado.nombre} eliminado del festival.")
                else:
                    print("Número inválido.")
            else:
                print("No hay artistas registrados.")
        elif opcion == "3":
            if lista_artistas:
                iniciar_festival(lista_artistas)
            else:
                print("No hay artistas registrados para iniciar el festival.")
        elif opcion == "4":
            if lista_artistas:
                print("\nLista de artistas registrados:")
                for artista in lista_artistas:
                    print(f"- {artista.nombre} ({artista.genero})")
            else:
                print("No hay artistas registrados.")
        elif opcion == "5":
            print("Saliendo del festival. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Por favor, intenta de nuevo.")

if __name__ == "__main__":
    main()