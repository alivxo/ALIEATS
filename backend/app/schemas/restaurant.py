from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class RestaurantBase(BaseModel):
    google_place_id: str
    name: str
    address: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    phone: Optional[str] = None
    website: Optional[str] = None
    food_type: Optional[str] = None
    price_level: Optional[int] = None
    rating: Optional[float] = None
    total_ratings: Optional[int] = None
    photo_reference: Optional[str] = None
    opening_hours_json: Optional[str] = None
    is_open_now: Optional[bool] = None


class RestaurantResponse(RestaurantBase):
    id: int
    cached_at: Optional[datetime] = None

    model_config = {"from_attributes": True}


class RestaurantDetail(RestaurantResponse):
    opening_hours: Optional[List[str]] = None
    photos: Optional[List[str]] = None
