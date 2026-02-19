
import math
def leerdatos():
  x = float(input("Ingrese el valor de x: "))
  w = float(input("Ingrese el valor de w: "))
  l = float(input("Ingrese el valor de l: "))
  return x,w,l

def calculam(x,w,l):
  m=x*w*(l-x)/l
  return m

def mostrarresultado(m):
  print("m:",m)

def ejercicio1():
    x,w,l=leerdatos()
    m=calculam(x,w,l)
    mostrarresultado(m)
    