class Prestamo:
    def _init_(self, numero, fecha, socio, libro, dias, multa):
        self.numero = numero
        self.fecha = fecha
        self.socio = socio
        self.libro = libro
        self.dias = dias
        self.multa = multa
    def _str_(self):
        return self.numero + " " + self.fecha + " " + self.socio + " " + self.libro + " " + str(self.dias) + " " + str(self.multa)