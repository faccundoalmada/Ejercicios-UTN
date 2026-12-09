class Producto:

    def __init__(self, nombre, precio_base, apto_vegano, stock):
        self.nombre = nombre 
        self.precio_base = precio_base
        self.apto_vegano = apto_vegano
        self.stock = stock

    def precio(self):
        return self.precio_base    

class Bebida(Producto):

    def __init__(self, nombre, precio_base, apto_vegano, stock, ml):
        super().__init__(nombre, precio_base, apto_vegano, stock)
        self.ml = ml 

    def precio(self):
        if self.ml >= 500:
            return self.precio_base * 1.4
        return self.precio_base

class Postre(Producto):

    def __init__(self, nombre, precio_base, apto_vegano, stock, toppings):
        super().__init__(nombre, precio_base, apto_vegano, stock)  
        self.toppings = toppings         

    def precio(self):
        return self.precio_base + 300 * len(self.toppings)    

class Pedido():
    def __init__(self):
        self.pedido = []

    def agregar(self, producto):
        if producto.stock <= 0:
            raise SinStockError ("No hay stock")
        
        self.pedido.append(producto)
        producto.stock = producto.stock - 1

    def total(self):
        if not self.pedido:
            raise PedidoVacioError("Pedido vacio")
        return sum(x.precio() for x in self.pedido)            


def menu_apto_vegano(productos):
    return list(filter(lambda x : x.apto_vegano, productos))    

def crear_decuento(porcentaje):
    return lambda x : x.precio() * (1 - porcentaje / 100)

def hay_stock_de_todo(productos):
    return all(x.stock > 0 for x in productos)

def hay_opcion_barata(productos, tope):
    return any(x.precio() < tope for x in productos)


class PedidoVacioError(Exception):
    pass

class SinStockError(Exception):
    pass


def main():

    cafe = Bebida("Café americano", 2000, True, 10, 250)

    latte = Bebida("Latte", 2800, False, 3, 500)

    brownie = Postre("Brownie", 3500, False, 0, []) 

    ensalada = Postre("Ensalada de frutas", 3000, True, 5, [])

    productos = [cafe, latte, brownie, ensalada]

    obtenido = crear_decuento(10)
    print(obtenido(cafe))

    pedido = Pedido()

    try:    
        pedido.total()
    except PedidoVacioError as e: 
      print(e, "Estaba vacio")

    try: 
        pedido.agregar(brownie)
    except SinStockError as e:
        print(e, "No hay stock")    



if __name__ == "__main__":
    main()



