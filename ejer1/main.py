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
    def __init__(self, nombre, precio_base, apto_vegano, stock, toppings=None):
        super().__init__(nombre, precio_base, apto_vegano, stock)
        self.toppings = toppings if toppings is not None else []

    def precio(self):
        return self.precio_base + len(self.toppings) * 300


class PedidoVacioError(Exception):
    pass


class SinStockError(Exception):
    pass


class Pedido:
    def __init__(self):
        self.productos = []

    def agregar(self, producto):
        if producto.stock <= 0:
            raise SinStockError(f"No hay stock disponible de {producto.nombre}.")

        self.productos.append(producto)
        producto.stock -= 1

    def total(self):
        return sum(producto.precio() for producto in self.productos)

    def cobrar(self):
        if not self.productos:
            raise PedidoVacioError("No se puede cobrar un pedido vacío.")
        return self.total()


def menu_apto_vegano(productos):
    return [producto for producto in productos if producto.apto_vegano]


def crear_descuento(porcentaje):
    def aplicar_descuento(producto):
        return producto.precio() * (1 - porcentaje / 100)

    return aplicar_descuento


def hay_stock_de_todo(productos):
    return all(producto.stock > 0 for producto in productos)


def hay_opcion_barata(productos, tope):
    return any(producto.precio() < tope for producto in productos)


def main():
    latte = Bebida("Latte", 2800, False, 3, 500)
    brownie = Postre("Brownie", 3500, False, 0, ["dulce de leche", "nueces"])
    ensalada = Postre("Ensalada de frutas", 3000, True, 5)

    pedido = Pedido()
    pedido.agregar(latte)
    pedido.agregar(ensalada)
    print(f"Total del pedido: ${pedido.cobrar():.0f}")

    pedido_vacio = Pedido()
    try:
        pedido_vacio.cobrar()
    except PedidoVacioError as error:
        print(f"No se pudo cobrar: {error}")

    try:
        pedido.agregar(brownie)
    except SinStockError as error:
        print(f"No se pudo agregar el producto: {error}")


if __name__ == "__main__":
    main()