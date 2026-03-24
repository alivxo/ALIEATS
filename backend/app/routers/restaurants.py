from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.restaurant_service import search_restaurants, get_restaurant_detail, get_photo_url
from app.models.restaurant import Restaurant
from app.schemas.restaurant import RestaurantResponse

router = APIRouter(prefix="/restaurants", tags=["restaurants"])


@router.get("", response_model=list[RestaurantResponse])
async def list_restaurants(
    lat: float = Query(..., description="User latitude"),
    lng: float = Query(..., description="User longitude"),
    radius: int = Query(2000, description="Search radius in meters"),
    q: str = Query("", description="Search keyword"),
    db: Session = Depends(get_db),
):
    return await search_restaurants(lat, lng, radius, q, db)


@router.get("/{restaurant_id}")
async def get_restaurant(restaurant_id: int, db: Session = Depends(get_db)):
    return await get_restaurant_detail(restaurant_id, db)


@router.get("/{restaurant_id}/menu")
def get_menu(restaurant_id: int, db: Session = Depends(get_db)):
    from app.models.menu_item import MenuItem
    items = db.query(MenuItem).filter(
        MenuItem.restaurant_id == restaurant_id,
        MenuItem.is_available == True,
    ).order_by(MenuItem.category, MenuItem.sort_order).all()

    grouped: dict[str, list] = {}
    for item in items:
        cat = item.category or "Other"
        grouped.setdefault(cat, [])
        grouped[cat].append({
            "id": item.id,
            "name": item.name,
            "description": item.description,
            "price": item.price,
            "category": item.category,
            "image_url": item.image_url,
            "ingredients": item.ingredients,
        })
    return {"categories": grouped, "items": [dict(i.__dict__) for i in items if "_sa_instance_state" not in str(i)]}


@router.get("/photo/{photo_reference}")
def restaurant_photo(photo_reference: str, max_width: int = Query(800)):
    from fastapi.responses import RedirectResponse
    return RedirectResponse(url=get_photo_url(photo_reference, max_width))
