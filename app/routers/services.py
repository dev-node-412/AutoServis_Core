from sqlmodel import Session
from fastapi import HTTPException, Depends, APIRouter
from app.database import get_session
from app.schemas.service import ServiceCreate, ServiceRead, ServiceUpdate
from app.crud.service import ( create_service, get_service_by_id, get_service_by_min_max_city,
        get_services_by_limit_city, get_services_city, update_service, delete_service)
from app.security import require_roles, get_current_user
from app.enums import UserRole




router = APIRouter(tags=['Services'])



@router.post('/', response_model=ServiceRead, status_code=201)
def service_create(service_in:ServiceCreate,
            session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.ADMIN, UserRole.DIRECTOR))):
    db_service = create_service(session=session, service_in=service_in)
    if not db_service:
        raise HTTPException(status_code=400, 
            detail=f"Не коректно введені дані при оформлені сервісу")
    return db_service




@router.get('/city_id', response_model=list[ServiceRead], status_code=200)
def services_city_get(city_id:int | None=None, 
            session:Session=Depends(get_session),
        current_user=Depends(get_current_user)):
    db_services = get_services_city(session=session, city_id=city_id)
    if not db_services:
        raise HTTPException(status_code=404, 
            detail=f"Сервіси у місті за номером {city_id} відсутні")
    return db_services


@router.get('/limit/city', response_model=list[ServiceRead], status_code=200)
def services_by_limit_city_get(skip:int=0, limit:int=50, 
        city_id:int | None= None,  session:Session=Depends(get_session),
        current_user=Depends(get_current_user)):
    db_services = get_services_by_limit_city(session=session, skip=skip, 
            limit=limit, city_id=city_id)
    if not db_services:
        raise HTTPException(status_code=404, 
            detail=f"В місті за номером {city_id} сервіс відсутній")
    return db_services



@router.get('/min_id/max_id/city_id', response_model=list[ServiceRead], status_code=200)
def services_by_min_max_city_get(min_id:int | None=None, max_id:int | None=None,
        city_id:int | None=None, session:Session=Depends(get_session),
        current_user=Depends(get_current_user)):
    db_services =get_service_by_min_max_city(session=session, min_id=min_id,
            max_id=max_id, city_id=city_id)
    if not db_services:
        raise HTTPException(status_code=404, 
            detail=f"Сервіси за мінімальним {min_id} та максимальним {max_id} значеням у місті за номером {city_id} відсутні")
    return db_services




@router.get('/{service_id}', response_model=ServiceRead, status_code=200)
def service_by_id_get(service_id:int, session:Session=Depends(get_session),
        current_user=Depends(get_current_user)):
    db_service = get_service_by_id(session=session, service_id=service_id)
    if not db_service:
        raise HTTPException(status_code=404, 
                detail=f"Сервіс за номером {service_id} відсутній")
    return db_service



@router.patch('/{service_id}', response_model=ServiceRead, status_code=200)
def service_update(service_id:int, service_in:ServiceUpdate,
        session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN))):
    db_service = update_service(session=session, service_id=service_id,
                    service_in=service_in)
    if not db_service:
        raise HTTPException(status_code=404, 
            detail=f"Сервіс за номером {service_id} відсутній")
    return db_service



@router.delete('/{service_id}', response_model=ServiceRead, status_code=200)
def service_delete(service_id:int, session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.ADMIN, UserRole.DIRECTOR))):
    db_service = delete_service(session=session, service_id=service_id)
    if not db_service:
        raise HTTPException(status_code=404, 
                detail=f"Сервіс за номером {service_id} відсутній")
    return db_service


