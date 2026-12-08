
from app.application.interfaces import ProductRepository
from app.domain.product import Product
from app.infrastructure.database import SessionLocal
from app.infrastructure.models import ProductModel


class PostgresProductRepository(ProductRepository):

    def create(self, product: Product) -> Product:
        db = SessionLocal()

        try:
            db_product = ProductModel(
                name=product.name,
                price=product.price
            )

            db.add(db_product)
            db.commit()
            db.refresh(db_product)

            return Product(
                id=db_product.id,
                name=db_product.name,
                price=float(db_product.price)
            )

        except Exception:
            db.rollback()
            raise

        finally:
            db.close()

    def list(self) -> list[Product]:
        db = SessionLocal()

        try:
            products = db.query(ProductModel).all()

            return [
                Product(
                    id=item.id,
                    name=item.name,
                    price=float(item.price)
                )
                for item in products
            ]

        finally:
            db.close()
