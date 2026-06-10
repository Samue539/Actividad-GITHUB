class Animal:
    def hablar(self):
        print("El animal emite un sonido")


class Perro(Animal):
    def ladrar(self):
        print("Guau Guau")


p = Perro()
p.hablar()
p.ladrar()