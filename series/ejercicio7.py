def leerdatos():
    palabra = input("Ingrese una palabra: ")
    return palabra


def calcular(palabra):
    resultado = ""
    for i in range(10):
        resultado = resultado + palabra + "\n"
    return resultado


def mostrarresultado(resultado):
    print(resultado)

def ejercicio7():
    palabra = leerdatos()
    resultado = calcular(palabra)
    mostrarresultado(resultado)