class Deportista:
    def entrenar(self):
        print("El estudiante entrena fútbol")


class Estudiante:
    def estudiar(self):
        print("El estudiante realiza sus tareas")


class Alumno(Deportista, Estudiante):
    pass


a = Alumno()
a.entrenar()
a.estudiar()