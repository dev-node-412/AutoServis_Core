from sqlmodel import Session
from fastapi import HTTPException, Depends, APIRouter
from app.database import get_session
from app.schemas.user import UserCreate, UserRead, UserUpdate
from app.crud.user import (create_user, get_user_by_id, get_users_by_limit,
        get_users_by_min_max, get_users_is_active, update_user, delete_user)
from app.security import require_roles
from app.enums import UserRole





router = APIRouter(tags=['Users'])



@router.post('/', response_model=UserRead, status_code=201)
def user_create(user_in:UserCreate, session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN,
        UserRole.MANAGER))):
    db_user = create_user(session=session, user_in=user_in)
    if not db_user:
        raise HTTPException(status_code=400,
                detail=f"Некоректні дані користувача")
    return db_user




@router.get('/is_active', response_model=list[UserRead], status_code=200)
def users_is_active_get(session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN,
        UserRole.MANAGER, UserRole.ACCOUNTANT))):
    db_users = get_users_is_active(session=session)
    if not db_users:
        raise HTTPException(status_code=404, 
                detail=f"Користувачі зі статусом активні - відсутні")
    return db_users




@router.get('/limit', response_model=list[UserRead], status_code=200)
def users_by_limit_get(skip:int=0, limit:int=50,
        session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN,
            UserRole.MANAGER, UserRole.ACCOUNTANT))):
    db_users = get_users_by_limit(session=session, skip=skip,
                limit=limit)
    if not db_users:
        raise HTTPException(status_code=404, 
            detail=f"Користувачі відсутні")
    return db_users




@router.get('/min_id/max_id', response_model=list[UserRead], status_code=200)
def users_by_min_max_get(min_id:int | None=None, max_id:int | None=None,
        session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN,
            UserRole.MANAGER, UserRole.ACCOUNTANT))):
    db_users = get_users_by_min_max(session=session, min_id=min_id,
                max_id=max_id)
    if not db_users:
        raise HTTPException(status_code=404, 
            detail=f"Користувачі з мінімальним {min_id} та максимальним {max_id} значенням відсутні")
    return db_users





@router.get('/{user_id}', response_model=UserRead, status_code=200)
def user_by_id_get(user_id:int, session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN,
            UserRole.MANAGER, UserRole.ACCOUNTANT))):
    db_user = get_user_by_id(session=session, user_id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, 
            detail=f"Користувач за номером {user_id} відсутній")
    return db_user



@router.patch('/{user_id}', response_model=UserRead, status_code=200)
def user_update(user_id:int, user_in:UserUpdate,
        session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN))):
    db_user = update_user(session=session, user_id=user_id,
            user_in=user_in)
    if not db_user:
        raise HTTPException(status_code=404, 
                detail=f"Користувач за номером {user_id} відсутній")
    return db_user



@router.delete('/{user_id}', response_model=UserRead, status_code=200)
def user_delete(user_id:int, session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN))):
    db_user = delete_user(session=session, user_id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, 
                detail=f"Користувач за номером {user_id} відсутній")
    return db_user

