import os
import sys
#Agregar la carpeta raiz al sistema para reconocer las carpetas
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
#importa los modelos y los archivos data
from data.SocioData import SocioData
from data.LibroData import LibroData
from data.PrestamoData import PrestamoData
from model.Socio import Socio
from model.Libro import Libro
from model.Prestamo import Prestamo
#Funcion menu_socios para que el usuario gestione la tabla socios
def menu_socios():
    #Creo un objeto de tipo socio data: el mismo que tiene los metodos para acceder a la tabla socios
    datos = SocioData()
    #Ciclo infinito: el menu se repite hasta que el usuario elija volver o salir
    while True:
        #Muestro las opciones del menu
        print("-----Socios-----")
        print("1. Crear socio")
        print("2. Consultar socios")
        print("3. Modificar socio")
        print("4. Eliminar socio")
        print("5. Volver")
        #Leo la opcion elegida por el usuario y la convierto a numero entero con int
        opcion = int(input("Elije una opción: "))

        #Opcion 1: pido los datos por teclado, creo el objeto y lo guardo en la base de datos
        if opcion == 1:
            cedula = input("Cedula: ")
            nombre = input("Nombre: ")
            apellido = input("Apellido: ")
            correo = input("Correo: ")
            telefono = input("Teléfono: ")
            #Creo el objeto con los datos ingresados
            socio = Socio(cedula, nombre, apellido, correo, telefono)
            #Llamo al metodo crear de la clase Data para guardar en la base de datos
            datos.crear(socio)
            print("Socio guardado correctamente.")

        #Opcion 2: consulto todos los registros y los muestro en pantalla
        elif opcion == 2:
            #Llamo al metodo consultar de la clase Data: devuelve un arreglo de objetos
            socios = datos.consultar()
            print("-----Lista de Socios-----")
            #Si el arreglo esta vacio informo que no hay registros
            if not socios:
                print("No hay socios registrados.")
            #Ciclo repetitivo para recorrer el arreglo y mostrar cada objeto (print usa el metodo _str_)
            for socio in socios:
                print(socio)

        #Opcion 3: pido los nuevos datos y modifico el registro existente
        elif opcion == 3:
            cedula = input("Cedula: ")
            nombre = input("Nombre: ")
            apellido = input("Apellido: ")
            correo = input("Correo: ")
            telefono = input("Teléfono: ")
            #Creo el objeto con los datos ingresados
            socio = Socio(cedula, nombre, apellido, correo, telefono)
            #Llamo al metodo modificar de la clase Data para actualizar el registro
            datos.modificar(socio)
            print("Socio modificado correctamente.")

        #Opcion 4: pido el identificador del registro y lo elimino
        elif opcion == 4:
            cedula = input("Cedula: ")
            #Llamo al metodo eliminar de la clase Data para borrar el registro
            datos.eliminar(cedula)
            print("Socio eliminado correctamente.")

        #Opcion 5: rompo el ciclo para volver al menu principal
        elif opcion == 5:
            break

        else:
            #Cualquier otro numero no es una opcion del menu
            print("Opción inválida. Por favor, elige una opción válida.")

#Funcion menu_libros para que el usuario gestione la tabla libros
def menu_libros():
    #Creo un objeto de tipo libro data: el mismo que tiene los metodos para acceder a la tabla libros
    datos = LibroData()
    #Ciclo infinito: el menu se repite hasta que el usuario elija volver o salir
    while True:
        #Muestro las opciones del menu
        print("-----Libros-----")
        print("1. Crear libro")
        print("2. Consultar libros")
        print("3. Modificar libro")
        print("4. Eliminar libro")
        print("5. Volver")
        #Leo la opcion elegida por el usuario y la convierto a numero entero con int
        opcion = int(input("Elije una opción: "))

        #Opcion 1: pido los datos por teclado, creo el objeto y lo guardo en la base de datos
        if opcion == 1:
            titulo = input("Titulo: ")
            autor = input("Autor: ")
            #float convierte el texto ingresado a numero decimal
            precio = float(input("Precio: "))
            #int convierte el texto ingresado a numero entero
            stock = int(input("Stock: "))
            #Creo el objeto con los datos ingresados
            libro = Libro(titulo, autor, precio, stock)
            #Llamo al metodo crear de la clase Data para guardar en la base de datos
            datos.crear(libro)
            print("Libro guardado correctamente.")

        #Opcion 2: consulto todos los registros y los muestro en pantalla
        elif opcion == 2:
            #Llamo al metodo consultar de la clase Data: devuelve un arreglo de objetos
            libros = datos.consultar()
            print("-----Lista de Libros-----")
            #Si el arreglo esta vacio informo que no hay registros
            if not libros:
                print("No hay libros registrados.")
            #Ciclo repetitivo para recorrer el arreglo y mostrar cada objeto (print usa el metodo _str_)
            for libro in libros:
                print(libro)

        #Opcion 3: pido los nuevos datos y modifico el registro existente
        elif opcion == 3:
            titulo = input("Titulo: ")
            autor = input("Autor: ")
            #float convierte el texto ingresado a numero decimal
            precio = float(input("Precio: "))
            #int convierte el texto ingresado a numero entero
            stock = int(input("Stock: "))
            #Creo el objeto con los datos ingresados
            libro = Libro(titulo, autor, precio, stock)
            #Llamo al metodo modificar de la clase Data para actualizar el registro
            datos.modificar(libro)
            print("Libro modificado correctamente.")

        #Opcion 4: pido el identificador del registro y lo elimino
        elif opcion == 4:
            titulo = input("Titulo: ")
            #Llamo al metodo eliminar de la clase Data para borrar el registro
            datos.eliminar(titulo)
            print("Libro eliminado correctamente.")

        #Opcion 5: rompo el ciclo para volver al menu principal
        elif opcion == 5:
            break

        else:
            #Cualquier otro numero no es una opcion del menu
            print("Opción inválida. Por favor, elige una opción válida.")

