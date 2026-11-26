from sqlmodel import Session
from fastapi import HTTPException, Depends, APIRouter
from app.database import get_session
from app.schemas.warehouse import WarehouseCreate, WarehouseRead, WarehouseUpdate
from app.crud.warehouse import ( create_warehouse, get_warehouse_by_id,get_warehouses_by_limit,
        get_warehouses_by_min_max, get_warehouses_is_active, get_warehouses_name_address_phone_email,
        update_warehouse, delete_warehouse)
from app.security import require_roles, get_current_user
from app.enums import UserRole



# склад
router = APIRouter(tags=['Warehouses'])



@router.post('/', response_model=WarehouseRead, status_code=201)
def warehouse_create(warehouse_in:WarehouseCreate, 
        session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.ADMIN, UserRole.DIRECTOR))):
    db_warehouse = create_warehouse(session=session,
            warehouse_in=warehouse_in)
    if not db_warehouse:
        raise HTTPException( status_code= 400,
            detail=f"Не коректні введені дані для складу")
    return db_warehouse




@router.get('/is_active', response_model=list[WarehouseRead], status_code=200)
def warehouses_is_active_get(session:Session=Depends(get_session), 
        current_user=Depends(get_current_user)):
    db_warehouses = get_warehouses_is_active(session=session)
    if not db_warehouses:
        raise HTTPException(status_code=404, 
            detail=f"Склади зі статусом активний - відсутні")
    return db_warehouses





@router.get('/name/address/phone/email', response_model=list[WarehouseRead], status_code=200)
def warehouses_name_address_phone_email_get(name:str | None=None, address:str | None=None,
        phone:str | None=None, email:str | None=None,
        session:Session=Depends(get_session),
        current_user=Depends(get_current_user)):
    if not name and not address and not phone and not email:
        raise HTTPException(status_code=400,
            detail=f"Повинно бути заповнено хоча б одне поле")
    db_warehouses = get_warehouses_name_address_phone_email(session=session, name=name,
        address=address, phone=phone, email=email)
    if not db_warehouses:
        raise HTTPException(status_code=404, 
            detail=f"Склади відсутні за параметрами")
    return db_warehouses



@router.get('/limit', response_model=list[WarehouseRead], status_code=200)
def warehouses_by_limit_get(skip:int=0, limit:int=50,
            session:Session=Depends(get_session),
            current_user=Depends(get_current_user)):
    db_warehouses = get_warehouses_by_limit(session=session, skip=skip,
            limit=limit)
    if not db_warehouses:
        raise HTTPException(status_code=404, 
            detail=f"Склади відсутні")
    return db_warehouses




@router.get('/min_id/max_id', response_model=list[WarehouseRead], status_code=200)
def warehouses_by_min_max_get(min_id:int | None=None, max_id:int | None=None,
        session:Session=Depends(get_session),
        current_user=Depends(get_current_user)):
    db_warehouses = get_warehouses_by_min_max(session=session, min_id=min_id,
            max_id=max_id)
    if not db_warehouses:
        raise HTTPException(status_code=404, 
            detail=f"Склад за мінімальним {min_id} та за максимальним {max_id} значенням відсутні")
    return db_warehouses







@router.get('/{warehouse_id}', response_model=WarehouseRead, status_code=200)
def warehouse_by_id_get(warehouse_id:int, session:Session=Depends(get_session),
        current_user=Depends(get_current_user)):
    db_warehouse = get_warehouse_by_id(session=session,
            warehouse_id=warehouse_id)
    if not db_warehouse:
        raise HTTPException(status_code=404, 
            detail=f"Склад за номером {warehouse_id} відсутній")
    return db_warehouse




@router.patch('/{warehouse_id}', response_model=WarehouseRead, status_code=200)
def warehouse_update(warehouse_id:int, warehouse_in:WarehouseUpdate,
        session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN))):
    db_warehouse = update_warehouse(session=session, warehouse_id=warehouse_id,
            warehouse_in=warehouse_in)
    if not db_warehouse:
        raise HTTPException(status_code=404, 
            detail=f"Склад за номером {warehouse_id} відсутній")
    return db_warehouse



@router.delete('/{warehouse_id}', response_model=WarehouseRead, status_code=200)
def warehouse_delete(warehouse_id:int, session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN))):
    db_warehouse = delete_warehouse(session=session, warehouse_id=warehouse_id)
    if not db_warehouse:
        raise HTTPException(status_code=404, 
            detail=f"Склад за номером {warehouse_id} відсутній")
    return db_warehouse