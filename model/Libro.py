#Clase Libro: representa a un libro que se presta en la biblioteca
class Libro:
    # Metodo constructor (se ejecuta al crear el objeto)
        def __init__(self, titulo, autor, precio, stock):
            # Atributos de instancia (unicos para cada objeto)
           #El titulo es el identificador unico del libro (clave primaria en la tabla)
           self.titulo = titulo
           self.autor = autor
           self.precio = precio
           self.stock = stock
     #Metodo str: Sirve para presentar la información que tiene el objeto libro
        def __str__(self):
            #Concatenamos los atributos separados por un espacio; str convierte los numeros a texto
            return self.titulo + " " + self.autor + " " + str(self.precio) + " " + str(self.stock)