from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from uuid import UUID, uuid4
from datetime import datetime
from typing import List

router = APIRouter()


# ----- Модели -----
class OrderItem(BaseModel):
    product_id: UUID
    product_name: str
    size: str
    quantity: int


class Order(BaseModel):
    id: UUID
    status: str
    order: List[OrderItem]
    created_at: datetime


class OrderCreate(BaseModel):
    status: str
    order: List[OrderItem]


# ----- Хранилище -----
orders_db: List[Order] = []


# ----- Эндпоинты -----
@router.get("/orders", response_model=List[Order])
def get_orders():
    return orders_db


@router.post("/orders", response_model=Order, status_code=201)
def create_order(order: OrderCreate):
    new_order = Order(
        id=uuid4(),
        status=order.status,
        order=order.order,
        created_at=datetime.utcnow()
    )
    orders_db.append(new_order)
    return new_order


@router.get("/orders/{order_id}", response_model=Order)
def get_order(order_id: UUID):
    for o in orders_db:
        if o.id == order_id:
            return o
    raise HTTPException(status_code=404, detail="Order not found")


@router.put("/orders/{order_id}", response_model=Order)
def update_order(order_id: UUID, order_update: OrderCreate):
    for i, o in enumerate(orders_db):
        if o.id == order_id:
            updated_order = Order(
                id=o.id,
                status=order_update.status,
                order=order_update.order,
                created_at=o.created_at
            )
            orders_db[i] = updated_order
            return updated_order
    raise HTTPException(status_code=404, detail="Order not found")


@router.delete("/orders/{order_id}", status_code=204)
def delete_order(order_id: UUID):
    for i, o in enumerate(orders_db):
        if o.id == order_id:
            orders_db.pop(i)
            return
    raise HTTPException(status_code=404, detail="Order not found")


@router.post("/orders/{order_id}/cancel", status_code=204)
def cancel_order(order_id: UUID):
    for o in orders_db:
        if o.id == order_id:
            o.status = "canceled"
            return
    raise HTTPException(status_code=404, detail="Order not found")


@router.post("/orders/{order_id}/pay", status_code=204)
def pay_order(order_id: UUID):
    for o in orders_db:
        if o.id == order_id:
            o.status = "paid"
            return
    raise HTTPException(status_code=404, detail="Order not found")