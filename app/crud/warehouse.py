from sqlmodel import Session, select
from app.models.warehouse import Warehouse
from app.schemas.warehouse import WarehouseCreate, WarehouseUpdate



def create_warehouse(session:Session, warehouse_in:WarehouseCreate):
    db_warehouse = Warehouse(
        name=warehouse_in.name,
        address=warehouse_in.address,
        phone=warehouse_in.phone,
        email=warehouse_in.email,
        opening_hours=warehouse_in.opening_hours
    )
    session.add(db_warehouse)
    session.commit()
    session.refresh(db_warehouse)
    return db_warehouse



def get_warehouses_is_active(session:Session):
    db_warehouses = session.exec(select(Warehouse)
                .where(Warehouse.is_active == True)).all()
    return db_warehouses if db_warehouses else []



def get_warehouse_by_id(session:Session, warehouse_id:int):
    db_warehouse = session.exec(select(Warehouse)
            .where(Warehouse.is_active == True)
            .where(Warehouse.id == warehouse_id)).first()
    return db_warehouse if db_warehouse else None


def get_warehouses_name_address_phone_email(session:Session,
            name:str | None=None, address:str | None=None, 
            phone:str | None=None, email:str | None=None):
    statement = select(Warehouse).where(Warehouse.is_active == True)
    if name is not None:
        statement = statement.where(Warehouse.name == name)
    if address is not None:
        statement = statement.where(Warehouse.address == address)
    if phone is not None:
        statement = statement.where(Warehouse.phone == phone)
    if email is not None:
        statement = statement.where(Warehouse.email == email)
    db_warehouses = session.exec(statement).all()
    return db_warehouses if db_warehouses else []



def get_warehouses_by_limit(session:Session, skip:int=0, limit:int=50):
    db_warehouses = session.exec(select(Warehouse)
            .where(Warehouse.is_active == True)
            .offset(skip).limit(limit)).all()
    return db_warehouses if db_warehouses else []



def get_warehouses_by_min_max(session:Session, min_id:int | None=None,
                max_id:int | None=None):
    statement = select(Warehouse).where(Warehouse.is_active == True)
    if min_id is not None:
        statement = statement.where(Warehouse.id >= min_id)
    if max_id is not None:
        statement = statement.where(Warehouse.id <= max_id)
    db_warehouses = session.exec(statement).all()
    return db_warehouses if db_warehouses else []



def update_warehouse(session:Session, warehouse_id:int,
                warehouse_in:WarehouseUpdate):
    db_warehouse = get_warehouse_by_id(session, warehouse_id)
    if not db_warehouse:
        return None
    warehouse_data = warehouse_in.model_dump(exclude_unset=True)
    for x, y in warehouse_data.items():
        setattr(db_warehouse, x, y)
    session.add(db_warehouse)
    session.commit()
    session.refresh(db_warehouse)
    return db_warehouse



def delete_warehouse(session:Session, warehouse_id:int):
    db_warehouse = get_warehouse_by_id(session, warehouse_id)
    if not db_warehouse:
        return None
    db_warehouse.is_active = False
    session.add(db_warehouse)
    session.commit()
    session.refresh(db_warehouse)
    return db_warehouse