from fastapi import FastAPI
from app.presentation.controllers import router

app = FastAPI(
    title="Layered Monolith API",
    description="API для керування товарами",
    version="1.0.0",
)

app.include_router(router)