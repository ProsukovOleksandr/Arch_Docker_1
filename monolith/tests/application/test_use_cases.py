
import pytest

from app.application.dto import CreateProductDTO
from app.application.use_cases.create_product import CreateProduct
from app.application.use_cases.list_products import ListProducts
from app.domain.errors import ProductValidationError
from app.domain.product import Product


class MockProductRepository:

    def __init__(self):
        self.products = []

    def create(self, product):
        product.id = len(self.products) + 1
        self.products.append(product)
        return product

    def list(self):
        return self.products


def test_create_product():
    repository = MockProductRepository()
    use_case = CreateProduct(repository)

    dto = CreateProductDTO(
        name="Desk",
        price=199.9
    )

    product = use_case.execute(dto)

    assert product.id == 1
    assert product.name == "Desk"
    assert product.price == 199.9


def test_create_product_invalid_data():
    repository = MockProductRepository()
    use_case = CreateProduct(repository)

    dto = CreateProductDTO(
        name="",
        price=100
    )

    with pytest.raises(ProductValidationError):
        use_case.execute(dto)


def test_list_products():
    repository = MockProductRepository()

    repository.create(Product(
        id=None,
        name="Desk",
        price=199.9
    ))

    repository.create(Product(
        id=None,
        name="Chair",
        price=99.9
    ))

    use_case = ListProducts(repository)

    products = use_case.execute()

    assert len(products) == 2
    assert products[0].name == "Desk"
    assert products[1].name == "Chair"
