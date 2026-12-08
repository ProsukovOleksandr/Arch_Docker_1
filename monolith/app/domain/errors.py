
class DomainError(Exception):
    """Базова помилка доменного рівня."""


class ProductValidationError(DomainError):
    """Помилка перевірки товару."""
