#Importo os para trabajar con rutas de archivos
import os
#Importo sqlite3: la libreria de python para usar bases de datos SQLITE3
import sqlite3
#Clase Conexion: se encarga de conectar con la base de datos y de crear las tablas
class Conexion:
    #Constructor
    def __init__(self, nombre_bd = "biblioteca"):
        #Obtener la rura de la carpeta principal del proyecto
        ruta_raiz = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..")
        )
        #Unimos la ruta de la carpeta principal con el nombre de la base de datos
        self.ruta_bd = os.path.join(ruta_raiz, nombre_bd)
        #Al crear la conexion se asegura que las tablas existan
        self.crear_tabla()
    #Metodo conectar: Encargado de abrir y devolver la conexion
    def conectar(self):
        #connect abre la base de datos (si el archivo no existe lo crea)
        return sqlite3.connect(self.ruta_bd)
    #Metodo Crear Tabla: Es el encargado de crear la estructura de las tablas socios, libros y prestamos
    def crear_tabla(self):
        #Abrir la conexion 
        conn = self.conectar()
        #Creo el cursor: el objeto que permite ejecutar las consultas SQL
        cursor = conn.cursor()
        #Ejecutamos la consulta SQL para crear la tabla socios en la base de datos biblioteca
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS socios(
                cedula TEXT PRIMARY KEY, 
                nombre TEXT NOT NULL,
                apellido TEXT NOT NULL,
                correo TEXT,
                telefono TEXT
            )    
        """)
        #Ejecutamos la consulta SQL para crear la tabla libros en la base de datos biblioteca
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS libros(
                titulo TEXT PRIMARY KEY,
                autor TEXT NOT NULL,
                precio REAL NOT NULL,
                stock INTEGER NOT NULL
            )
        """)
        #Ejecutamos la consulta SQL para crear la tabla prestamos en la base de datos biblioteca
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS prestamos(
                numero TEXT PRIMARY KEY,
                fecha TEXT NOT NULL,
                socio TEXT NOT NULL,
                libro TEXT NOT NULL,
                dias INTEGER NOT NULL,
                multa REAL NOT NULL,
                FOREIGN KEY (socio) REFERENCES socios(cedula),
                FOREIGN KEY (libro) REFERENCES libros(titulo)
            )
        """)
        conn.commit()
        #Cierro la conexion a la base de datos
        conn.close()
