from datetime import datetime

from pydantic import BaseModel, Field, conlist, conint
from enum import Enum
from typing import List, Optional, Annotated
from uuid import UUID




class Size(Enum):
    S = "S"
    M = "M"
    L = "L"
    XL = "XL"

class Status(Enum):
    PENDING = "pending"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


class OrderItemSchema(BaseModel):
    product_id: UUID
    product_name: str
    size: Size
    quantity: Optional[Annotated[int, conint(ge=1, lt=99, strict=True)]] = 1

class CreateOrderSchema(BaseModel):
    order: Annotated[List[OrderItemSchema], Field(min_items=1)]

class GetOrderSchema(CreateOrderSchema):
    id: UUID
    status: Status
    created_at: datetime

class GetOrdersSchema(BaseModel):
    orders: List[GetOrderSchema]