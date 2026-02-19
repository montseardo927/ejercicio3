import math
def leerdatos():
  f = float(input("Ingrese el valor de Farenheit: "))
  return f

def calculac(f):
  c= (f-32) * 5/9
  return c

def mostrarresultado(c):
  print("La equivalencia es:",c)

def ejercicio4():
    f=leerdatos()
    c=calculac(f)
    mostrarresultado(c)