from pydantic import BaseModel
from typing import Optional


class MenuItemResponse(BaseModel):
    id: int
    restaurant_id: int
    name: str
    description: Optional[str] = None
    price: float
    category: Optional[str] = None
    image_url: Optional[str] = None
    ingredients: Optional[str] = None
    is_available: bool = True

    model_config = {"from_attributes": True}


class MenuItemCreate(BaseModel):
    restaurant_id: int
    name: str
    description: Optional[str] = None
    price: float
    category: Optional[str] = None
    image_url: Optional[str] = None
    ingredients: Optional[str] = None
