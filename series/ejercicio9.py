def leerdatos():
    cantidad = float(input("Ingrese la cantidad a invertir: "))
    interes = float(input("Ingrese el interés anual (en decimal): "))
    an = int(input("Ingrese el número de años: "))
    return cantidad, interes, an


def calcular(cantidad, interes, an):
    resultado = ""
    capital = cantidad

    for i in range(1, an + 1):
        capital = capital * (interes + 1)
        resultado = resultado + "Año " + str(i) + ": " + str(round(capital, 2)) + "\n"

    return resultado


def mostrarresultado(resultado):
    print(resultado)


def ejercicio9():
    cantidad, interes, an = leerdatos()
    resultado = calcular(cantidad, interes, an)
    mostrarresultado(resultado)
