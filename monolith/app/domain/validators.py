
from app.domain.errors import ProductValidationError


def validate_product(name: str, price: float):
    if not isinstance(name, str) or not name.strip():
        raise ProductValidationError("Назва товару не може бути порожньою")

    if len(name.strip()) > 100:
        raise ProductValidationError("Назва товару не може перевищувати 100 символів")

    if isinstance(price, bool) or not isinstance(price, (int, float)):
        raise ProductValidationError("Ціна повинна бути числом")

    if price <= 0:
        raise ProductValidationError("Ціна повинна бути більшою за нуль")
