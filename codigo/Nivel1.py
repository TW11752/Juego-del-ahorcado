def jugar_nivel1():
#para organizar el codigo en diferentes archivos y funciones se utiliza la funcion def para definir las funciones que contiene la logica del juego.
    palabra = "CASA"
    letras_adivinadas = []
    intentos = 5
#se define la funcion jugar_nivel1 que contiene la logica del juego del ahorcado para el nivel 1.
    print("NIVEL 1 - FACIL")
#el bucle while se ejecuta mientras el jugador tenga intentos restantes.
    while intentos > 0:

        progreso = ""
#la variable progreso se utiliza para mostrar al jugador el progreso que ha hecho en adivinar la palabra secreta.
        for letra in palabra:
            if letra in letras_adivinadas:
                progreso += letra + " "
            else:
                progreso += "_ "
#se muestra el progreso del jugador, las letras adivinadas y los intentos restantes.
        print("Palabra:", progreso)
        print("Intentos restantes:", intentos)

        if all(letra in letras_adivinadas for letra in palabra):
            print("¡FELICIDADES! GANASTE EL NIVEL 1.")
            break
#esta parte indica que el jugador ha ganado el nivel 1 si adivina todas las letras de la palabra.
        letra = input("Ingresa una letra: ").strip().upper()

        if len(letra) != 1 or letra  < 'A' or letra > 'Z':
            print("Error: ingresa solamente una letra.")
            continue
#esta parte es la validacion de la letra ingresada por el jugador, si no es una letra valida, se le pide que ingrese otra letra.
        if letra in letras_adivinadas:
            print("Ya ingresaste esa letra. Intenta otra.")
            continue

        letras_adivinadas.append(letra)
#esta parte agrega la letra ingresada por el jugador a la lista de letras adivinadas.
        if letra in palabra:
            print("¡Correcto! La letra pertenece a la palabra.")
        else:
            intentos -= 1
            print("Incorrecto. Perdiste un intento.")

    if intentos == 0:
        print("GAME OVER.")
        print("La palabra secreta era:", palabra)

    input("Presiona ENTER para regresar al menu...")
#esta parte del codigo contiene el nivle 1 del juego del ahorcado.