inventario = {}

def menu():
    while True:
        print("\n--- SISTEMA DE INVENTARIO ---")
        print("1. Agregar producto")
        print("2. Mostrar todos los productos")
        print("3. Buscar producto")
        print("4. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            nombre = input("Nombre del producto: ").capitalize()
            precio = float(input("Precio del producto: "))
            cantidad = int(input("Cantidad en stock: "))

            inventario[nombre] = {"precio": precio, "stock": cantidad}
            print(f"¡{nombre} agregado con éxito!")

        elif opcion == "2":

            print("\n--- LISTA DE PRODUCTOS ---")
            if not inventario:
                print("El inventario está vacío.")
            for nombre, detalles in inventario.items():
                print(f"Producto: {nombre} | Precio: ${detalles['precio']} | Stock: {detalles['stock']}")

        elif opcion == "3":

            busqueda = input("Ingresa el nombre del producto a buscar: ").capitalize()
            if busqueda in inventario:
                info = inventario[busqueda]
                print(f"\nResultado: {busqueda} - Precio: ${info['precio']} - Stock: {info['stock']}")
            else:
                print("Producto no encontrado.")

        elif opcion == "4":
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida, intenta de nuevo.")


menu()