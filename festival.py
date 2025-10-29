def iniciar_festival(artistas):
    print("¡El festival musical ha comenzado B)!")
    for artista in artistas:
        artista.presentarse()
        artista.actuar()
        artista.despedirse()
    print("¡El festival musical ha terminado :D!")
    