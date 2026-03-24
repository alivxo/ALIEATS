from fastapi import APIRouter, Query, Depends
from app.dependencies import get_current_user
from app.models.user import User
from app.services.maps_service import get_directions, geocode_address

router = APIRouter(prefix="/maps", tags=["maps"])


@router.get("/directions")
async def directions(
    origin_lat: float = Query(...),
    origin_lng: float = Query(...),
    dest_lat: float = Query(...),
    dest_lng: float = Query(...),
    current_user: User = Depends(get_current_user),
):
    return await get_directions(origin_lat, origin_lng, dest_lat, dest_lng)


@router.get("/geocode")
async def geocode(address: str = Query(...), current_user: User = Depends(get_current_user)):
    result = await geocode_address(address)
    if not result:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Address not found")
    return result
