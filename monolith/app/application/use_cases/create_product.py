
from app.application.dto import CreateProductDTO
from app.application.interfaces import ProductRepository
from app.domain.product import Product


class CreateProduct:

    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def execute(self, dto: CreateProductDTO) -> Product:
        product = Product(
            id=None,
            name=dto.name,
            price=dto.price
        )

        return self.repository.create(product)
