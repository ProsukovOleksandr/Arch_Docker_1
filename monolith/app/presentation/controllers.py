
from fastapi import APIRouter, HTTPException, status

from app.presentation.schemas import (
    CreateProductRequest,
    ProductResponse,
    ProductCreatedResponse,
)

from app.application.dto import CreateProductDTO
from app.application.use_cases.create_product import CreateProduct
from app.application.use_cases.list_products import ListProducts
from app.domain.errors import ProductValidationError
from app.dependencies import get_use_cases

router = APIRouter()


@router.get("/health")
def health_check():
    return {"status": "ok"}


@router.get("/products", response_model=list[ProductResponse])
def get_products():
    _, list_products = get_use_cases()
    return list_products.execute()


@router.post(
    "/products",
    response_model=ProductCreatedResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_product(request: CreateProductRequest):
    create_product_use_case, _ = get_use_cases()

    try:
        product = create_product_use_case.execute(
            CreateProductDTO(
                name=request.name,
                price=request.price,
            )
        )
        return {"id": product.id}

    except ProductValidationError as error:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=str(error),
        )
