
import pytest

from app.domain.product import Product
from app.domain.errors import ProductValidationError


def test_create_valid_product():
    product = Product(
        id=1,
        name="Desk",
        price=199.9
    )

    assert product.id == 1
    assert product.name == "Desk"
    assert product.price == 199.9


def test_empty_product_name():
    with pytest.raises(ProductValidationError):
        Product(id=None, name="", price=100)


def test_negative_product_price():
    with pytest.raises(ProductValidationError):
        Product(id=None, name="Desk", price=-10)


def test_zero_product_price():
    with pytest.raises(ProductValidationError):
        Product(id=None, name="Desk", price=0)


def test_product_name_too_long():
    with pytest.raises(ProductValidationError):
        Product(id=None, name="A" * 101, price=100)
