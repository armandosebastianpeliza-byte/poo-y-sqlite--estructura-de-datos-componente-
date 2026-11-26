#Clase Socio: representa a un socio de la biblioteca
class Socio:
    # Metodo constructor (se ejecuta al crear el objeto)
    def __init__(self, cedula, nombre, apellido, correo, telefono):
        # Atributos de instancia (unicos para cada objeto)
       #La cedula es el identificador unico del socio (clave primaria en la tabla)
       self.cedula = cedula
       self.nombre = nombre
       self.apellido = apellido
       self.correo = correo
       self.telefono = telefono
    #Metodo str: Sirve para presentar la información que tiene el objeto socio
    def __str__(self):
        #Concatenamos los atributos separados por un espacio para mostrarlos en una sola linea
        return self.cedula + " " + self.nombre + " " + self.apellido + " " + self.correo + " " + self.telefono