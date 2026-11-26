from sqlmodel import Session
from fastapi import HTTPException, Depends, APIRouter

from app.database import get_session
from app.schemas.check import CheckCreate, CheckRead, CheckUpdate
from app.crud.check import (create_check, get_check_by_id, get_check_by_limit,
                get_check_by_min_max, get_checks, delete_check, update_check)
from app.enums import UserRole
from app.security import require_roles



router = APIRouter(tags=['Checks'])



@router.post('/', response_model=CheckRead, status_code=201)
def check_create(check_in:CheckCreate, session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.MANAGER, UserRole.ADMIN,
        UserRole.DIRECTOR, UserRole.ACCOUNTANT))):
    db_check = create_check(session=session, check_in=check_in)
    if not db_check:
        raise HTTPException(status_code=400,
                detail=f"Не коректно введені дані")
    return db_check




@router.get('/', response_model=list[CheckRead], status_code=200)
def checks_get(session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.MANAGER, UserRole.ADMIN,
            UserRole.DIRECTOR, UserRole.ACCOUNTANT))):
    db_checks = get_checks(session=session)
    if not db_checks:
        raise HTTPException(status_code=404, 
                detail=f"Чеки відсутні ")
    return db_checks



@router.get('/limit', response_model=list[CheckRead], status_code=200)
def check_by_limit_get(skip:int=0, limit:int=100, 
            session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.MANAGER, UserRole.ADMIN,
            UserRole.DIRECTOR, UserRole.ACCOUNTANT))):
    db_checks = get_check_by_limit(session=session, skip=skip, limit=limit)
    if not db_checks:
        raise HTTPException(status_code=404, 
                    detail=f"Чеки за пошуком відсутні")
    return db_checks


@router.get('/total', response_model=list[CheckRead], status_code=200)
def check_by_min_max_get(min_total_sum:float | None=None, 
        max_total_sum:float | None= None, session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.MANAGER, UserRole.ADMIN,
            UserRole.DIRECTOR, UserRole.ACCOUNTANT))):
    db_checks = get_check_by_min_max(session=session, min_total_sum=min_total_sum,
                    max_total_sum=max_total_sum)
    if not db_checks:
        raise HTTPException(status_code=404, 
                detail= f"Чек за мінімальним {min_total_sum} та максимальним {max_total_sum} значенням відсутні")
    return db_checks






@router.get('/{check_id}', response_model=CheckRead, status_code=200)
def check_by_id_get(check_id:int, session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.MANAGER, UserRole.ADMIN,
            UserRole.DIRECTOR, UserRole.ACCOUNTANT))):
    db_check = get_check_by_id(session=session, check_id=check_id)
    if not db_check:
        raise HTTPException(status_code=404,
                detail=f"Чек за номером {check_id} відсутній")
    return db_check




@router.patch('/{check_id}', response_model=CheckRead, status_code=200)
def check_update(check_id:int, check_in:CheckUpdate, session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.ADMIN,
            UserRole.DIRECTOR))):
    db_check = update_check(session=session, check_id=check_id,
                check_in=check_in)
    if not db_check:
        raise HTTPException(status_code=404, 
                detail=f"Чек за номером {check_id} відсутній")
    return db_check




@router.delete('/{check_id}', response_model=CheckRead, status_code=200)
def check_delete(check_id:int, session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.ADMIN,
            UserRole.DIRECTOR))):
    db_check = delete_check(session=session, check_id=check_id)
    if not db_check:
        raise HTTPException(status_code=404, 
                detail=f"Чек за номером {check_id} відсутній")
    return db_check


