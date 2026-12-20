from decimal import Decimal

from pydantic import BaseModel, Field

from app.schemas.product import ProductOut


class CartItemAdd(BaseModel):
    product_id: int = Field(gt=0)
    quantity: int = Field(gt=0)


class CartItemOut(BaseModel):
    id: int
    product: ProductOut
    quantity: int


class CartOut(BaseModel):
    items: list[CartItemOut]
    total_price: Decimal
