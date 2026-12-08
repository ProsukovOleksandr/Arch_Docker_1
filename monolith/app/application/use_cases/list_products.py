
from app.application.interfaces import ProductRepository
from app.domain.product import Product


class ListProducts:

    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def execute(self) -> list[Product]:
        return self.repository.list()
