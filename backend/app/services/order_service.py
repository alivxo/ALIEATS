import math
from sqlalchemy.orm import Session
from fastapi import HTTPException, BackgroundTasks
from app.models.cart import Cart
from app.models.order import Order, OrderItem
from app.models.restaurant import Restaurant
from app.schemas.order import CheckoutRequest, OrderResponse, OrderStatusResponse, OrderItemResponse
from app.services.cart_service import clear_cart
from app.utils.pricing import calculate_totals, haversine_km

ORDER_STATUSES = ["pending", "confirmed", "preparing", "out_for_delivery", "delivered"]


def checkout(user_id: int, req: CheckoutRequest, db: Session, background_tasks: BackgroundTasks) -> OrderResponse:
    cart = db.query(Cart).filter(Cart.user_id == user_id).first()
    if not cart or not cart.items:
        raise HTTPException(status_code=400, detail="Cart is empty")

    restaurant = db.query(Restaurant).filter(Restaurant.id == cart.restaurant_id).first()
    subtotal = sum(ci.unit_price * ci.quantity for ci in cart.items)

    dist_km = 3.0
    if req.delivery_lat and req.delivery_lng and restaurant.latitude and restaurant.longitude:
        dist_km = haversine_km(restaurant.latitude, restaurant.longitude, req.delivery_lat, req.delivery_lng)

    totals = calculate_totals(subtotal, dist_km)
    estimated_minutes = max(20, int(dist_km * 4) + 15)

    order = Order(
        user_id=user_id,
        restaurant_id=cart.restaurant_id,
        status="pending",
        subtotal=totals["subtotal"],
        tax_amount=totals["tax_amount"],
        delivery_fee=totals["delivery_fee"],
        total_amount=totals["total"],
        delivery_address=req.delivery_address,
        delivery_lat=req.delivery_lat,
        delivery_lng=req.delivery_lng,
        estimated_minutes=estimated_minutes,
        driver_lat=restaurant.latitude,
        driver_lng=restaurant.longitude,
        special_instructions=req.special_instructions,
    )
    db.add(order)
    db.flush()

    for ci in cart.items:
        oi = OrderItem(
            order_id=order.id,
            menu_item_id=ci.menu_item_id,
            item_name=ci.menu_item.name,
            quantity=ci.quantity,
            unit_price=ci.unit_price,
            subtotal=round(ci.unit_price * ci.quantity, 2),
        )
        db.add(oi)

    db.commit()
    db.refresh(order)
    clear_cart(user_id, db)

    background_tasks.add_task(simulate_order_progress, order.id, db)

    return _build_order_response(order, db)


def get_orders(user_id: int, db: Session) -> list[OrderResponse]:
    orders = db.query(Order).filter(Order.user_id == user_id).order_by(Order.placed_at.desc()).all()
    return [_build_order_response(o, db) for o in orders]


def get_order(user_id: int, order_id: int, db: Session) -> OrderResponse:
    order = db.query(Order).filter(Order.id == order_id, Order.user_id == user_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return _build_order_response(order, db)


def get_order_status(user_id: int, order_id: int, db: Session) -> OrderStatusResponse:
    order = db.query(Order).filter(Order.id == order_id, Order.user_id == user_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    restaurant = db.query(Restaurant).filter(Restaurant.id == order.restaurant_id).first()
    return OrderStatusResponse(
        id=order.id,
        status=order.status,
        estimated_minutes=order.estimated_minutes,
        driver_lat=order.driver_lat,
        driver_lng=order.driver_lng,
        restaurant_lat=restaurant.latitude if restaurant else None,
        restaurant_lng=restaurant.longitude if restaurant else None,
        delivery_lat=order.delivery_lat,
        delivery_lng=order.delivery_lng,
    )


def cancel_order(user_id: int, order_id: int, db: Session) -> OrderResponse:
    order = db.query(Order).filter(Order.id == order_id, Order.user_id == user_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    if order.status not in ("pending", "confirmed"):
        raise HTTPException(status_code=400, detail="Order cannot be cancelled at this stage")
    order.status = "cancelled"
    db.commit()
    db.refresh(order)
    return _build_order_response(order, db)


async def simulate_order_progress(order_id: int, db: Session):
    """Simulates order status updates and driver movement in background."""
    import asyncio
    status_delays = [
        ("confirmed", 10),
        ("preparing", 30),
        ("out_for_delivery", 60),
        ("delivered", 180),
    ]
    for status, delay in status_delays:
        await asyncio.sleep(delay)
        order = db.query(Order).filter(Order.id == order_id).first()
        if not order or order.status == "cancelled":
            break
        order.status = status
        if status == "out_for_delivery":
            restaurant = db.query(Restaurant).filter(Restaurant.id == order.restaurant_id).first()
            if restaurant and order.delivery_lat and order.delivery_lng:
                order.driver_lat = restaurant.latitude
                order.driver_lng = restaurant.longitude
        elif status == "delivered":
            order.driver_lat = order.delivery_lat
            order.driver_lng = order.delivery_lng
            from datetime import datetime, timezone
            order.delivered_at = datetime.now(timezone.utc)
        db.commit()


def _build_order_response(order: Order, db: Session) -> OrderResponse:
    restaurant = db.query(Restaurant).filter(Restaurant.id == order.restaurant_id).first()
    items = [
        OrderItemResponse(
            id=oi.id,
            menu_item_id=oi.menu_item_id,
            item_name=oi.item_name,
            quantity=oi.quantity,
            unit_price=oi.unit_price,
            subtotal=oi.subtotal,
        )
        for oi in order.items
    ]
    return OrderResponse(
        id=order.id,
        restaurant_id=order.restaurant_id,
        restaurant_name=restaurant.name if restaurant else None,
        status=order.status,
        subtotal=order.subtotal,
        tax_amount=order.tax_amount,
        delivery_fee=order.delivery_fee,
        total_amount=order.total_amount,
        delivery_address=order.delivery_address,
        delivery_lat=order.delivery_lat,
        delivery_lng=order.delivery_lng,
        estimated_minutes=order.estimated_minutes,
        driver_lat=order.driver_lat,
        driver_lng=order.driver_lng,
        special_instructions=order.special_instructions,
        placed_at=order.placed_at,
        items=items,
    )
