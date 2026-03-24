import httpx
import json
from datetime import datetime, timedelta, timezone
from sqlalchemy.orm import Session
from app.models.restaurant import Restaurant

OVERPASS_URL = "https://overpass-api.de/api/interpreter"
NOMINATIM_URL = "https://nominatim.openstreetmap.org"
CACHE_TTL_HOURS = 24
HEADERS = {"User-Agent": "AliEATS/1.0 (food delivery app)"}

# Curated food photos by cuisine type (stable Unsplash photo IDs)
CUISINE_PHOTOS = {
    "pizza":       "https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=600&q=80",
    "burger":      "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=600&q=80",
    "sushi":       "https://images.unsplash.com/photo-1617196034183-421b4040ed20?w=600&q=80",
    "chinese":     "https://images.unsplash.com/photo-1563245372-f21724e3856d?w=600&q=80",
    "mexican":     "https://images.unsplash.com/photo-1565299585323-38d6b0865b47?w=600&q=80",
    "italian":     "https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=600&q=80",
    "indian":      "https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=600&q=80",
    "thai":        "https://images.unsplash.com/photo-1562565652-a0d8f0c59eb4?w=600&q=80",
    "american":    "https://images.unsplash.com/photo-1550547660-d9450f859349?w=600&q=80",
    "japanese":    "https://images.unsplash.com/photo-1617196034183-421b4040ed20?w=600&q=80",
    "seafood":     "https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?w=600&q=80",
    "cafe":        "https://images.unsplash.com/photo-1501339847302-ac426a4a7cbb?w=600&q=80",
    "sandwich":    "https://images.unsplash.com/photo-1554433607-66b5efe9d304?w=600&q=80",
    "kebab":       "https://images.unsplash.com/photo-1633321702518-7feccafb94d5?w=600&q=80",
    "default":     "https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=600&q=80",
}

CUISINE_LABEL = {
    "pizza": "Pizza", "burger": "Burgers", "burgers": "Burgers",
    "sushi": "Sushi", "chinese": "Chinese", "mexican": "Mexican",
    "italian": "Italian", "indian": "Indian", "thai": "Thai",
    "american": "American", "japanese": "Japanese", "seafood": "Seafood",
    "coffee_shop": "Cafe", "cafe": "Cafe", "sandwich": "Sandwiches",
    "kebab": "Kebab", "greek": "Greek", "french": "French",
    "korean": "Korean", "vietnamese": "Vietnamese", "mediterranean": "Mediterranean",
}


def _is_stale(restaurant: Restaurant) -> bool:
    if not restaurant.cached_at:
        return True
    age = datetime.now(timezone.utc) - restaurant.cached_at.replace(tzinfo=timezone.utc)
    return age > timedelta(hours=CACHE_TTL_HOURS)


def _get_photo(cuisine: str) -> str:
    if not cuisine:
        return CUISINE_PHOTOS["default"]
    for key in cuisine.lower().replace(";", ",").split(","):
        key = key.strip()
        if key in CUISINE_PHOTOS:
            return CUISINE_PHOTOS[key]
    return CUISINE_PHOTOS["default"]


def _parse_cuisine(raw: str) -> str:
    if not raw:
        return "Restaurant"
    first = raw.lower().split(";")[0].split(",")[0].strip()
    return CUISINE_LABEL.get(first, first.title())


def _build_address(tags: dict) -> str:
    parts = []
    if tags.get("addr:housenumber"):
        parts.append(tags["addr:housenumber"])
    if tags.get("addr:street"):
        parts.append(tags["addr:street"])
    if tags.get("addr:city"):
        parts.append(tags["addr:city"])
    return ", ".join(parts) if parts else tags.get("addr:full", "")


async def search_restaurants(lat: float, lng: float, radius: int, keyword: str, db: Session) -> list[Restaurant]:
    # Build Overpass QL query
    amenities = ["restaurant", "cafe", "fast_food", "food_court"]
    filters = ""
    if keyword:
        filters = f'["name"~"{keyword}",i]'

    union = "\n".join(
        f'node["amenity"="{a}"]{filters}(around:{radius},{lat},{lng});'
        for a in amenities
    )
    query = f"[out:json][timeout:20];\n({union});\nout body;"

    try:
        async with httpx.AsyncClient(headers=HEADERS) as client:
            resp = await client.post(OVERPASS_URL, data={"data": query}, timeout=20)
            data = resp.json()
    except Exception as e:
        print(f"[Overpass] Error: {e}")
        return db.query(Restaurant).limit(20).all()

    results = []
    seen_ids = set()

    for element in data.get("elements", [])[:30]:
        tags = element.get("tags", {})
        name = tags.get("name")
        if not name or name in seen_ids:
            continue
        seen_ids.add(name)

        place_id = f"osm_{element['id']}"
        elem_lat = element.get("lat", lat)
        elem_lng = element.get("lon", lng)
        cuisine_raw = tags.get("cuisine", "")
        food_type = _parse_cuisine(cuisine_raw)
        photo = _get_photo(cuisine_raw)
        address = _build_address(tags)
        hours_raw = tags.get("opening_hours", "")

        existing = db.query(Restaurant).filter(Restaurant.google_place_id == place_id).first()

        if existing and not _is_stale(existing):
            results.append(existing)
            continue

        if existing:
            existing.name = name
            existing.address = address
            existing.latitude = elem_lat
            existing.longitude = elem_lng
            existing.food_type = food_type
            existing.photo_reference = photo
            existing.phone = tags.get("phone") or tags.get("contact:phone")
            existing.website = tags.get("website") or tags.get("contact:website")
            existing.opening_hours_json = json.dumps([hours_raw]) if hours_raw else None
            existing.cached_at = datetime.now(timezone.utc)
            db.commit()
            db.refresh(existing)
            results.append(existing)
        else:
            restaurant = Restaurant(
                google_place_id=place_id,
                name=name,
                address=address,
                latitude=elem_lat,
                longitude=elem_lng,
                food_type=food_type,
                photo_reference=photo,
                phone=tags.get("phone") or tags.get("contact:phone"),
                website=tags.get("website") or tags.get("contact:website"),
                opening_hours_json=json.dumps([hours_raw]) if hours_raw else None,
                is_open_now=None,
                rating=None,
                cached_at=datetime.now(timezone.utc),
            )
            db.add(restaurant)
            db.commit()
            db.refresh(restaurant)
            results.append(restaurant)

    return results


async def get_restaurant_detail(restaurant_id: int, db: Session) -> dict:
    restaurant = db.query(Restaurant).filter(Restaurant.id == restaurant_id).first()
    if not restaurant:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Restaurant not found")

    hours = []
    if restaurant.opening_hours_json:
        try:
            hours = json.loads(restaurant.opening_hours_json)
        except Exception:
            pass

    return {
        "id": restaurant.id,
        "google_place_id": restaurant.google_place_id,
        "name": restaurant.name,
        "address": restaurant.address,
        "latitude": restaurant.latitude,
        "longitude": restaurant.longitude,
        "phone": restaurant.phone,
        "website": restaurant.website,
        "food_type": restaurant.food_type,
        "price_level": restaurant.price_level,
        "rating": restaurant.rating,
        "total_ratings": restaurant.total_ratings,
        "photo_reference": restaurant.photo_reference,
        "is_open_now": restaurant.is_open_now,
        "opening_hours": hours,
        "photos": [restaurant.photo_reference] if restaurant.photo_reference else [],
    }


def get_photo_url(photo_reference: str, max_width: int = 800) -> str:
    # photo_reference is now a direct URL
    return photo_reference
