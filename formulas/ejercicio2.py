import math
def leerdatos():
  r= float(input("Ingrese el valor de r: "))
  pi=math.pi
  return r,pi

def calculac(r,pi):
  c=2*pi*r
  return c

def mostrarresultado(c):
  print("c:", c)

def ejercicio2():
    r,pi=leerdatos()
    c=calculac(r,pi)
    mostrarresultado(c)