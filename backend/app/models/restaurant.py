from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class Restaurant(Base):
    __tablename__ = "restaurants"

    id = Column(Integer, primary_key=True, index=True)
    google_place_id = Column(String(255), unique=True, nullable=False, index=True)
    name = Column(String(200), nullable=False)
    address = Column(String(400))
    latitude = Column(Float)
    longitude = Column(Float)
    phone = Column(String(30))
    website = Column(String(500))
    food_type = Column(String(100))
    price_level = Column(Integer)
    rating = Column(Float)
    total_ratings = Column(Integer, default=0)
    photo_reference = Column(String(500))
    opening_hours_json = Column(Text)
    is_open_now = Column(Boolean)
    cached_at = Column(DateTime, server_default=func.now())

    menu_items = relationship("MenuItem", back_populates="restaurant", cascade="all, delete-orphan")
    carts = relationship("Cart", back_populates="restaurant")
    orders = relationship("Order", back_populates="restaurant")
