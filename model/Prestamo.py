class Prestamo:
    def __init__(self, numero, fecha, socio, libro, dias, multa):
        self.numero = numero
        self.fecha = fecha
        self.socio = socio
        self.libro = libro
        self.dias = dias
        self.multa = multa
    def __str__(self):
        return self.numero + " " + self.fecha + " " + self.socio + " " + self.libro + " " + str(self.dias) + " " + str(self.multa)