from fastapi import HTTPException, Depends, APIRouter
from sqlmodel import Session

from app.database import get_session
from app.crud.car import(create_car, get_car_by_id, get_car_by_mileage, get_cars,
                get_cars_by_limit, delete_car, update_car)
from app.schemas.car import CarCreate, CarRead, CarUpdate
from app.enums import UserRole
from app.security import require_roles



router = APIRouter(tags=['Cars'])



@router.post('/', response_model=CarRead, status_code=201)
def car_create(car_in:CarCreate, session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.MANAGER, UserRole.DIRECTOR, UserRole.ADMIN))):
    db_car = create_car(session=session, car_in=car_in)
    if not db_car:
        raise HTTPException(status_code=400, detail=f"Не коректно введені дані")
    return db_car



@router.get('/', response_model=list[CarRead])
def cars_get(session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.MANAGER, UserRole.ADMIN,UserRole.DIRECTOR,
        UserRole.ACCOUNTANT))):
    db_car = get_cars(session=session)
    if not db_car:
        raise HTTPException(status_code=404, detail= f"Авто в списку відсутні")
    return db_car 




@router.get('/limit', response_model=list[CarRead])
def cars_by_limit_get(skip:int=0, limit:int=100, session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.ACCOUNTANT, UserRole.DIRECTOR,
        UserRole.ADMIN, UserRole.MANAGER))):
    db_car = get_cars_by_limit(session=session, skip=skip, limit=limit)
    if not db_car:
        raise HTTPException(status_code=404, detail=f"Авто за лімітом відсутне")
    return db_car 



@router.get('/mileage', response_model=list[CarRead])
def car_by_mileage_get(min_mileage:int | None=None , max_mileage:int | None=None, 
                session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.ACCOUNTANT, UserRole.DIRECTOR,
            UserRole.ADMIN, UserRole.MANAGER))):
    db_car = get_car_by_mileage(session=session, min_mileage=min_mileage,
                max_mileage=max_mileage)
    if not db_car:
        raise  HTTPException(status_code=404, 
                detail=f"Авто за мінімальним {min_mileage} та максимальним {max_mileage} пробігом відсутне")
    return db_car




@router.get('/{car_id}', response_model=CarRead)
def car_by_id_get(car_id:int, session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.ACCOUNTANT, UserRole.DIRECTOR,
            UserRole.ADMIN, UserRole.MANAGER))):
    db_car = get_car_by_id(session=session, car_id=car_id)
    if not db_car:
        raise HTTPException(status_code=404, detail = F"Авто за номером {car_id} відсутне")
    return db_car 




@router.patch('/{car_id}', response_model=CarRead)
def car_update(car_id:int, car_in:CarUpdate, session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN,
            UserRole.MANAGER))):
    db_car = update_car(session=session, car_id=car_id, car_in=car_in)
    if not db_car:
        raise HTTPException(status_code=404, 
                    detail=f"Авто з номером {car_id} відсутне")
    return db_car 



@router.delete('/{car_id}', response_model=CarRead)
def car_delete(car_id:int, session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.DIRECTOR,
            UserRole.ADMIN, UserRole.MANAGER))):
    db_car = delete_car(session=session, car_id=car_id)
    if not db_car:
        raise HTTPException(status_code=404, detail= F"Авто за номером {car_id} відсутне")
    return db_car 




