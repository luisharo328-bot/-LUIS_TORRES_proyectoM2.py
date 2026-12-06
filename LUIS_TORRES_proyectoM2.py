"""
Proyecto Módulo 2 - Estructuras de control
Autor: Luis Torres
"""
import math
def pedir_numero(mensaje):
    while True:
        try:
            numero = float(input(mensaje))
            return numero
        except ValueError:
            print("Por favor, ingrese un número válido.")

def reto_longitud():
    print("\nReto1: LONGITUD ---")
    x1=pedir_numero("ingresa x1: ")
    x2=pedir_numero("ingresa x2: ")
    y1=pedir_numero("ingresa y1: ")
    y2=pedir_numero("ingresa y2: ")
    distancia = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    print(f"La distancia es: {distancia :.2f}\n")
def reto_cuadrantes():
    print("\n---Reto2: CUADRANTES ---")
    x=pedir_numero("ingresa x: ")
    y=pedir_numero("ingresa y: ")

    if x == 0 and y == 0 :
        print("El punto está en el ORIGEN (0 , 0).")
    elif x == 0 :
        print("El punto está en el EJE Y.")
    elif y == 0 :
        print("EL punto está sobre el EJE X.")
    elif x > 0 and y > 0 :
        print("El punto está en el Cuadrante I.")
    elif x < 0 and y > 0 :
        print("El punto está en el cuadrante II.")
    elif x < 0 and y < 0 :
        print("El punto está en el cuadrante III.")
    else:
        print("El punto está en el cuadrante IV.")

def mostrar_menu():
    print("===Proyecto Módulo 2===")
    print("Reto 1:- Longitud")
    print("Reto 2:- Cuadrantes")
    print("3. Salir")
    print("=======================")
def main():
    while True:
        try:
            mostrar_menu()
            opción = input("Elige una opción(1,2 o 3):")

            if opción == "1":
                reto_longitud()
            elif opción == "2":
                reto_cuadrantes()
            elif opción == "3":
                print("\nGracias por usar el programa. ¡Hasta luego!")
                break
            else :
                print("\nOpción no valida. Elige 1, 2 o 3.\n")
        except Exception as e:
            print(f"\nOcurrió un error inesperado: {e}\n")

if __name__ == "__main__":
    main()
