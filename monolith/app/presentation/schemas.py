from pydantic import BaseModel, Field, ConfigDict


class CreateProductRequest(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    price: float = Field(gt=0)


class ProductResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    price: float


class ProductCreatedResponse(BaseModel):
    id: int