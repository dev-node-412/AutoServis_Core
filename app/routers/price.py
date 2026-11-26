from sqlmodel import Session
from fastapi import HTTPException, Depends, APIRouter
from app.database import get_session
from app.schemas.price import PriceCreate, PriceRead, PriceUpdate
from app.crud.price import (create_price, get_price_by_id, get_prices_by_limit,
        get_prices_by_min_max_amount, get_prices_is_active, update_price,
        delete_price)
from app.enums import UserRole
from app.security import require_roles, get_current_user
from app.models.user import User



router = APIRouter(tags=['Prices'])



@router.post('/', response_model=PriceRead, status_code=201)
def price_create(price_in:PriceCreate, session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.ACCOUNTANT, UserRole.ADMIN,
            UserRole.DIRECTOR))):
    db_price = create_price(session=session, price_in=price_in)
    if not db_price:
        raise HTTPException(status_code=400, 
                detail=f"Не коректно введені дані для прайса")
    return db_price




@router.get('/is_active', response_model=list[PriceRead], status_code=200)
def prices_by_is_active_get(session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.ACCOUNTANT, UserRole.ADMIN,
                UserRole.DIRECTOR, UserRole.MANAGER))):
    db_prices = get_prices_is_active(session=session)
    if not db_prices:
        raise HTTPException(status_code=404, 
            detail= f"Активні прайси відсутні")
    return db_prices


@router.get('/limit', response_model=list[PriceRead], status_code=200)
def prices_by_limit_get(skip:int=0, limit:int=50,
        session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.ACCOUNTANT, UserRole.ADMIN,
            UserRole.DIRECTOR, UserRole.MANAGER))):
    db_prices = get_prices_by_limit(session=session, skip=skip, limit=limit)
    if not db_prices:
        raise HTTPException(status_code=404, 
                detail=f"Прайси відсутні")
    return db_prices




@router.get('/min_amount/max_amount', response_model=list[PriceRead], status_code=200)
def price_by_min_max_amount_get(min_amount:float | None=None,
        max_amount:float | None=None, session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.ACCOUNTANT, UserRole.ADMIN,
            UserRole.DIRECTOR, UserRole.MANAGER))):
    db_prices = get_prices_by_min_max_amount(session=session,
            min_amount=min_amount, max_amount=max_amount)
    if not db_prices:
        raise HTTPException(status_code=404, 
            detail=f"Прайси за мінімальним {min_amount} та максимальним {max_amount} значенням відсутні")
    return db_prices




@router.get('/{price_id}', response_model=PriceRead, status_code=200)
def price_by_id_get(price_id:int, 
            session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.ACCOUNTANT, UserRole.ADMIN,
            UserRole.DIRECTOR, UserRole.MANAGER))):
    db_price = get_price_by_id(session=session, price_id=price_id)
    if not db_price:
        raise HTTPException(status_code=404, 
                detail=f"Прайс за номером {price_id} відсутній")
    return db_price






@router.patch('/{price_id}', response_model=PriceRead, status_code=200)
def price_update(price_id:int, price_in:PriceUpdate,
            session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN,
            UserRole.ACCOUNTANT))):
    db_price = update_price(session=session, price_id=price_id,
                price_in=price_in)
    if not db_price:
        raise HTTPException(status_code=404, 
            detail=f"Прайс за номером {price_id} відсутній")
    return db_price



@router.delete('/{price_id}', response_model=PriceRead, status_code=200)
def price_delete(price_id:int, session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN,
                UserRole.ACCOUNTANT))):
    db_price = delete_price(session=session, price_id=price_id)
    if not db_price:
        raise HTTPException(status_code=404, 
                detail=f"Прайс за номером {price_id} відсутній")
    return db_price