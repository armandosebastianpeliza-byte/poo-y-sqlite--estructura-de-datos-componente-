#Importo la clase Conexion: la que abre la base de datos biblioteca
from connection.Conexion import Conexion
#Importo la clase Prestamo: el modelo que se guarda y se lee de la tabla prestamos
from model.Prestamo import Prestamo

#Clase PrestamoData: tiene los metodos para crear, consultar, modificar y eliminar en la tabla prestamos
class PrestamoData:
    #Constructor de la clase PrestamoData
    def __init__(self):
        #Creo un objeto de tipo Conexion para poder acceder a la base de datos
        self.db = Conexion()
    #Guardar prestamo en SQLITE3
    def crear(self, prestamo):
        #Guardo el objeto prestamo recibido como parametro en un atributo de la clase
        self.prestamo = prestamo
        #Establesco la conexion con la base de datos biblioteca
        conn = self.db.conectar()
        #Creo el cursor: el objeto que permite ejecutar las consultas SQL
        cursor = conn.cursor()
        #Sentencia SQL para insertar un registro: cada signo ? se reemplaza por un valor de la tupla valores
        sql = "INSERT INTO prestamos (numero, fecha, socio, libro, dias, multa) VALUES (?, ?, ?, ?, ?, ?)"
        #Tupla con los valores en el mismo orden de los signos ? de la sentencia SQL
        valores = (
            prestamo.numero,
            prestamo.fecha,
            prestamo.socio,
            prestamo.libro,
            prestamo.dias,
            prestamo.multa
        )
        #Ejecuto la sentencia SQL enviando los valores
        cursor.execute(sql, valores)
        #Guardo los cambios de forma permanente en la base de datos
        conn.commit()
        #Cierro la conexion a la base de datos
        conn.close()

    #Consultar prestamo en SQLITE3
    def consultar(self):
        #Establesco la conexion con la base de datos biblioteca
        conn = self.db.conectar()
        #Creo el cursor: el objeto que permite ejecutar las consultas SQL
        cursor = conn.cursor()
        #Ejecuto la consulta SQL que trae todos los registros de la tabla
        cursor.execute("SELECT * FROM prestamos")
        #fetchall devuelve todas las filas de la consulta como una lista de tuplas
        filas = cursor.fetchall()
        #Cierro la conexion a la base de datos
        conn.close()
        #Creo un arreglo vacio para guardar los objetos
        lista_prestamos = []
        #Ciclo repetitivo para recorrer los datos en filas y guardarlos en el arreglo
        for f in filas:
            #Cada fila se convierte en un objeto Prestamo: f[0], f[1]... son las columnas de la tabla en orden
            prestamo = Prestamo(f[0], f[1], f[2], f[3], f[4], f[5])
            #Agrego el objeto al arreglo
            lista_prestamos.append(prestamo)
        #Retornamos el arreglo con la informacion de los prestamos
        return lista_prestamos

    #Modificar prestamo en SQLITE3
    def modificar(self, prestamo):
        #Guardo el objeto prestamo recibido como parametro en un atributo de la clase
        self.prestamo = prestamo
        #Establesco la conexion con la base de datos biblioteca
        conn = self.db.conectar()
        #Creo el cursor: el objeto que permite ejecutar las consultas SQL
        cursor = conn.cursor()
        #Sentencia SQL para modificar un registro: el WHERE indica cual registro se modifica
        sql = "UPDATE prestamos SET fecha = ?, socio = ?, libro = ?, dias = ?, multa = ? WHERE numero = ?"
        #Tupla con los valores en el mismo orden de los signos ? de la sentencia SQL
        valores = (
            prestamo.fecha,
            prestamo.socio,
            prestamo.libro,
            prestamo.dias,
            prestamo.multa,
            prestamo.numero
        )
        #Ejecuto la sentencia SQL enviando los valores
        cursor.execute(sql, valores)
        #Guardo los cambios de forma permanente en la base de datos
        conn.commit()
        #Cierro la conexion a la base de datos
        conn.close()

    #Eliminar prestamo en SQLITE3
    def eliminar(self, prestamo):
        #Guardo el objeto prestamo recibido como parametro en un atributo de la clase
        self.prestamo = prestamo
        #Establesco la conexion con la base de datos biblioteca
        conn = self.db.conectar()
        #Creo el cursor: el objeto que permite ejecutar las consultas SQL
        cursor = conn.cursor()
        #Sentencia SQL para eliminar un registro: el WHERE indica cual registro se elimina
        sql = "DELETE FROM prestamos WHERE numero = ?"
        #Ejecuto la sentencia SQL enviando el identificador del registro (la coma convierte el valor en una tupla)
        cursor.execute(sql, (prestamo,))
        #Guardo los cambios de forma permanente en la base de datos
        conn.commit()
        #Cierro la conexion a la base de datos
        conn.close()