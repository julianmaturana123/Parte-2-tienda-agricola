from Modelo.productocontrol import ProductoControl

class ControlPlaga(ProductoControl):
    def __init__(self, registro_ica, nombre, frecuencia, valor, periodo_carencia: int):
        super().__init__(registro_ica, nombre, frecuencia, valor)
        self.periodo_carencia = periodo_carencia