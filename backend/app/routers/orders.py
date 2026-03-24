from fastapi import APIRouter, Depends, BackgroundTasks
from sqlalchemy.orm import Session
from app.database import get_db
from app.dependencies import get_current_user
from app.models.user import User
from app.schemas.order import OrderResponse, OrderStatusResponse, CheckoutRequest
from app.services import order_service

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("", response_model=OrderResponse)
def checkout(
    req: CheckoutRequest,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return order_service.checkout(current_user.id, req, db, background_tasks)


@router.get("", response_model=list[OrderResponse])
def get_orders(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return order_service.get_orders(current_user.id, db)


@router.get("/{order_id}", response_model=OrderResponse)
def get_order(order_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return order_service.get_order(current_user.id, order_id, db)


@router.get("/{order_id}/status", response_model=OrderStatusResponse)
def order_status(order_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return order_service.get_order_status(current_user.id, order_id, db)


@router.patch("/{order_id}/cancel", response_model=OrderResponse)
def cancel_order(order_id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return order_service.cancel_order(current_user.id, order_id, db)
