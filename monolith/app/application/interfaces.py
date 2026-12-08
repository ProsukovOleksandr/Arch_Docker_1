
from abc import ABC, abstractmethod
from app.domain.product import Product


class ProductRepository(ABC):

    @abstractmethod
    def create(self, product: Product) -> Product:
        pass

    @abstractmethod
    def list(self) -> list[Product]:
        pass
