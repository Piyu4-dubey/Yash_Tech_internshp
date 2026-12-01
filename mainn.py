from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI(
    title="Fastapi training class",
    description="my first fastapp ",
    version="1.0.0"
)

# Mock database
products_db = {
    1: {"name": "Laptop", "price": 2300},
    2: {"name": "mobile", "price": 3400}
}

# 1. Pydantic Response Model for Type Safety & Automatic Documentation
class ProductResponse(BaseModel):
    name: str
    price: int

# --- ROOT ROUTES ---

@app.get("/")
def wish():
    return "welcome to web app" 

@app.get("/health")
async def health_check() -> dict[str, str]:
    return {"status": "ok"}

# --- PRODUCT ROUTES ---

# Specific product fetch from mock DB
@app.get("/products/{product_id}", response_model=ProductResponse)
def get_product_by_id(product_id: int):
    if product_id not in products_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    return products_db[product_id]

# Changed function name to prevent overwriting previous route
@app.get("/items/{product_id}")
async def get_mock_item(product_id: int) -> dict[str, int | str]:
    return {"product_id": product_id, "name": "Laptop"}

# Default main app utility function
def main_api():
    return {
        "message": "shop cart"
    }

# --- ROUTER IMPORTS (Uncomment when file exists) ---
# from app.routers.products import router as product_router
# app.include_router(product_router, prefix="/products", tags=["Products API"])
