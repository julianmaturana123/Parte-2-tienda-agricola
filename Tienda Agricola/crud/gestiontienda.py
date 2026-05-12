from Modelo.cliente import Cliente

class GestionTienda:
    def __init__(self):
        self.clientes = []

    def registrar_cliente(self, nombre, cedula):
        nuevo_cliente = Cliente(nombre, cedula)
        self.clientes.append(nuevo_cliente)
        return nuevo_cliente

    def buscar_por_cedula(self, cedula):
        """Implementa el requerimiento funcional 3 del punto 2"""
        for cliente in self.clientes:
            if cliente.cedula == cedula:
                return cliente
        return None

    def mostrar_historial_cliente(self, cedula):
        cliente = self.buscar_por_cedula(cedula)
        if cliente:
            print(f"\nHistorial para: {cliente.nombre} (CC: {cliente.cedula})")
            if not cliente.facturas:
                print("No tiene facturas asociadas.")
            else:
                for i, factura in enumerate(cliente.facturas, 1):
                    print(f"  Factura #{i} - Fecha: {factura.fecha} - Total: ${factura.valor_total}")
                    print("  Productos vendidos:")
                    for prod in factura.productos:
                        print(f"    - {prod.nombre}: ${prod.valor}")
        else:
            print("Cliente no encontrado.")