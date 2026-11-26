from sqlmodel import Session
from fastapi import Depends, HTTPException, APIRouter
from app.database import get_session
from app.schemas.client import ClientCreate, ClientRead, ClientUpdate
from app.crud.client import (create_client, get_client_by_id, get_clients_by_limit,
            get_clients_by_min_max, get_clients_is_active, update_client, delete_client)
from app.enums import UserRole
from app.security import require_roles





router = APIRouter(tags=['Clients'])



@router.post('/', response_model=ClientRead, status_code=201)
def client_create(client_in:ClientCreate, session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN, 
        UserRole.MANAGER))):
    db_client = create_client(session=session, client_in=client_in)
    if not db_client:
        raise HTTPException(status_code=400, detail=f"Некоректно введені дані")
    return db_client




@router.get('/client_active', response_model=list[ClientRead], status_code=200)
def clients_is_active_get(session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN, 
            UserRole.MANAGER, UserRole.ACCOUNTANT))):
    db_clients = get_clients_is_active(session=session)
    if not db_clients:
        raise HTTPException(status_code=404, 
                detail=f"Активні клієнти відсутні")
    return db_clients




@router.get('/limit', response_model=list[ClientRead], status_code=200)
def client_by_limit_get(skip:int=0, limit:int=100, 
            session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN, 
                UserRole.MANAGER, UserRole.ACCOUNTANT))):
    db_clients = get_clients_by_limit(session=session, skip=skip, limit=limit)
    if not db_clients:
        raise HTTPException(status_code=404, 
                detail=f"Клієнти відсутні")
    return db_clients




@router.get('/min_id/max_id', response_model=list[ClientRead], status_code=200)
def clients_by_min_max_get(min_id:int | None=None, max_id:int | None=None,
            session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN, 
                UserRole.MANAGER, UserRole.ACCOUNTANT))):
    db_clients = get_clients_by_min_max(session=session, min_id=min_id, max_id=max_id)
    if not db_clients:
        raise HTTPException(status_code=404, 
                detail=f"Клієнти за мінімальним {min_id} та максимальним {max_id} значенням відсутні")
    return db_clients




@router.get('/{client_id}', response_model=ClientRead, status_code=200)
def client_by_id_get(client_id:int, session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN, 
                UserRole.MANAGER, UserRole.ACCOUNTANT))):
    db_client = get_client_by_id(session=session, client_id=client_id)
    if not db_client:
        raise HTTPException(status_code=404, 
                detail=f"Клієнт за номером {client_id} відсутній")
    return db_client




@router.patch('/{client_id}', response_model=ClientRead, status_code=200)
def client_update(client_id:int, client_in:ClientUpdate,
                session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN, 
                UserRole.MANAGER))):
    db_client = update_client(session=session, client_id=client_id,
                    client_in=client_in)
    if not db_client:
        raise HTTPException(status_code=404, 
                detail=f"Клієнт за номером {client_id} відсутній")
    return db_client




@router.delete('/{client_id}', response_model=ClientRead, status_code=200)
def client_delete(client_id:int, session:Session=Depends(get_session),
    current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN, 
                UserRole.MANAGER))):
    db_client = delete_client(session=session, client_id=client_id)
    if not db_client:
        raise HTTPException(status_code=404, 
            detail=f"Клієнт за номером {client_id}, відсутній")
    return db_client
