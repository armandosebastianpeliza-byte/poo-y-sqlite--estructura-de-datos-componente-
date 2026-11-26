#Clase Libro: representa a un libro que se presta en la biblioteca
class Libro:
    # Metodo constructor (se ejecuta al crear el objeto)
        def _init_(self, titulo, autor, precio, stock):
            # Atributos de instancia (unicos para cada objeto)
           #El titulo es el identificador unico del libro (clave primaria en la tabla)
           self.titulo = titulo
           self.autor = autor
           self.precio = precio
           self.stock = stock
     #Metodo str: Sirve para presentar la información que tiene el objeto libro
        def _str_(self):
            #Concatenamos los atributos separados por un espacio; str convierte los numeros a texto
            return self.titulo + " " + self.autor + " " + str(self.precio) + " " + str(self.stock)