from crud.gestiontienda import GestionTienda
from Modelo.fertilizante import Fertilizante
from Modelo.antibiotico import Antibiotico
from Modelo.factura import Factura

def ejecutar_menu():
    gestion = GestionTienda()
    
    while True:
        print("\n--- TIENDA AGRÍCOLA UTP ---")
        print("1. Registrar Cliente")
        print("2. Realizar Venta (Facturar)")
        print("3. Buscar por Cédula (Historial)")
        print("4. Salir")
        
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nom = input("Nombre: ")
            cc = input("Cédula: ")
            gestion.registrar_cliente(nom, cc)
            print("Cliente registrado.")

        elif opcion == "2":
            cc = input("Cédula del cliente: ")
            cliente = gestion.buscar_por_cedula(cc)
            if cliente:
                factura = Factura()
                print("Agregando Urea (Fertilizante) por defecto...")
                urea = Fertilizante("ICA-123", "Urea", 30, 50000, "2023-10-01")
                factura.agregar_producto(urea)
                
                cliente.asociar_factura(factura)
                print(f"Venta realizada. Total: ${factura.valor_total}")
            else:
                print("El cliente no existe. Regístrelo primero.")

        elif opcion == "3":
            cc = input("Ingrese cédula a buscar: ")
            gestion.mostrar_historial_cliente(cc)

        elif opcion == "4":
            break