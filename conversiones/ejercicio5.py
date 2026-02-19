import math
LITROS_POR_PINTA = 0.56825
PINTAS_POR_GALON = 8
LITROS_POR_GALON = LITROS_POR_PINTA * PINTAS_POR_GALON  # 4.546 litros aprox


def leerdatos():
    print("GALONES Y PINTAS")
    print("\nEste programa permite:")
    print("a. Convertir litros en galones y pintas.")
    print("b. Convertir galones y pintas en litros.")

    opcion = input("\nElija una opción: ").lower()

    if opcion == 'a':
        litros = float(input("\nConvertir litros en galones y pintas\nNúmero de litros: "))
        return opcion, litros, None, None
    elif opcion == 'b':
        galones = int(input("\nConvertir galones y pintas en litros\nNúmero de galones: "))
        pintas = float(input("Número de pintas: "))
        return opcion, None, galones, pintas
    else:
        return opcion, None, None, None


def calcular(opcion, litros, galones, pintas):
    if opcion == 'a':
        total_galones = int(litros / LITROS_POR_GALON)
        restante_litros = litros - total_galones * LITROS_POR_GALON
        total_pintas = restante_litros / LITROS_POR_PINTA
        return round(litros, 2), total_galones, round(total_pintas, 1)

    elif opcion == 'b':
        total_litros = galones * LITROS_POR_GALON + pintas * LITROS_POR_PINTA
        return round(total_litros, 2)

    else:
        return None


def mostrarresultado(opcion, resultado):
    if resultado is None:
        print("\nDebe escribir a o b.\n")
    elif opcion == 'a':
        litros, galones, pintas = resultado
        print(f"\n{litros} litros son {galones} galones y {pintas} pintas.\n")
    elif opcion == 'b':
        total_litros = resultado
        print(f"\n{galones} galones y {pintas} pintas son {total_litros} litros.\n")

    print("Programa terminado")


def ejercicio5():
    opcion, litros, galones, pintas = leerdatos()
    resultado = calcular(opcion, litros, galones, pintas)
    mostrarresultado(opcion, resultado)
