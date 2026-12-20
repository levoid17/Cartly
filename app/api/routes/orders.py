from datetime import datetime, timezone
from decimal import Decimal

from fastapi import APIRouter, HTTPException, status

from app.schemas.order import OrderCreate, OrderItemOut, OrderOut
from app.schemas.product import ProductOut


router = APIRouter()

product = ProductOut(
    id=1,
    name="The Python Handbook",
    description="A practical guide to writing clear Python applications.",
    price=Decimal("24.99"),
    stock=42,
    image_url="https://placehold.co/600x800?text=Python+Handbook",
)

order_items = [
    OrderItemOut(
        id=1,
        product=product,
        quantity=2,
        unit_price=Decimal("24.99"),
    ),
]

orders = [
    OrderOut(
        id=101,
        status="processing",
        total_price=Decimal("49.98"),
        items=order_items,
        created_at=datetime(2026, 12, 20, 10, 30, tzinfo=timezone.utc),
    ),
]


@router.post("", response_model=OrderOut, status_code=status.HTTP_201_CREATED)
def create_order(order_data: OrderCreate):
    return OrderOut(
        id=102,
        status="processing",
        total_price=Decimal("49.98"),
        items=order_items,
        created_at=datetime.now(timezone.utc),
    )


@router.get("", response_model=list[OrderOut])
def list_orders():
    return orders


@router.get("/{order_id}", response_model=OrderOut)
def get_order(order_id: int):
    order = next((item for item in orders if item.id == order_id), None)
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return order
