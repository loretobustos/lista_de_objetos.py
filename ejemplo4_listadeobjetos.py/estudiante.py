class Estudiante():
    def __init__(self, id, nombre, edad):
        self.id=id
        self.nombre=nombre
        self.edad=edad

    def mostrarEstudiante(self):
        return str(self.id)+"\t"+\
                self.nobre+"\t"+\
                str(self.edad)
    
#crear menu de opciones
    def menu(self):
        print("|nMenu de opciones")
        print("1. Agregar estudiante (create)")
        print("2. Buscar Estudiante (Read)")
        print("3. Actualizar Estudiante (Update)")
        print("4. Eliminar Estudiante (Delete)")
        print("5. Mostrar Estudiante (Select)")
        print("6. Salir")

    def leerId(self):
        return input("Ingresa id:")   
    #controlar exepciones y validar

    def buscarEstudiante(self,id,lista):
        for item in lista:
            if id==item.id:
                return item
        return None #none es un objeto null en python
    
    def agregarEstudiante(self,id):
        nombre=input("Ingresa tu nombre: ")
        edad=int(input("Ingresa tu edad: "))
        return Estudiante(id, nombre, edad)
        
       #tarea: controlar excepcion y validar
        