
from sqlalchemy import Column, Integer, String, Numeric, CheckConstraint

from app.infrastructure.database import Base


class ProductModel(Base):
    __tablename__ = "products"

    __table_args__ = (
        CheckConstraint(
            "price > 0",
            name="check_product_price"
        ),
    )

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    price = Column(Numeric(10, 2), nullable=False)
