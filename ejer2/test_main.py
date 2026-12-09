import pytest
import main

def test_recargo():
    latte = main.Bebida("Latte", 2800, False, 3, 500)
    assert round(latte.precio()) == 3920