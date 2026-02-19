import math
def leerdatos():
  mi = float(input("Ingrese el valor de millas: "))
  km=1.609344
  return mi, km

def calculakm(mi, km):
  conver=mi*km
  return conver

def mostrarresultado(conver):
  print("La equivalencia es:",conver)

def ejercicio3():
    mi, km=leerdatos()
    conver=calculakm(mi, km)
    mostrarresultado(conver)