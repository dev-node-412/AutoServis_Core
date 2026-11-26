from sqlmodel import Session
from fastapi import HTTPException, Depends, APIRouter
from app.database import get_session
from app.schemas.master import MasterCreate, MasterRead, MasterUpdate
from app.crud.master import (create_master, get_master_by_id, get_masters_by_is_active,
            get_masters_by_limit, get_masters_by_min_max, update_master, delete_master)
from app.security import require_roles
from app.enums import UserRole




router = APIRouter(tags=['Masters'])



@router.post('/', response_model=MasterRead, status_code=201)
def master_create(master_in:MasterCreate, session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.ADMIN, UserRole.DIRECTOR))):
    db_master = create_master(session=session, master_in=master_in)
    if not db_master:
        raise HTTPException(status_code=400, 
                detail=f"Не коректно введені дані мастера")
    return db_master




@router.get('/is_active', response_model=list[MasterRead], status_code=200)
def masters_by_is_active_get(session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.MANAGER,
            UserRole.ADMIN, UserRole.ACCOUNTANT))):
    db_masters = get_masters_by_is_active(session=session)
    if not db_masters:
        raise HTTPException(status_code=404, detail=f"Активні майстри відсутні")
    return db_masters



@router.get('/limit', response_model=list[MasterRead], status_code=200)
def masters_by_limit_get(skip:int=0, limit:int=100, 
                session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.MANAGER,
                UserRole.ADMIN, UserRole.ACCOUNTANT))):
    db_masters = get_masters_by_limit(session=session, skip=skip, limit=limit)
    if not db_masters:
        raise HTTPException(status_code=404, 
                detail=f"Мастера відсутні")
    return db_masters



@router.get('/min_id/max_id', response_model=list[MasterRead], status_code=200)
def master_by_min_max_get(min_id:int | None=None, max_id:int | None=None,
            session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.MANAGER,
                UserRole.ADMIN, UserRole.ACCOUNTANT))):
    db_masters = get_masters_by_min_max(session=session, min_id=min_id,
                        max_id=max_id)
    if not db_masters:
        raise HTTPException(status_code=404, 
                detail=f"Мастера за мінімальним {min_id} та максимальним {max_id} номером відсутні")
    return db_masters





@router.get('/{master_id}', response_model=MasterRead, status_code=200)
def master_by_id_get(master_id:int, session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.MANAGER,
                UserRole.ADMIN, UserRole.ACCOUNTANT))):
    db_master = get_master_by_id(session=session, master_id=master_id)
    if not db_master:
        raise HTTPException(status_code=404, 
                detail=f"Мастер за номером {master_id} відсутній")
    return db_master




@router.patch('/{master_id}', response_model=MasterRead, status_code=200)
def master_update(master_id:int, master_in:MasterUpdate, 
            session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN))):
    db_master = update_master(session=session, master_id=master_id, master_in=master_in)
    if not db_master:
        raise HTTPException(status_code=404, 
                    detail=f"Мастер за номером {master_id} відсутній")
    return db_master



@router.delete('/{master_id}', response_model=MasterRead, status_code=200)
def master_delete(master_id:int, session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN))):
    db_master = delete_master(session=session, master_id=master_id)
    if not db_master:
        raise HTTPException(status_code=404,
                    detail=f"Мастер за номером {master_id} відсутній")
    return db_master