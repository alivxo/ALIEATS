from pydantic import BaseModel
from typing import Optional, List
from app.schemas.menu_item import MenuItemResponse


class CartItemResponse(BaseModel):
    id: int
    menu_item_id: int
    quantity: int
    unit_price: float
    special_notes: Optional[str] = None
    menu_item: Optional[MenuItemResponse] = None
    item_total: float = 0.0

    model_config = {"from_attributes": True}


class CartResponse(BaseModel):
    id: int
    restaurant_id: int
    restaurant_name: Optional[str] = None
    items: List[CartItemResponse] = []
    subtotal: float = 0.0

    model_config = {"from_attributes": True}


class CartSummary(BaseModel):
    subtotal: float
    tax_amount: float
    delivery_fee: float
    total: float
    tax_rate: float


class AddToCartRequest(BaseModel):
    menu_item_id: int
    quantity: int = 1
    special_notes: Optional[str] = None


class UpdateCartItemRequest(BaseModel):
    quantity: int
