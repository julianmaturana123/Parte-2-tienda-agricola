import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from Modelo.fertilizante import Fertilizante

import unittest
from Modelo.fertilizante import Fertilizante
from Modelo.antibiotico import Antibiotico
from Modelo.factura import Factura
from Modelo.cliente import Cliente

class TestTiendaAgricola(unittest.TestCase):
    def test_creacion_y_total(self):
        urea = Fertilizante("ICA-123", "Urea Granulada", 30, 50000, "2023-10-01")
        penicilina = Antibiotico("Penicilina F", 85000, 500, "Bovinos")
        
        cliente_nuevo = Cliente("Julian Maturana", 123456)
        factura_nueva = Factura()
        
        factura_nueva.agregar_producto(urea)
        factura_nueva.agregar_producto(penicilina)
        cliente_nuevo.asociar_factura(factura_nueva)
        
        self.assertEqual(factura_nueva.valor_total, 135000)
        self.assertEqual(len(cliente_nuevo.facturas), 1)
        print("Prueba superada con éxito.")

if __name__ == "__main__":
    unittest.main()