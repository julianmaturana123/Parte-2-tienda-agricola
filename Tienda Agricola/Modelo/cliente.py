class Cliente:
    def __init__(self, nombre: str, cedula: int):
        self.nombre = nombre
        self.cedula = cedula
        self.facturas = [] # Relación: El cliente tiene un historial de facturas

    def asociar_factura(self, factura):
        self.facturas.append(factura)