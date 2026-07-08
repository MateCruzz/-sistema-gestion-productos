# Proyecto Final - Talento tech - Sistema de Gestión de Productos utilizando Archivos TXT

def agregar_producto():
    print("\n--- Registrar Nuevo Producto ---")
    nombre = input("Nombre: ").strip()
    categoria = input("Categoría: ").strip()
    precio = input("Precio: ").strip()
    
    # Validacion de campos vacíos
    if nombre == "" or categoria == "" or precio == "":
        print("No se permiten campos vacíos, vuelva a intentarlo.")
    else:
        # Se usa el modo "a" (append) para no sobrescribir el archivo
        with open("productos.txt", "a", encoding="utf-8") as archivo:
            archivo.write(f"{nombre},{categoria},{precio}\n")
        print(f"¡Producto '{nombre}' agregado con éxito!")


def mostrar_productos():
    print("\n--- Inventario de Productos ---")
    try:
        with open("productos.txt", "r", encoding="utf-8") as archivo:
            lineas = archivo.readlines()
            
            if not lineas:
                print("El inventario está vacío.")
                return
                
            for linea in lineas:
                
                print(linea.strip())
    except FileNotFoundError:
        print("Aún no hay productos registrados (el archivo no existe).")


def buscar_producto():
    print("\n--- Buscar Producto ---")
    buscar = input("Ingrese el nombre a buscar: ").strip()
    encontrado = False
    
    try:
        with open("productos.txt", "r", encoding="utf-8") as archivo:
            for linea in archivo:
                
                if buscar.lower() in linea.lower():
                    print(f"Encontrado: {linea.strip()}")
                    encontrado = True
                    
        if not encontrado:
            print("¡Producto no encontrado...!")
    except FileNotFoundError:
        print("Aún no hay productos registrados para buscar.")


def menu_principal():
    while True:
        print("\n====================================")
        print("  SISTEMA DE GESTIÓN DE PRODUCTOS")
        print("====================================")
        print("1. Agregar producto")
        print("2. Mostrar productos")
        print("3. Buscar producto")
        print("4. Salir")
        
        opcion = input("Seleccione una opción (1-4): ").strip()
        
        if opcion == "1":
            agregar_producto()
        elif opcion == "2":
            mostrar_productos()
        elif opcion == "3":
            buscar_producto()
        elif opcion == "4":
            print("Saliendo del sistema. ¡Hasta luego!")
            break
        else:
            print("Opción inválida. Por favor, elija una opción del 1 al 4.")

# Ejecucion 
if __name__ == "__main__":
    menu_principal()