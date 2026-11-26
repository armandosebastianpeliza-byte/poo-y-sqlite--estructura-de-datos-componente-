#Importo la clase Conexion: la que abre la base de datos biblioteca
from connection.Conexion import Conexion
#Importo la clase Socio: el modelo que se guarda y se lee de la tabla socios
from model.Socio import Socio

#Clase SocioData: tiene los metodos para crear, consultar, modificar y eliminar en la tabla socios
class SocioData:
    #constructor de la clase SocioData
    def __init__(self):
        #Creo un objeto de tipo Conexion para poder acceder a la base de datos
        self.db = Conexion()
    #Guardar socio en SQLITE3
    def crear(self, socio):
        #Guardo el objeto socio recibido como parametro en un atributo de la clase
        self.socio = socio
        #Establesco la conexion con la base de datos biblioteca
        conn = self.db.conectar()
        #Creo el cursor: el objeto que permite ejecutar las consultas SQL
        cursor = conn.cursor()
        #Sentencia SQL para insertar un registro: cada signo ? se reemplaza por un valor de la tupla valores
        sql = "INSERT INTO socios (cedula, nombre, apellido, correo, telefono) VALUES (?, ?, ?, ?, ?)"
        #Tupla con los valores en el mismo orden de los signos ? de la sentencia SQL
        valores = (
            socio.cedula,
            socio.nombre,
            socio.apellido,
            socio.correo,
            socio.telefono
        )
        #Ejecuto la sentencia SQL enviando los valores
        cursor.execute(sql, valores)
        #Guardo los cambios de forma permanente en la base de datos
        conn.commit()
        #Cierro la conexion a la base de datos
        conn.close()

    #Consultar socio en SQLITE3
    def  consultar(self):
        #Establesco la conexion con la base de datos biblioteca
        conn = self.db.conectar()
        #Creo el cursor: el objeto que permite ejecutar las consultas SQL
        cursor = conn.cursor()
        #Ejecuto la consulta SQL que trae todos los registros de la tabla
        cursor.execute("SELECT * FROM socios")
        #fetchall devuelve todas las filas de la consulta como una lista de tuplas
        filas = cursor.fetchall()
        #Cierro la conexion a la base de datos
        conn.close()
        #Creo un arreglo vacio para guardar los objetos
        lista_socios = []
        #Ciclo repetitivo para recorrer los datos en filas y guardarlos en el arreglo
        for f in filas:
            #Cada fila se convierte en un objeto Socio: f[0], f[1]... son las columnas de la tabla en orden
            socio = Socio(f[0], f[1], f[2], f[3], f[4])
            #Agrego el objeto al arreglo
            lista_socios.append(socio)
        #Retormamos el arreglo con la informacion de los socios
        return lista_socios

    #Modificar socio en SQLITE3
    def modificar(self, socio):
        #Guardo el objeto socio recibido como parametro en un atributo de la clase
        self.socio = socio
        #Establesco la conexion con la base de datos biblioteca
        conn = self.db.conectar()
        #Creo el cursor: el objeto que permite ejecutar las consultas SQL
        cursor = conn.cursor()
        #Sentencia SQL para modificar un registro: el WHERE indica cual registro se modifica
        sql = "UPDATE socios SET nombre = ?, apellido = ?, correo = ?, telefono = ? WHERE cedula = ?"
        #Tupla con los valores en el mismo orden de los signos ? de la sentencia SQL
        valores = (
            socio.nombre,
            socio.apellido,
            socio.correo,
            socio.telefono,
            socio.cedula
        )
        #Ejecuto la sentencia SQL enviando los valores
        cursor.execute(sql, valores)
        #Guardo los cambios de forma permanente en la base de datos
        conn.commit()
        #Cierro la conexion a la base de datos
        conn.close()
        
    #Eliminar socio en SQLITE3
    def  eliminar(self, socio):
        #Guardo el objeto socio recibido como parametro en un atributo de la clase
        self.socio = socio
        #Establesco la conexion con la base de datos biblioteca
        conn = self.db.conectar()
        #Creo el cursor: el objeto que permite ejecutar las consultas SQL
        cursor = conn.cursor()
        #Sentencia SQL para eliminar un registro: el WHERE indica cual registro se elimina
        sql = "DELETE FROM socios WHERE cedula = ?"
        #Ejecuto la sentencia SQL enviando el identificador del registro (la coma convierte el valor en una tupla)
        cursor.execute(sql, (socio,))
        #Guardo los cambios de forma permanente en la base de datos
        conn.commit()
        #Cierro la conexion a la base de datos
        conn.close()