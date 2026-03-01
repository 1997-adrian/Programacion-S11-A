"""
Módulo de Modelos
Contiene las clases que representan las entidades de datos del sistema.
"""

class Producto:
    """
    Clase que representa un producto individual en el inventario.
    Encapsula los datos y proporciona métodos de acceso controlado.
    """
    
    def __init__(self, id_producto, nombre, cantidad, precio):
        """
        Inicializa un nuevo producto.
        
        Args:
            id_producto (str): Identificador único del producto
            nombre (str): Nombre del producto
            cantidad (int): Cantidad en stock
            precio (float): Precio unitario
        """
        self.__id = id_producto
        self.__nombre = nombre
        self.__cantidad = cantidad
        self.__precio = precio

    # ==================== GETTERS ====================
    
    def get_id(self):
        """Retorna el ID del producto."""
        return self.__id

    def get_nombre(self):
        """Retorna el nombre del producto."""
        return self.__nombre

    def get_cantidad(self):
        """Retorna la cantidad en stock."""
        return self.__cantidad

    def get_precio(self):
        """Retorna el precio unitario."""
        return self.__precio

    # ==================== SETTERS ====================
    
    def set_cantidad(self, cantidad):
        """
        Establece la cantidad del producto.
        
        Args:
            cantidad (int): Nueva cantidad
            
        Raises:
            ValueError: Si la cantidad es negativa
        """
        if cantidad >= 0:
            self.__cantidad = cantidad
        else:
            raise ValueError("La cantidad no puede ser negativa.")

    def set_precio(self, precio):
        """
        Establece el precio del producto.
        
        Args:
            precio (float): Nuevo precio
            
        Raises:
            ValueError: Si el precio es negativo
        """
        if precio >= 0:
            self.__precio = precio
        else:
            raise ValueError("El precio no puede ser negativo.")

    def set_nombre(self, nombre):
        """Establece el nombre del producto."""
        self.__nombre = nombre

    # ==================== SERIALIZACIÓN ====================
    
    def to_dict(self):
        """
        Convierte el objeto Producto a un diccionario para serialización JSON.
        
        Returns:
            dict: Diccionario con los datos del producto
        """
        return {
            "id": self.__id,
            "nombre": self.__nombre,
            "cantidad": self.__cantidad,
            "precio": self.__precio
        }

    @staticmethod
    def from_dict(datos):
        """
        Crea un objeto Producto desde un diccionario (deserialización).
        
        Args:
            datos (dict): Diccionario con los datos del producto
            
        Returns:
            Producto: Nueva instancia de Producto
        """
        return Producto(
            datos["id"],
            datos["nombre"],
            datos["cantidad"],
            datos["precio"]
        )

    # ==================== REPRESENTACIÓN ====================
    
    def __str__(self):
        """Retorna una representación legible del producto."""
        return f"ID: {self.__id} | {self.__nombre} | Cant: {self.__cantidad} | Precio: ${self.__precio:.2f}"

    def __repr__(self):
        """Retorna una representación oficial del producto."""
        return f"Producto('{self.__id}', '{self.__nombre}', {self.__cantidad}, {self.__precio})"