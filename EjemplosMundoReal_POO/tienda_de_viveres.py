# Caso: Sistema de Gestión de una Tienda de Víveres
# Descripción: Este programa modela el inventario de una tienda de barrio, 
# permitiendo registrar productos, controlar el stock y realizar ventas.

class Producto:
    """Clase que representa un producto de la tienda de víveres"""

    def __init__(self, nombre, categoria, precio, stock):
        # Atributos: Definimos las características del producto
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.stock = stock

    def mostrar_info(self):
        """Muestra la información detallada del producto"""
        print(f"Producto: {self.nombre:15} | Categoría: {self.categoria:10} | Precio: ${self.precio:.2f} | Stock: {self.stock}")

    def reducir_stock(self, cantidad):
        """Acción de disminuir el inventario cuando se vende algo"""
        if cantidad <= self.stock:
            self.stock -= cantidad
            return True
        else:
            print(f"¡Aviso! No hay suficiente stock de {self.nombre}.")
            return False


class Inventario:
    """Clase que gestiona la colección de productos de la tienda"""

    def __init__(self):
        # El atributo es una lista que guardará nuestros objetos 'Producto'
        self.lista_productos = []

    def agregar_producto(self, producto):
        """Método para añadir un nuevo objeto producto al inventario"""
        self.lista_productos.append(producto)

    def mostrar_inventario_completo(self):
        """Muestra todos los víveres disponibles"""
        print("\n--- INVENTARIO DE LA TIENDA ---")
        for p in self.lista_productos:
            p.mostrar_info()
        print("-------------------------------\n")


# --- PRUEBA DEL MUNDO REAL ---

# 1. Creamos el objeto de la tienda (inventario)
mi_tiendita = Inventario()

# 2. Creamos objetos de la clase Producto (los víveres)
p1 = Producto("Arroz (1kg)", "Granos", 1.50, 50)
p2 = Producto("Leche Entera", "Lácteos", 0.95, 20)
p3 = Producto("Aceite de Girasol", "Aceites", 3.20, 15)

# 3. Agregamos los productos al inventario
mi_tiendita.agregar_producto(p1)
mi_tiendita.agregar_producto(p2)
mi_tiendita.agregar_producto(p3)

# 4. Mostramos el estado inicial
mi_tiendita.mostrar_inventario_completo()

# 5. Simulamos una venta (Interacción entre objetos)
print("Realizando venta: 2 leches y 5 kilos de arroz...")
p2.reducir_stock(2)
p1.reducir_stock(5)

# 6. Mostramos cómo quedó el inventario después de la venta
mi_tiendita.mostrar_inventario_completo()