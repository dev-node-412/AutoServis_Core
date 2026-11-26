from sqlmodel import Session
from fastapi import HTTPException, Depends, APIRouter
from app.database import get_session
from app.schemas.part import PartCreate, PartRead, PartUpdate
from app.crud.part import (create_part, get_part_by_id, get_part_by_min_max,
            get_parts_by_is_active, get_parts_by_limit, update_part, delete_part)
from app.enums import UserRole
from app.security import require_roles, get_current_user
from app.models.user import User




router = APIRouter(tags=['Parts'])



# ЗАПЧАСТИНИ



@router.post('/', response_model=PartRead, status_code=201)
def part_create(part_in:PartCreate, session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN,
        UserRole.MANAGER))):
    db_part = create_part(session=session, part_in=part_in)
    if not db_part:
        raise HTTPException(status_code=400, 
                detail=f"Не коректно введені дані")
    return db_part




@router.get('/is_active', response_model=list[PartRead], status_code=200)
def parts_by_is_active_get(session:Session=Depends(get_session),
        current_user:User=Depends(get_current_user)):
    db_parts = get_parts_by_is_active(session=session)
    if not db_parts:
        raise HTTPException(status_code=404, 
                detail=f"Запчастини в наявності відсутні")
    return db_parts



@router.get('/limit', response_model=list[PartRead], status_code=200)
def parts_by_limit_get(skip:int=0, limit:int=50,
            session:Session=Depends(get_session),
        current_user:User=Depends(get_current_user)):
    db_parts = get_parts_by_limit(session=session, skip=skip, limit=limit)
    if not db_parts:
        raise HTTPException(status_code=404, 
                detail=f"Запчастини відсутні")
    return db_parts



@router.get('/min_id/max_id', response_model=list[PartRead], status_code=200)
def part_by_min_max_get(min_id:int | None=None, max_id:int | None=None,
            session:Session=Depends(get_session),
        current_user:User=Depends(get_current_user)):
    db_parts = get_part_by_min_max(session=session, min_id=min_id,
                    max_id=max_id)
    if not db_parts:
        raise HTTPException(status_code=404, 
            detail=f"Запчастини за мінімальним {min_id} та максимальним {max_id} значенням відсутні")
    return db_parts





@router.get('/{part_id}', response_model=PartRead, status_code=200)
def part_by_id_get(part_id:int, session:Session=Depends(get_session),
        current_user:User=Depends(get_current_user)):
    db_part = get_part_by_id(session=session, part_id=part_id)
    if not db_part:
        raise HTTPException(status_code=404, 
                detail=f"Запчастина за номером {part_id} відсутня")
    return db_part




@router.patch('/{part_id}', response_model=PartRead, status_code=200)
def part_update(part_id:int, part_in:PartUpdate,
            session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.MANAGER, UserRole.ADMIN, 
            UserRole.DIRECTOR))):
    db_part = update_part(session=session, part_id=part_id,
                    part_in=part_in)
    if not db_part:
        raise HTTPException(status_code=404,
                detail=f"Запчастина за номером {part_id} відсутня")
    return db_part




@router.delete('/{part_id}', response_model=PartRead, status_code=200)
def part_delete(part_id:int, session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.MANAGER, UserRole.ADMIN, 
            UserRole.DIRECTOR))):
    db_part = delete_part(session=session, part_id=part_id)
    if not db_part:
        raise HTTPException(status_code=404, 
                detail=f"Запчастина за номером {part_id} відсутня")
    return db_part
