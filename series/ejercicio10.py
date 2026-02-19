def leerdatos():
    n = int(input("Ingrese el número que formará la torre: "))
    altura = n
    return n, altura


def calcular(n, altura):
    resultado = ""
    for i in range(1, altura + 1):
        resultado += str(n) * i + "\n"
    return resultado


def mostrarresultado(resultado):
    print(resultado)

def ejercicio10():
    n, altura = leerdatos()
    resultado = calcular(n, altura)
    mostrarresultado(resultado)
