import json
import os

#Clase base
class Usuario:

    def __init__(self, nombre, identificacion):
        self._nombre = nombre
        self._identificacion = identificacion


    def get_nombre(self):
        return self._nombre

    def get_identificacion(self):
        return self._identificacion

    def mostrar(self):
        print(self._nombre, self._identificacion)


#Estudiante
class Estudiante(Usuario):

    def __init__(self, nombre, identificacion, carrera):
        super().__init__(nombre, identificacion)
        self._carrera = carrera


    def get_carrera(self):
        return self._carrera

    def mostrar(self):
        print("Estudiante -> Nombre:", self.get_nombre(), "| ID:", self.get_identificacion(), "| Carrera:", self.get_carrera())



# Profesor
class Profesor(Usuario):

    def __init__(self, nombre, identificacion, materia):
        super().__init__(nombre, identificacion)
        self._materia = materia


    def get_materia(self):
        return self._materia

    def mostrar(self):
        print("Profesor -> Nombre:", self.get_nombre(), "| ID:", self.get_identificacion(), "| Materia:", self.get_materia())


# Lista
usuarios = []


# Cargar json
if os.path.exists("usuarios.json"):
    
    with open("usuarios.json", "r") as archivo:
        datos = json.load(archivo)
        
        for i in datos:
            if i["tipo"] == "Estudiante":
                usuarios.append(Estudiante(i["nombre"], i["identificacion"], i["carrera"]))
            elif i["tipo"] == "Profesor":
                usuarios.append(Profesor(i["nombre"], i["identificacion"], i["materia"]))


# Menu
opcion = ""

while opcion != "5":

    print("\n1. Registrar Estudiante")
    print("2. Registrar Profesor")
    print("3. Mostrar Usuarios")
    print("4. Buscar Usuario")
    print("5. Salir")

    opcion = input("Opcion: ")

    # Registro de estudiante
    if opcion == "1":
        nombre = input("Nombre: ")
        identificacion = input("Identificacion: ")
        carrera = input("Carrera: ")

        estudiante = Estudiante(nombre, identificacion, carrera)
        usuarios.append(estudiante)
        print("Estudiante agregado correctamente.")

    # Registro de profesor
    elif opcion == "2":
        nombre = input("Nombre: ")
        identificacion = input("Identificacion: ")
        materia = input("Materia: ")

        profesor = Profesor(nombre, identificacion, materia)
        usuarios.append(profesor)
        print("Profesor agregado correctamente.")

    # Mostrar usuarios
    elif opcion == "3":
        if len(usuarios) == 0:
            print("No hay usuarios registrados.")
        else:
            print("\n--- USUARIOS REGISTRADOS ---")
            for u in usuarios:
                u.mostrar()

    # Buscar usuario por identificación
    elif opcion == "4":
        buscar = input("Digite identificacion a buscar: ")
        encontrado = False

        for u in usuarios:
            if u.get_identificacion() == buscar:
                print("\n¡Usuario Encontrado!")
                u.mostrar()
                encontrado = True

        if encontrado == False:
            print("Usuario no encontrado.")

    # Salir y guardar
    elif opcion == "5":
        lista = []

        for u in usuarios:
            if isinstance(u, Estudiante):
                datos = {
                    "tipo": "Estudiante",
                    "nombre": u.get_nombre(),
                    "identificacion": u.get_identificacion(),
                    "carrera": u.get_carrera()
                }
            elif isinstance(u, Profesor):
                datos = {
                    "tipo": "Profesor",
                    "nombre": u.get_nombre(),
                    "identificacion": u.get_identificacion(),
                    "materia": u.get_materia()
                }

            lista.append(datos)

        with open("usuarios.json", "w") as archivo:
            json.dump(lista, archivo, indent=4)

        print("Guardado correctamente.")