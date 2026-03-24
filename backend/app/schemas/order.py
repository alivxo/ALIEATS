from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class OrderItemResponse(BaseModel):
    id: int
    menu_item_id: int
    item_name: str
    quantity: int
    unit_price: float
    subtotal: float

    model_config = {"from_attributes": True}


class OrderResponse(BaseModel):
    id: int
    restaurant_id: int
    restaurant_name: Optional[str] = None
    status: str
    subtotal: float
    tax_amount: float
    delivery_fee: float
    total_amount: float
    delivery_address: str
    delivery_lat: Optional[float] = None
    delivery_lng: Optional[float] = None
    estimated_minutes: Optional[int] = None
    driver_lat: Optional[float] = None
    driver_lng: Optional[float] = None
    special_instructions: Optional[str] = None
    placed_at: Optional[datetime] = None
    items: List[OrderItemResponse] = []

    model_config = {"from_attributes": True}


class OrderStatusResponse(BaseModel):
    id: int
    status: str
    estimated_minutes: Optional[int] = None
    driver_lat: Optional[float] = None
    driver_lng: Optional[float] = None
    restaurant_lat: Optional[float] = None
    restaurant_lng: Optional[float] = None
    delivery_lat: Optional[float] = None
    delivery_lng: Optional[float] = None


class CheckoutRequest(BaseModel):
    delivery_address: str
    delivery_lat: Optional[float] = None
    delivery_lng: Optional[float] = None
    special_instructions: Optional[str] = None
