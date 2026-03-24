from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.schemas.cart import CartResponse, CartSummary, AddToCartRequest, UpdateCartItemRequest
from app.services import cart_service

router = APIRouter(prefix="/cart", tags=["cart"])


@router.get("", response_model=CartResponse | None)
def get_cart(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return cart_service.get_cart(current_user.id, db)


@router.post("/items", response_model=CartResponse)
def add_item(req: AddToCartRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return cart_service.add_item(current_user.id, req, db)


@router.patch("/items/{item_id}", response_model=CartResponse)
def update_item(item_id: int, req: UpdateCartItemRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return cart_service.update_item(current_user.id, item_id, req.quantity, db)


@router.delete("/items/{item_id}", response_model=CartResponse)
def remove_item(item_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return cart_service.remove_item(current_user.id, item_id, db)


@router.delete("")
def clear_cart(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    cart_service.clear_cart(current_user.id, db)
    return {"message": "Cart cleared"}


@router.get("/summary", response_model=CartSummary)
def cart_summary(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return cart_service.get_cart_summary(current_user.id, db)
