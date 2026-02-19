def leerdatos():
    n = int(input("Ingrese hasta qué número desea la serie Fibonacci: "))
    return n


def calcular(n):
    resultado = []
    a, b = 0, 1
    while a <= n:
        resultado.append(a)
        a, b = b, a + b
    return resultado


def mostrarresultado(resultado):
    print("Serie Fibonacci hasta el número indicado:")
    print(", ".join(map(str, resultado)))

def ejercicio11():
    n = leerdatos()
    resultado = calcular(n)
    mostrarresultado(resultado)