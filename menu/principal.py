from conversiones.ejercicio3 import ejercicio3
from conversiones.ejercicio4 import ejercicio4
from conversiones.ejercicio5 import ejercicio5
from formulas.ejercicio1 import ejercicio1
from formulas.ejercicio2 import ejercicio2
from formulas.ejercicio6 import ejercicio6
from series.ejercicio7 import ejercicio7
from series.ejercicio8 import ejercicio8
from series.ejercicio9 import ejercicio9
from series.ejercicio10 import ejercicio10
from series.ejercicio11 import ejercicio11

from poo.clases.ejer1poo import Ejercicio1

def menu_principal():
    while True :
        print("menu")
        print("1 :ejercicio1")
        print("2 :ejercicio2")
        print("3 :ejercicio3")
        print("4 :ejercicio4")
        print("5 :ejercicio5")
        print("6 :ejercicio6")
        print("7 :ejercicio7")
        print("8 :ejercicio8")
        print("9 :ejercicio9")
        print("10 :ejercicio10")
        print("11 :ejercicio11")
        print("12 :salir")
        op =int(input("ingrese una opcion del 1-5:"))
        match (op):
            case 1:


                e1= Ejercicio1()
                e1.leerdatos()
                e1.calculam()
                e1.mostrarresultado()

                print()
            case 2:
                ejercicio2()
                print()
            case 3:
                ejercicio3()
                print()
            case 4:
                ejercicio4()
                print()
            case 5:
                ejercicio5()
                print()
            case 6:
                ejercicio6()
                print()
            case 7:
                ejercicio7()
                print()
            case 8:
                ejercicio8()
                print()
            case 9:
                ejercicio9()
                print()
            case 10:
                ejercicio10()
                print()
            case 11:
                ejercicio11()
                print()
            case 12:
                print("bye")
            case 13:
                print("del 1-11")
                print()