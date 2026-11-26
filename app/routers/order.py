from sqlmodel import Session
from fastapi import HTTPException, Depends, APIRouter
from app.database import get_session
from app.schemas.order import OrderCreate, OrderRead, OrderUpdate
from app.crud.order import (create_order, get_order_by_number_id, get_orders_by_is_active,
            get_orders_by_limit_price, get_orders_by_min_max, update_order, delete_order)
from app.enums import UserRole
from app.security import require_roles


router = APIRouter(tags=['Orders'])



@router.post('/', response_model=OrderRead, status_code=201)
def order_create(order_in:OrderCreate, session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.USER, UserRole.ADMIN,
        UserRole.DIRECTOR, UserRole.MANAGER))):
    db_order = create_order(session=session, order_in=order_in)
    if not db_order:
        raise HTTPException(status_code=400, 
                detail=f"Не коректно введені дані замовлення")
    return db_order




@router.get('/is_active', response_model=list[OrderRead], status_code=200)
def orders_by_is_active_get(session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.ACCOUNTANT, UserRole.ADMIN,
        UserRole.MANAGER, UserRole.DIRECTOR))):
    db_orders = get_orders_by_is_active(session=session)
    if not db_orders:
        raise HTTPException(status_code=404, 
                detail=f"Активні замовлення відсутні")
    return db_orders



@router.get('/limit_price', response_model=list[OrderRead], status_code=200)
def orders_by_limit_price_get(skip:int=0, limit:int=50, 
                session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.ACCOUNTANT, UserRole.ADMIN,
        UserRole.MANAGER, UserRole.DIRECTOR))):
    db_orders = get_orders_by_limit_price(session=session, skip=skip, 
                    limit=limit)
    if not db_orders:
        raise HTTPException(status_code=404, 
                detail=f"Замовлення відсутні")
    return db_orders



@router.get('/min_id/max_id', response_model=list[OrderRead], status_code=200)
def orders_by_min_max_get(min_id:int | None=None, max_id:int | None=None,
                session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.ACCOUNTANT, UserRole.ADMIN,
            UserRole.MANAGER, UserRole.DIRECTOR))):
    db_orders = get_orders_by_min_max(session=session, min_id=min_id, 
                    max_id=max_id)
    if not db_orders:
        raise HTTPException(status_code=404,
                detail=f"Замовлення за мінімальним {min_id} та максимальним {max_id} значенням відсутне")
    return db_orders




@router.get('/{number_id}', response_model=OrderRead, status_code=200)
def order_by_number_id_get(number_id:int, session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.ACCOUNTANT, UserRole.ADMIN,
            UserRole.MANAGER, UserRole.DIRECTOR))):
    db_order = get_order_by_number_id(session=session, number_id=number_id)
    if not db_order:
        raise HTTPException(status_code=404, 
                    detail=f"Замовлення за номером {number_id} відсутнє")
    return db_order




@router.patch('/{order_id}', response_model=OrderRead, status_code=200)
def order_update(order_id:int, order_in:OrderUpdate, 
                session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.MANAGER, UserRole.DIRECTOR,
        UserRole.ADMIN))):
    db_order = update_order(session=session, order_id=order_id,
                order_in=order_in)
    if not db_order:
        raise HTTPException(status_code=404, 
                    detail=f"Замовлення за номером {order_id} відсутнє")
    return db_order 





@router.delete('/{order_id}', response_model=OrderRead, status_code=200)
def order_delete(order_id:int, session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN))):
    db_order = delete_order(session=session, order_id=order_id)
    if not db_order:
        raise HTTPException(status_code=404, 
                detail=f"Замовлення за номером {order_id} відсутнє")
    return db_order