#Funcion menu_prestamos para que el usuario gestione la tabla prestamos
def menu_prestamos():
    #Creo un objeto de tipo prestamo data: el mismo que tiene los metodos para acceder a la tabla prestamos
    datos = PrestamoData()
    #Ciclo infinito: el menu se repite hasta que el usuario elija volver o salir
    while True:
        #Muestro las opciones del menu
        print("-----Prestamos-----")
        print("1. Crear prestamo")
        print("2. Consultar prestamos")
        print("3. Modificar prestamo")
        print("4. Eliminar prestamo")
        print("5. Volver")
        #Leo la opcion elegida por el usuario y la convierto a numero entero con int
        opcion = int(input("Elije una opción: "))

        #Opcion 1: pido los datos por teclado, creo el objeto y lo guardo en la base de datos
        if opcion == 1:
            numero = input("Número: ")
            fecha = input("Fecha: ")
            socio = input("Cedula del socio: ")
            libro = input("Titulo del libro: ")
            #int convierte el texto ingresado a numero entero
            dias = int(input("Dias: "))
            #float convierte el texto ingresado a numero decimal
            multa = float(input("Multa: "))
            #Creo el objeto con los datos ingresados
            prestamo = Prestamo(numero, fecha, socio, libro, dias, multa)
            #Llamo al metodo crear de la clase Data para guardar en la base de datos
            datos.crear(prestamo)
            print("Prestamo guardado correctamente.")

        #Opcion 2: consulto todos los registros y los muestro en pantalla
        elif opcion == 2:
            #Llamo al metodo consultar de la clase Data: devuelve un arreglo de objetos
            prestamos = datos.consultar()
            print("-----Lista de Prestamos-----")
            #Si el arreglo esta vacio informo que no hay registros
            if not prestamos:
                print("No hay prestamos registrados.")
            #Ciclo repetitivo para recorrer el arreglo y mostrar cada objeto (print usa el metodo _str_)
            for prestamo in prestamos:
                print(prestamo)

        #Opcion 3: pido los nuevos datos y modifico el registro existente
        elif opcion == 3:
            numero = input("Número: ")
            fecha = input("Fecha: ")
            socio = input("Cedula del socio: ")
            libro = input("Titulo del libro: ")
            #int convierte el texto ingresado a numero entero
            dias = int(input("Dias: "))
            #float convierte el texto ingresado a numero decimal
            multa = float(input("Multa: "))
            #Creo el objeto con los datos ingresados
            prestamo = Prestamo(numero, fecha, socio, libro, dias, multa)
            #Llamo al metodo modificar de la clase Data para actualizar el registro
            datos.modificar(prestamo)
            print("Prestamo modificado correctamente.")

        #Opcion 4: pido el identificador del registro y lo elimino
        elif opcion == 4:
            numero = input("Número: ")
            #Llamo al metodo eliminar de la clase Data para borrar el registro
            datos.eliminar(numero)
            print("Prestamo eliminado correctamente.")

        #Opcion 5: rompo el ciclo para volver al menu principal
        elif opcion == 5:
            break

        else:
            #Cualquier otro numero no es una opcion del menu
            print("Opción inválida. Por favor, elige una opción válida.")

#Funcion menu para que el usuario interactue con la aplicacion en python
def menu():
    #Ciclo infinito: el menu se repite hasta que el usuario elija volver o salir
    while True:
        #Muestro las opciones del menu
        print("-----Sistema de Biblioteca-----")
        print("1. Socios")
        print("2. Libros")
        print("3. Prestamos")
        print("4. Salir")
        #Leo la opcion elegida por el usuario y la convierto a numero entero con int
        opcion = int(input("Elije una opción: "))

        #Opcion 1: abro el submenu de socios
        if opcion == 1:
            menu_socios()

        #Opcion 2: abro el submenu de libros
        elif opcion == 2:
            menu_libros()

        #Opcion 3: abro el submenu de prestamos
        elif opcion == 3:
            menu_prestamos()

        #Opcion 4: rompo el ciclo para salir del sistema
        elif opcion == 4:
            print("Saliendo del sistema.......")
            break

        else:
            #Cualquier otro numero no es una opcion del menu
            print("Opción inválida. Por favor, elige una opción válida.")

#Invocamos al menu
if __name__ == "__main__":
    menu()