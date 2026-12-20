from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field

from app.schemas.product import ProductOut


class OrderCreate(BaseModel):
    shipping_address: str = Field(min_length=5)


class OrderItemOut(BaseModel):
    id: int
    product: ProductOut
    quantity: int
    unit_price: Decimal


class OrderOut(BaseModel):
    id: int
    status: str
    total_price: Decimal
    items: list[OrderItemOut]
    created_at: datetime
