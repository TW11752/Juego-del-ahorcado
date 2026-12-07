def jugar_nivel3():
    
    palabra = "DINOSAURIO"
    letras_adivinadas = []
    intentos = 5

    print("NIVEL 3 - DIFICIL")

    while intentos > 0:

        progreso = ""

        for letra in palabra:
            if letra in letras_adivinadas:
                progreso += letra + " "
            else:
                progreso += "_ "

        print("Palabra:", progreso)
        print("Intentos restantes:", intentos)

        if all(letra in letras_adivinadas for letra in palabra):
            print("¡FELICIDADES! GANASTE EL NIVEL 3.")
            break

        letra = input("Ingresa una letra: ").strip().upper()

        if len(letra) != 1 or letra  < 'A' or letra > 'Z':
            print("Error: ingresa solamente una letra del alfabeto.")
            continue

        if letra in letras_adivinadas:
            print("Ya ingresaste esa letra. Intenta otra.")
            continue

        letras_adivinadas.append(letra)

        if letra in palabra:
            print("¡Correcto! La letra pertenece a la palabra.")
        else:
            intentos -= 1
            print("Incorrecto. Perdiste un intento.")

    if intentos == 0:
        print("GAME OVER.")
        print("La palabra secreta era:", palabra)

    input("Presiona ENTER para regresar al menu...")
