"""
Módulo de Servicios
Contiene la lógica de negocio y operaciones del inventario.
"""

import json
import os
from modelos.producto import Producto


class InventarioServicio:
    """
    Servicio que gestiona todas las operaciones del inventario.
    Implementa CRUD completo y persistencia en archivos.
    """
    
    def __init__(self, archivo_guardado="inventario.json"):
        """
        Inicializa el servicio de inventario.
        
        Args:
            archivo_guardado (str): Ruta del archivo para persistencia
        """
        self.__productos = {}  # Diccionario: ID -> Producto
        self.__archivo_guardado = archivo_guardado

    # ==================== OPERACIONES CRUD ====================
    
    def agregar_producto(self, producto):
        """
        Añade un nuevo producto al inventario.
        
        Args:
            producto (Producto): Producto a añadir
            
        Raises:
            ValueError: Si el ID ya existe
        """
        if producto.get_id() in self.__productos:
            raise ValueError(f"El producto con ID {producto.get_id()} ya existe.")
        self.__productos[producto.get_id()] = producto

    def eliminar_producto(self, id_producto):
        """
        Elimina un producto por su ID.
        
        Args:
            id_producto (str): ID del producto a eliminar
            
        Returns:
            bool: True si se eliminó, False si no existe
        """
        if id_producto in self.__productos:
            del self.__productos[id_producto]
            return True
        return False

    def actualizar_producto(self, id_producto, cantidad=None, precio=None, nombre=None):
        """
        Actualiza atributos específicos de un producto.
        
        Args:
            id_producto (str): ID del producto a actualizar
            cantidad (int, optional): Nueva cantidad
            precio (float, optional): Nuevo precio
            nombre (str, optional): Nuevo nombre
            
        Returns:
            bool: True si se actualizó, False si no existe
        """
        if id_producto not in self.__productos:
            return False
        
        prod = self.__productos[id_producto]
        if cantidad is not None:
            prod.set_cantidad(cantidad)
        if precio is not None:
            prod.set_precio(precio)
        if nombre is not None:
            prod.set_nombre(nombre)
        return True

    def obtener_producto_por_id(self, id_producto):
        """
        Obtiene un producto por su ID.
        
        Args:
            id_producto (str): ID del producto
            
        Returns:
            Producto: El producto o None si no existe
        """
        return self.__productos.get(id_producto)

    # ==================== BÚSQUEDAS ====================
    
    def buscar_por_nombre(self, nombre_busqueda):
        """
        Busca productos que contengan el nombre (búsqueda parcial).
        
        Args:
            nombre_busqueda (str): Nombre o parte del nombre a buscar
            
        Returns:
            list: Lista de productos encontrados
        """
        resultados = []
        for producto in self.__productos.values():
            if nombre_busqueda.lower() in producto.get_nombre().lower():
                resultados.append(producto)
        return resultados

    def mostrar_todos(self):
        """
        Retorna una lista con todos los productos.
        
        Returns:
            list: Lista de todos los productos
        """
        return list(self.__productos.values())

    def contar_productos(self):
        """Retorna la cantidad total de productos en el inventario."""
        return len(self.__productos)

    def esta_vacio(self):
        """Verifica si el inventario está vacío."""
        return len(self.__productos) == 0

    # ==================== PERSISTENCIA ====================
    
    def guardar_en_archivo(self, nombre_archivo=None):
        """
        Serializa el inventario a un archivo JSON.
        
        Args:
            nombre_archivo (str, optional): Nombre del archivo. Usa el default si es None
            
        Returns:
            bool: True si se guardó correctamente
        """
        archivo = nombre_archivo or self.__archivo_guardado
        try:
            datos_guardar = [p.to_dict() for p in self.__productos.values()]
            with open(archivo, 'w', encoding='utf-8') as f:
                json.dump(datos_guardar, f, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"[Error] No se pudo guardar el archivo: {e}")
            return False

    def cargar_desde_archivo(self, nombre_archivo=None):
        """
        Deserializa el inventario desde un archivo JSON.
        
        Args:
            nombre_archivo (str, optional): Nombre del archivo. Usa el default si es None
            
        Returns:
            int: Cantidad de productos cargados
        """
        archivo = nombre_archivo or self.__archivo_guardado
        
        if not os.path.exists(archivo):
            return 0

        try:
            with open(archivo, 'r', encoding='utf-8') as f:
                datos = json.load(f)
            
            self.__productos = {}
            for item in datos:
                prod = Producto.from_dict(item)
                self.__productos[prod.get_id()] = prod
            
            return len(self.__productos)
        except Exception as e:
            print(f"[Error] No se pudo cargar el archivo: {e}")
            return 0

    def existe_archivo(self):
        """Verifica si existe el archivo de persistencia."""
        return os.path.exists(self.__archivo_guardado)