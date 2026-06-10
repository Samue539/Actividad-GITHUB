class Persona:
    def presentarse(self):
        print("Hola, soy una persona.")

    def caminar(self):
        print("La persona puede caminar.")


class Empleado(Persona):
    def trabajar(self):
        print("El empleado está trabajando.")

    def recibir_sueldo(self):
        print("El empleado recibe su sueldo.")


class Programador(Empleado):
    def programar(self):
        print("El programador está escribiendo código.")

    def depurar(self):
        print("El programador está corrigiendo errores.")


p = Programador()

p.presentarse()
p.caminar()
p.trabajar()
p.recibir_sueldo()
p.programar()
p.depurar()