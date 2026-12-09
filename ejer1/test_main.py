import pytest

from main import (
    Bebida,
    Pedido,
    PedidoVacioError,
    Postre,
    Producto,
    SinStockError,
)


def test_bebida_aplica_recargo_desde_500_ml():
    bebida_chica = Bebida("Café", 2000, True, 10, 250)
    bebida_grande = Bebida("Latte", 2800, False, 3, 500)

    assert bebida_chica.precio() == 2000
    assert bebida_grande.precio() == pytest.approx(3920)


def test_postre_suma_300_por_topping():
    postre = Postre("Brownie", 3500, False, 2, ["dulce de leche", "nueces"])

    assert postre.precio() == 4100


def test_producto_base_y_total_polimorfico_del_pedido():
    cafe = Producto("Café", 2000, True, 5)
    latte = Bebida("Latte", 2800, False, 3, 500)
    ensalada = Postre("Ensalada", 3000, True, 5)
    pedido = Pedido()

    pedido.agregar(cafe)
    pedido.agregar(latte)
    pedido.agregar(ensalada)

    assert pedido.total() == pytest.approx(8920)


def test_agregar_reduce_stock_y_rechaza_producto_agotado():
    producto = Producto("Café", 2000, True, 1)
    agotado = Producto("Brownie", 3500, False, 0)
    pedido = Pedido()

    pedido.agregar(producto)

    assert producto.stock == 0
    with pytest.raises(SinStockError):
        pedido.agregar(agotado)
    assert agotado.stock == 0
    assert pedido.productos == [producto]


def test_cobrar_pedido_vacio_lanza_error_y_pedido_con_productos_devuelve_total():
    pedido_vacio = Pedido()
    with pytest.raises(PedidoVacioError):
        pedido_vacio.cobrar()

    pedido = Pedido()
    pedido.agregar(Producto("Café", 2000, True, 1))

    assert pedido.cobrar() == 2000