import math
from app.config import get_settings

settings = get_settings()


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2) ** 2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2) ** 2
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def calculate_delivery_fee(distance_km: float = 3.0) -> float:
    return round(settings.delivery_fee_base + settings.delivery_fee_per_km * distance_km, 2)


def calculate_tax(subtotal: float) -> float:
    return round(subtotal * settings.tax_rate, 2)


def calculate_totals(subtotal: float, distance_km: float = 3.0) -> dict:
    tax = calculate_tax(subtotal)
    fee = calculate_delivery_fee(distance_km)
    if subtotal >= settings.free_delivery_threshold:
        fee = 0.0
    return {
        "subtotal": round(subtotal, 2),
        "tax_amount": tax,
        "delivery_fee": fee,
        "total": round(subtotal + tax + fee, 2),
        "tax_rate": settings.tax_rate,
    }
