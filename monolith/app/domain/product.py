
from dataclasses import dataclass

from app.domain.validators import validate_product


@dataclass
class Product:
    id: int | None
    name: str
    price: float

    def __post_init__(self):
        validate_product(self.name, self.price)
        self.name = self.name.strip()
