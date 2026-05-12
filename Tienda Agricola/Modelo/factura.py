from datetime import datetime

class Factura:
    def __init__(self):
        self.fecha = datetime.now()
        self.productos = [] # COMPOSICIÓN: Una factura tiene muchos productos
        self.valor_total = 0.0

    def agregar_producto(self, producto):
        self.productos.append(producto)
        self.recalcular_total()

    def recalcular_total(self):
        self.valor_total = sum(p.valor for p in self.productos)