from decimal import Decimal

from fastapi import APIRouter, HTTPException, status

from app.schemas.product import ProductCreate, ProductOut


router = APIRouter()

products = [
    ProductOut(
        id=1,
        name="The Python Handbook",
        description="A practical guide to writing clear Python applications.",
        price=Decimal("24.99"),
        stock=42,
        image_url="https://placehold.co/600x800?text=Python+Handbook",
    ),
    ProductOut(
        id=2,
        name="Clean Code Companion",
        description="Patterns and habits for maintainable software.",
        price=Decimal("31.50"),
        stock=18,
        image_url="https://placehold.co/600x800?text=Clean+Code",
    ),
    ProductOut(
        id=3,
        name="Database Essentials",
        description="A beginner-friendly introduction to relational databases.",
        price=Decimal("27.75"),
        stock=25,
        image_url="https://placehold.co/600x800?text=Databases",
    ),
]


@router.get("", response_model=list[ProductOut])
def list_products():
    return products


@router.get("/{product_id}", response_model=ProductOut)
def get_product(product_id: int):
    product = next((item for item in products if item.id == product_id), None)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@router.post("", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
def create_product(product_data: ProductCreate):
    return ProductOut(id=4, **product_data.model_dump())
