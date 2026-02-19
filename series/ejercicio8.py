def leerdatos():
    n = int(input("Ingrese un número entero positivo: "))
    return n


def calcular(n):
    resultado = ""
    for i in range(1, n + 1):
        if i % 2 != 0:
            resultado = resultado + str(i) + ", "
    return resultado[:-2]

def mostrarresultado(resultado):
    print(resultado)


def ejercicio8():
    n = leerdatos()
    resultado = calcular(n)
    mostrarresultado(resultado)
