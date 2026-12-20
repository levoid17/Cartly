from decimal import Decimal

from pydantic import BaseModel, Field


class ProductCreate(BaseModel):
    name: str = Field(min_length=1)
    description: str
    price: Decimal = Field(gt=0)
    stock: int = Field(ge=0)
    image_url: str


class ProductOut(BaseModel):
    id: int
    name: str
    description: str
    price: Decimal
    stock: int
    image_url: str
