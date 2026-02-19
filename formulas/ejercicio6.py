import math
def leerdatos():
    n1 = float(input("Ingrese el primer número: "))
    n2 = float(input("Ingrese el segundo número: "))
    return n1, n2


def calcular_distancia(n1, n2):
    if n1 > n2:
        distancia = n1 - n2
    else:
        distancia = n2 - n1
    return distancia


def mostrarresultado(distancia):
    print("La distancia entre los números es:", distancia)


def ejercicio6():
    n1, n2 = leerdatos()
    distancia = calcular_distancia(n1, n2)
    mostrarresultado(distancia)
