
from app.infrastructure.product_repository import PostgresProductRepository
from app.application.use_cases.create_product import CreateProduct
from app.application.use_cases.list_products import ListProducts


def get_use_cases():
    repository = PostgresProductRepository()

    return (
        CreateProduct(repository),
        ListProducts(repository),
    )
