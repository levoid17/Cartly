from decimal import Decimal

from fastapi import APIRouter, Response, status

from app.schemas.cart import CartItemAdd, CartItemOut, CartOut
from app.schemas.product import ProductOut


router = APIRouter()

first_product = ProductOut(
    id=1,
    name="The Python Handbook",
    description="A practical guide to writing clear Python applications.",
    price=Decimal("24.99"),
    stock=42,
    image_url="https://placehold.co/600x800?text=Python+Handbook",
)

cart_items = [
    CartItemOut(id=1, product=first_product, quantity=2),
]


@router.get("", response_model=CartOut)
def get_cart():
    total = sum(
        (item.product.price * item.quantity for item in cart_items),
        start=Decimal("0"),
    )
    return CartOut(items=cart_items, total_price=total)


@router.post("/items", response_model=CartItemOut, status_code=status.HTTP_201_CREATED)
def add_cart_item(item_data: CartItemAdd):
    product = first_product if item_data.product_id == first_product.id else first_product.model_copy(
        update={"id": item_data.product_id, "name": "Selected Book"}
    )
    return CartItemOut(
        id=2,
        product=product,
        quantity=item_data.quantity,
    )


@router.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_cart_item(item_id: int):
    return Response(status_code=status.HTTP_204_NO_CONTENT)
