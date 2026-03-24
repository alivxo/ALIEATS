from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.cart import Cart, CartItem
from app.models.menu_item import MenuItem
from app.models.restaurant import Restaurant
from app.schemas.cart import AddToCartRequest, CartResponse, CartItemResponse, CartSummary
from app.utils.pricing import calculate_totals


def get_or_create_cart(user_id: int, restaurant_id: int, db: Session) -> Cart:
    cart = db.query(Cart).filter(Cart.user_id == user_id).first()
    if cart and cart.restaurant_id != restaurant_id:
        # Clear cart when switching restaurants
        db.delete(cart)
        db.commit()
        cart = None
    if not cart:
        cart = Cart(user_id=user_id, restaurant_id=restaurant_id)
        db.add(cart)
        db.commit()
        db.refresh(cart)
    return cart


def get_cart(user_id: int, db: Session) -> CartResponse | None:
    cart = db.query(Cart).filter(Cart.user_id == user_id).first()
    if not cart:
        return None
    return _build_cart_response(cart, db)


def add_item(user_id: int, req: AddToCartRequest, db: Session) -> CartResponse:
    menu_item = db.query(MenuItem).filter(MenuItem.id == req.menu_item_id, MenuItem.is_available == True).first()
    if not menu_item:
        raise HTTPException(status_code=404, detail="Menu item not found")

    cart = get_or_create_cart(user_id, menu_item.restaurant_id, db)

    existing_item = db.query(CartItem).filter(
        CartItem.cart_id == cart.id,
        CartItem.menu_item_id == req.menu_item_id,
    ).first()

    if existing_item:
        existing_item.quantity += req.quantity
    else:
        cart_item = CartItem(
            cart_id=cart.id,
            menu_item_id=req.menu_item_id,
            quantity=req.quantity,
            unit_price=menu_item.price,
            special_notes=req.special_notes,
        )
        db.add(cart_item)

    db.commit()
    db.refresh(cart)
    return _build_cart_response(cart, db)


def update_item(user_id: int, item_id: int, quantity: int, db: Session) -> CartResponse:
    cart = db.query(Cart).filter(Cart.user_id == user_id).first()
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")
    item = db.query(CartItem).filter(CartItem.id == item_id, CartItem.cart_id == cart.id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if quantity <= 0:
        db.delete(item)
    else:
        item.quantity = quantity
    db.commit()
    db.refresh(cart)
    return _build_cart_response(cart, db)


def remove_item(user_id: int, item_id: int, db: Session) -> CartResponse:
    return update_item(user_id, item_id, 0, db)


def clear_cart(user_id: int, db: Session):
    cart = db.query(Cart).filter(Cart.user_id == user_id).first()
    if cart:
        db.delete(cart)
        db.commit()


def get_cart_summary(user_id: int, db: Session) -> CartSummary:
    cart = db.query(Cart).filter(Cart.user_id == user_id).first()
    if not cart or not cart.items:
        return CartSummary(subtotal=0, tax_amount=0, delivery_fee=0, total=0, tax_rate=0)
    subtotal = sum(i.unit_price * i.quantity for i in cart.items)
    totals = calculate_totals(subtotal)
    return CartSummary(**totals)


def _build_cart_response(cart: Cart, db: Session) -> CartResponse:
    restaurant = db.query(Restaurant).filter(Restaurant.id == cart.restaurant_id).first()
    items = []
    subtotal = 0.0
    for ci in cart.items:
        item_total = ci.unit_price * ci.quantity
        subtotal += item_total
        items.append(CartItemResponse(
            id=ci.id,
            menu_item_id=ci.menu_item_id,
            quantity=ci.quantity,
            unit_price=ci.unit_price,
            special_notes=ci.special_notes,
            menu_item=ci.menu_item,
            item_total=round(item_total, 2),
        ))
    return CartResponse(
        id=cart.id,
        restaurant_id=cart.restaurant_id,
        restaurant_name=restaurant.name if restaurant else None,
        items=items,
        subtotal=round(subtotal, 2),
    )
