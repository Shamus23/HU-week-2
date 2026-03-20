## HU week 2 main
# Lista para almacenar el inventario
inventario = []
def agregar_producto():
    print("\n### Agregar Nuevo Producto ###")
    nombre = input("Nombre del producto: ")    
    # Validación básica de tipos de datos
    try:
        precio = float(input("Precio: "))
        cantidad = int(input("Cantidad: "))        
        producto = {"nombre": nombre, "precio": precio, "cantidad": cantidad}
        inventario.append(producto)
        print(f"{nombre} agregado correctamente.")
    except ValueError:
        print("Error: El precio y la cantidad deben ser valores numéricos.")
def mostrar_inventario():
    print("\n--- Inventario Actual ---")
    if not inventario:
        print("El inventario está vacío.")
    else:
        for p in inventario:
            print(f"Producto: {p["nombre"]} | Precio: {p["precio"]} | Cantidad: {p["cantidad"]}")
def calcular_estadisticas():
    print("\n--- Estadísticas del Inventario ---")
    if not inventario:
        print("No hay datos para calcular estadísticas.")
        return
    valor_total = sum(p["precio"] * p["cantidad"] for p in inventario)
    total_unidades = sum(p["cantidad"] for p in inventario)    
    print(f"Valor total del inventario: ${valor_total:,.2f}")
    print(f"Cantidad total de productos (unidades): {total_unidades}")
def menu():
    while True:
        print("\n=== SISTEMA DE INVENTARIO ===")
        print("1. Agregar producto")
        print("2. Mostrar inventario")
        print("3. Calcular estadísticas")
        print("4. Salir")        
        case = input("Seleccione una opción (1-4): ")

        if case == "1":
            agregar_producto()
        elif case == "2":
            mostrar_inventario()
        elif case == "3":
            calcular_estadisticas()
        elif case == "4":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida. Intentelo nuevamente.")
# Ejecución del programa
if __name__ == "__main__":
    menu()

# OBJETIVO DE LA SEMANA:
# Implementar una solución funcional que combine lógica de programación (bucles y condicionales) 
# con estructuras de datos (listas y diccionarios) para resolver problemas de gestión de datos.