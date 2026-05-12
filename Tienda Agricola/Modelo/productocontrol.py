from Modelo.producto import Producto

class ProductoControl(Producto):
    def __init__(self, registro_ica, nombre, frecuencia, valor):
        super().__init__(nombre, valor)
        self.registro_ica = registro_ica
        self.frecuencia = frecuencia