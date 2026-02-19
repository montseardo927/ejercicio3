class Ejercicio1():
    def __init__(self):
        self.x = 0
        self.w = 0
        self.l = 0
        self.m = 0
    def leerdatos(self):
        self.x = float(input("Ingrese el valor de x: "))
        self.w = float(input("Ingrese el valor de w: "))
        self.l = float(input("Ingrese el valor de l: "))
        

    def calculam(self):
        self.m=self.x*self.w*(self.l-self.x)/self.l
        

    def mostrarresultado(self):
        print("m:",self.m)
