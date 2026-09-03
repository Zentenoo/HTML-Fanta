#Git y Github/Gitlab

class Producto:
    def __init__(self, nombre, stock, stock_minimo, precio_unitario):
        self.nombre = nombre
        self.stock = stock
        self.stock_minimo = stock_minimo
        self.precio_unitario = precio_unitario

    def necesita_reposicion(self):
        return self.stock < self.stock_minimo

    def vender(self, cantidad):
        if cantidad > self.stock:
            return False
        self.stock -= cantidad
        return True
    
    def valor_en_stock(self):
        return self.stock * self.precio_unitario

    def comprar(self, cantidad):
            if cantidad > self.stock:
                return False
            self.stock -= cantidad
            return True

class Almacen:
    def __init__(self):
        self.productos = []

    def agregar_productos(self, producto):
        self.productos.append(producto)

    def buscar_producto(self, nombre):
        for producto in self.productos:
            if producto.nombre == nombre:
                return producto
        return None

    def productos_a_reponer(self):
        return [p.nombre for p in self.productos if p.necesita_reposicion()]

    def valor_total_inventario(self):
        return sum(p.valor_en_stock() for p in self.productos)
