import httpx
import math

NOMINATIM_URL = "https://nominatim.openstreetmap.org"
HEADERS = {"User-Agent": "AliEATS/1.0 (food delivery app)"}


async def get_directions(origin_lat: float, origin_lng: float, dest_lat: float, dest_lng: float) -> dict:
    """Estimate ETA using straight-line distance (no API key needed)."""
    dist_km = _haversine(origin_lat, origin_lng, dest_lat, dest_lng)
    # Assume average delivery speed of 25 km/h in city traffic
    duration_minutes = max(10, int((dist_km / 25) * 60) + 8)
    return {
        "duration_minutes": duration_minutes,
        "distance_km": round(dist_km, 2),
        "polyline": None,
    }


async def geocode_address(address: str) -> dict | None:
    try:
        async with httpx.AsyncClient(headers=HEADERS) as client:
            resp = await client.get(
                f"{NOMINATIM_URL}/search",
                params={"q": address, "format": "json", "limit": 1},
                timeout=10,
            )
            results = resp.json()
    except Exception:
        return None

    if not results:
        return None

    return {
        "lat": float(results[0]["lat"]),
        "lng": float(results[0]["lon"]),
        "formatted_address": results[0].get("display_name"),
    }


def _haversine(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2) ** 2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2) ** 2
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
