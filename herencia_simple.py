class Animal:
    def comer(self):
        print("El animal está comiendo")

    def dormir(self):
        print("El animal está durmiendo")

    def respirar(self):
        print("El animal está respirando")


class Gato(Animal):
    def maullar(self):
        print("Miau Miau")

    def jugar(self):
        print("El gato está jugando con una pelota")

    def trepar(self):
        print("El gato está trepando un árbol")


g = Gato()

g.comer()
g.dormir()
g.respirar()
g.maullar()
g.jugar()
g.trepar()