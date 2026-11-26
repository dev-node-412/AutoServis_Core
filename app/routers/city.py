from sqlmodel import Session
from fastapi import HTTPException, APIRouter, Depends
from app.database import get_session
from app.schemas.city import CityCreate, CityRead, CityUpdate
from app.crud.city import (get_city_by_id, get_city_by_limit,get_citys,
            get_citys_by_min_max, create_city, update_city, delete_city)
from app.security import require_roles, get_current_user
from app.enums import UserRole
from app.models.user import User


router = APIRouter(tags=['Citys'])

    


@router.post('/', response_model=CityRead, status_code=201)
def city_create(city_in:CityCreate, session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN))):
    db_city = create_city(session=session, city_in=city_in)
    if not db_city:
        raise HTTPException(status_code=400, detail=f"Не коректно введені дані")
    return db_city




@router.get('/', response_model=list[CityRead], status_code=200)
def citys_get(session:Session=Depends(get_session),
    current_user:User=Depends(get_current_user)):
    db_citys = get_citys(session=session)
    if not db_citys:
        raise HTTPException(status_code=404, 
            detail=f"Міста не знайдено")
    return db_citys



@router.get('/limit', response_model=list[CityRead], status_code=200)
def city_by_limit_get(skip:int=0, limit:int=100, session:Session=Depends(get_session),
    current_user:User=Depends(get_current_user)):
    db_citys = get_city_by_limit(session=session, skip=skip, limit=limit)
    if not db_citys:
        raise HTTPException(status_code=404, 
                detail=f"Міста за лімітом відсутні")
    return db_citys



@router.get('/min_id/max_id', response_model=list[CityRead], status_code=200)
def citys_by_min_max_get(min_id:int | None=None, 
        max_id: int | None= None, session:Session=Depends(get_session),
        current_user:User=Depends(get_current_user)):
    db_citys = get_citys_by_min_max(session=session, min_id=min_id, max_id=max_id)
    if not db_citys:
        raise HTTPException(status_code=404, 
            detail=f"Міста за мінімальним {min_id} та максимальним {max_id} значенням відсутні")
    return db_citys




@router.get('/{city_id}', response_model=CityRead, status_code=200)
def city_by_id_get(city_id:int, session:Session=Depends(get_session),
        current_user:User=Depends(get_current_user)):
    db_city = get_city_by_id(session=session, city_id=city_id)
    if not db_city:
        raise HTTPException(status_code=404, detail=f"Місто за номером {city_id} відсутне")
    return db_city



@router.patch('/{city_id}', response_model=CityRead, status_code=200)
def city_update(city_id:int, city_in:CityUpdate, session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.ADMIN, UserRole.DIRECTOR))):
    db_city = update_city(session=session, city_id=city_id, city_in=city_in)
    if not db_city:
        raise HTTPException(status_code=404, detail=f"Місто за номером {city_id} відсутне")
    return db_city




@router.delete('/{city_id}', response_model=CityRead, status_code=200)
def city_delete(city_id:int, session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.ADMIN, UserRole.DIRECTOR))):
    db_city = delete_city(session=session, city_id=city_id)
    if not db_city:
        raise HTTPException(status_code=404, 
                detail=f"Місто за номером {city_id} відсутне")
    return db_city
    