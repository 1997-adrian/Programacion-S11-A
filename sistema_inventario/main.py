"""
Sistema Avanzado de Gestión de Inventario
Punto de entrada principal de la aplicación.

Autor: Luis Caicedo
"""

from servicios.inventario_servicio import InventarioServicio
from modelos.producto import Producto


# ==================== UTILIDADES DE UI ====================

def obtener_entero(mensaje):
    """
    Solicita al usuario un número entero con validación.
    
    Args:
        mensaje (str): Mensaje a mostrar
        
    Returns:
        int: Número entero válido
    """
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("⚠️  Entrada inválida. Por favor ingrese un número entero.")


def obtener_flotante(mensaje):
    """
    Solicita al usuario un número decimal con validación.
    
    Args:
        mensaje (str): Mensaje a mostrar
        
    Returns:
        float: Número decimal válido
    """
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("⚠️  Entrada inválida. Por favor ingrese un número decimal.")


def limpiar_pantalla():
    """Limpia la consola según el sistema operativo."""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')


def mostrar_encabezado():
    """Muestra el encabezado del menú."""
    print("\n" + "=" * 50)
    print("   📦 SISTEMA DE GESTIÓN DE INVENTARIO 📦")
    print("=" * 50)


def mostrar_menu():
    """Muestra las opciones del menú principal."""
    print("\n1. ➕  Añadir Producto")
    print("2. 🗑️  Eliminar Producto")
    print("3. ✏️  Actualizar Producto")
    print("4. 🔍  Buscar Producto por Nombre")
    print("5. 📋  Mostrar Todo el Inventario")
    print("6. 💾  Guardar y Salir")
    print("=" * 50)


# ==================== OPERACIONES DEL MENÚ ====================

def opcion_agregar_producto(servicio):
    """Gestiona la operación de añadir un producto."""
    print("\n--- AÑADIR NUEVO PRODUCTO ---")
    
    id_p = input("Ingrese ID único del producto: ").strip()
    if not id_p:
        print("⚠️  El ID no puede estar vacío.")
        return
    
    nombre = input("Ingrese Nombre: ").strip()
    if not nombre:
        print("⚠️  El nombre no puede estar vacío.")
        return
    
    cant = obtener_entero("Ingrese Cantidad: ")
    precio = obtener_flotante("Ingrese Precio: ")
    
    try:
        nuevo_prod = Producto(id_p, nombre, cant, precio)
        servicio.agregar_producto(nuevo_prod)
        print("✅ Producto añadido correctamente.")
    except ValueError as e:
        print(f"⚠️  Error: {e}")


def opcion_eliminar_producto(servicio):
    """Gestiona la operación de eliminar un producto."""
    print("\n--- ELIMINAR PRODUCTO ---")
    id_p = input("Ingrese ID del producto a eliminar: ").strip()
    
    if servicio.eliminar_producto(id_p):
        print("✅ Producto eliminado.")
    else:
        print("⚠️  Producto no encontrado.")


def opcion_actualizar_producto(servicio):
    """Gestiona la operación de actualizar un producto."""
    print("\n--- ACTUALIZAR PRODUCTO ---")
    id_p = input("Ingrese ID del producto a actualizar: ").strip()
    
    producto = servicio.obtener_producto_por_id(id_p)
    if not producto:
        print("⚠️  Producto no encontrado.")
        return
    
    print(f"Producto actual: {producto}")
    print("\nDeje en blanco si no desea cambiar el campo.")
    
    nuevo_nombre = input("Nuevo Nombre (Enter para omitir): ").strip()
    nueva_cant = input("Nueva Cantidad (Enter para omitir): ").strip()
    nuevo_precio = input("Nuevo Precio (Enter para omitir): ").strip()

    cant_val = int(nueva_cant) if nueva_cant else None
    precio_val = float(nuevo_precio) if nuevo_precio else None
    nombre_val = nuevo_nombre if nuevo_nombre else None

    try:
        if servicio.actualizar_producto(id_p, cantidad=cant_val, precio=precio_val, nombre=nombre_val):
            print("✅ Producto actualizado.")
        else:
            print("⚠️  Error al actualizar.")
    except ValueError as e:
        print(f"⚠️  Error: {e}")


def opcion_buscar_producto(servicio):
    """Gestiona la operación de buscar productos por nombre."""
    print("\n--- BUSCAR PRODUCTO POR NOMBRE ---")
    nombre_bus = input("Ingrese nombre a buscar: ").strip()
    
    if not nombre_bus:
        print("⚠️  Debe ingresar un nombre para buscar.")
        return
    
    resultados = servicio.buscar_por_nombre(nombre_bus)
    
    if resultados:
        print(f"\n📊 Resultados para '{nombre_bus}' ({len(resultados)} encontrados):")
        print("-" * 50)
        for p in resultados:
            print(p)
    else:
        print("⚠️  No se encontraron productos con ese nombre.")


def opcion_mostrar_todos(servicio):
    """Gestiona la operación de mostrar todo el inventario."""
    print("\n--- INVENTARIO COMPLETO ---")
    productos = servicio.mostrar_todos()
    
    if productos:
        print(f"📦 Total de productos: {len(productos)}")
        print("-" * 50)
        for p in productos:
            print(p)
    else:
        print("⚠️  El inventario está vacío.")


# ==================== MENÚ PRINCIPAL ====================

def menu_principal():
    """
    Función principal que ejecuta el menú interactivo.
    """
    servicio = InventarioServicio()
    
    # Cargar datos existentes al iniciar
    cantidad_cargados = servicio.cargar_desde_archivo()
    if cantidad_cargados > 0:
        print(f"✅ {cantidad_cargados} productos cargados desde archivo.")
    else:
        print("📁 Iniciando con inventario vacío.")
    
    while True:
        mostrar_encabezado()
        mostrar_menu()
        
        opcion = input("\nSeleccione una opción (1-6): ").strip()

        if opcion == '1':
            opcion_agregar_producto(servicio)
        elif opcion == '2':
            opcion_eliminar_producto(servicio)
        elif opcion == '3':
            opcion_actualizar_producto(servicio)
        elif opcion == '4':
            opcion_buscar_producto(servicio)
        elif opcion == '5':
            opcion_mostrar_todos(servicio)
        elif opcion == '6':
            print("\n💾 Guardando inventario...")
            if servicio.guardar_en_archivo():
                print("✅ Inventario guardado exitosamente.")
            print("👋 Saliendo del sistema...")
            break
        else:
            print("⚠️  Opción no válida. Por favor seleccione 1-6.")
        
        input("\nPresione Enter para continuar...")


# ==================== PUNTO DE ENTRADA ====================

if __name__ == "__main__":
    try:
        menu_principal()
    except KeyboardInterrupt:
        print("\n\n⚠️  Programa interrumpido por el usuario.")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")