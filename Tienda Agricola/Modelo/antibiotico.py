from Modelo.producto import Producto

class Antibiotico(Producto):
    def __init__(self, nombre, valor, dosis: float, tipo_animal: str):
        super().__init__(nombre, valor)
        # Validación de dosis obligatoria según requerimiento
        if not (400 <= dosis <= 600):
            raise ValueError("La dosis del antibiótico debe estar entre 400Kg y 600Kg")
        
        # Tipo de animal: Bovinos, caprinos o porcinos
        self.dosis = dosis
        self.tipo_animal = tipo_animal