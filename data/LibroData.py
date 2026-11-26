#Importo la clase Conexion: la que abre la base de datos biblioteca
from connection.Conexion import Conexion
#Importo la clase Libro: el modelo que se guarda y se lee de la tabla libros
from model.Libro import Libro

#Clase LibroData: tiene los metodos para crear, consultar, modificar y eliminar en la tabla libros
class LibroData:
    #Constructor de la clase LibroData
    def __init__(self):
        #Creo un objeto de tipo Conexion para poder acceder a la base de datos
        self.db = Conexion()
    #Guardar libro en SQLITE3
    def crear(self, libro):
        #Guardo el objeto libro recibido como parametro en un atributo de la clase
        self.libro = libro
        #Establesco la conexion con la base de datos biblioteca
        conn = self.db.conectar()
        #Creo el cursor: el objeto que permite ejecutar las consultas SQL
        cursor = conn.cursor()
        #Sentencia SQL para insertar un registro: cada signo ? se reemplaza por un valor de la tupla valores
        sql = "INSERT INTO libros (titulo, autor, precio, stock) VALUES (?, ?, ?, ?)"
        #Tupla con los valores en el mismo orden de los signos ? de la sentencia SQL
        valores = (
            libro.titulo,
            libro.autor,
            libro.precio,
            libro.stock
        )
        #Ejecuto la sentencia SQL enviando los valores
        cursor.execute(sql, valores)
        #Guardo los cambios de forma permanente en la base de datos
        conn.commit()
        #Cierro la conexion a la base de datos
        conn.close()

    #Consultar libro en SQLITE3
    def consultar(self):
        #Establesco la conexion con la base de datos biblioteca
        conn = self.db.conectar()
        #Creo el cursor: el objeto que permite ejecutar las consultas SQL
        cursor = conn.cursor()
        #Ejecuto la consulta SQL que trae todos los registros de la tabla
        cursor.execute("SELECT * FROM libros")
        #fetchall devuelve todas las filas de la consulta como una lista de tuplas
        filas = cursor.fetchall()
        #Cierro la conexion a la base de datos
        conn.close()
        #Creo un arreglo vacio para guardar los objetos
        lista_libros = []
        #Ciclo repetitivo para recorrer los datos en filas y guardarlos en el arreglo
        for f in filas:
            #Cada fila se convierte en un objeto Libro: f[0], f[1]... son las columnas de la tabla en orden
            libro = Libro(f[0], f[1], f[2], f[3])
            #Agrego el objeto al arreglo
            lista_libros.append(libro)
        #Retornamos el arreglo con la informacion de los libros
        return lista_libros

    #Modificar libro en SQLITE3
    def modificar(self, libro):
        #Guardo el objeto libro recibido como parametro en un atributo de la clase
        self.libro = libro
        #Establesco la conexion con la base de datos biblioteca
        conn = self.db.conectar()
        #Creo el cursor: el objeto que permite ejecutar las consultas SQL
        cursor = conn.cursor()
        #Sentencia SQL para modificar un registro: el WHERE indica cual registro se modifica
        sql = "UPDATE libros SET autor = ?, precio = ?, stock = ? WHERE titulo = ?"
        #Tupla con los valores en el mismo orden de los signos ? de la sentencia SQL
        valores = (
            libro.autor,
            libro.precio,
            libro.stock,
            libro.titulo
        )
        #Ejecuto la sentencia SQL enviando los valores
        cursor.execute(sql, valores)
        #Guardo los cambios de forma permanente en la base de datos
        conn.commit()
        #Cierro la conexion a la base de datos
        conn.close()

    #Eliminar libro en SQLITE3
    def eliminar(self, libro):
        #Guardo el objeto libro recibido como parametro en un atributo de la clase
        self.libro = libro
        #Establesco la conexion con la base de datos biblioteca
        conn = self.db.conectar()
        #Creo el cursor: el objeto que permite ejecutar las consultas SQL
        cursor = conn.cursor()
        #Sentencia SQL para eliminar un registro: el WHERE indica cual registro se elimina
        sql = "DELETE FROM libros WHERE titulo = ?"
        #Ejecuto la sentencia SQL enviando el identificador del registro (la coma convierte el valor en una tupla)
        cursor.execute(sql, (libro,))
        #Guardo los cambios de forma permanente en la base de datos
        conn.commit()
        #Cierro la conexion a la base de datos
        conn.close()