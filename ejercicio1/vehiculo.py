class Vehiculo:
    def __init__(self, codigo, marca, modelo, anio):
        self.codigo = codigo
        self.marca = marca
        self.modelo = modelo
        self.anio = anio

    def descripcion(self):
        return f"{self.codigo} -> {self.marca} {self.modelo} ({self.anio})"

    def tipo(self):
        return "Vehículo"

    def consumo(self, km):
        raise NotImplementedError()
