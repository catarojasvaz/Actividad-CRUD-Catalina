class estudiante:
    def __init__(self, nombre, nota):
        self.__nombre = nombre
        self.__nota = nota

    def get_nota(self):
        return self.__nota

    def set_nota(self, nueva_nota):
        if nueva_nota >= 0 and nueva_nota <= 5:
            self.__nota = nueva_nota
        else:
            print("Error: nota invalida")


estudiantes = []
for i in range(3):
    print(f" registro Estudiante {i+1}:")

    nombre = input("ingrese el nombre: ")

    while True:
        nota = float(input("ingrese la nota: "))

        if 0 <= nota <= 5:
            break
        else:
            print("nota invalida")

    e = estudiante(nombre, nota)
    estudiantes.append(e)

print("\n - - -LISTA DE ESTUDIANTES- - -")

for e in estudiantes:
    print("nombre: ", est.nombre)
    print("nota: ", est.get_nota(), "\n")







