from Menu import mostrar_menu
import Instrucciones
import Nivel1
import Nivel2
import Nivel3
#esta parte contine las importaciones de los modulos que contienen las funciones para mostrar el menu.
def main():

    while True:

        opcion = mostrar_menu()

        if opcion == "1":
            Nivel1.jugar_nivel1()

        elif opcion == "2":
            Nivel2.jugar_nivel2()

        elif opcion == "3":
            Nivel3.jugar_nivel3()

        elif opcion == "4":
            Instrucciones.mostrar_instrucciones()

        elif opcion == "5":
            print("SALIENDO DEL JUEGO...")
            print("Gracias por jugar.")
            break

        else:
            print("Opcion no valida. Intenta nuevamente.")

if __name__ == "__main__":
    main()
#esta parte es la funcion principal que se ejecuta al iniciar el programa.
#primero se ejecuta las importaciones de los modulos que contienen las funciones para mostrar el menu y los niveles.
#y despues se ejecuta la funcion main.
#para el programa principal, se importa el menu y los niveles.
#se crea la funcion main que contiene un bucle while para mostrar el menu y ejecutar la opcion seleccionada por el usuario.
#se diseño con un bucle while para que el usuario pueda jugar varios niveles o ver las instrucciones antes de salir del juego.
