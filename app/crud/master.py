from sqlmodel import Session, select
from app.models.master import Master
from app.schemas.master import MasterCreate, MasterUpdate




def create_master(session:Session, master_in:MasterCreate):
    db_master = Master(
        first_name=master_in.first_name,
        last_name=master_in.last_name,
        phone=master_in.phone,
        email=master_in.email,
        opening_hours=master_in.opening_hours,
        position=master_in.position
    )
    session.add(db_master)
    session.commit()
    session.refresh(db_master)
    return db_master




def get_masters_by_is_active(session:Session):
    db_masters = session.exec(select(Master)
            .where(Master.is_active == True)).all()
    return db_masters if db_masters else []



def get_master_by_id(session:Session, master_id:int):
    db_master = session.exec(select(Master)
            .where(Master.id == master_id)
            .where(Master.is_active == True)).first()
    return db_master if db_master else None



def get_masters_by_limit(session:Session, skip:int=0, limit:int=100):
    statement = select(Master).where(Master.is_active == True)
    statement = statement.offset(skip).limit(limit)
    db_masters = session.exec(statement).all()
    return db_masters if db_masters else []



def get_masters_by_min_max(session:Session, min_id:int | None=None, 
            max_id:int |None=None):
    statement = select(Master).where(Master.is_active == True)
    if min_id is not None:
        statement = statement.where(Master.id >= min_id)
    if max_id is not None:
        statement = statement.where(Master.id <= max_id)
    db_masters = session.exec(statement).all()
    return db_masters if db_masters else []



def update_master(session:Session, master_id:int, master_in:MasterUpdate):
    db_master = get_master_by_id(session, master_id)
    if not db_master:
        return None
    master_data = master_in.model_dump(exclude_unset=True)
    for x, y in master_data.items():
        setattr(db_master, x, y)
    session.add(db_master)
    session.commit()
    session.refresh(db_master)
    return db_master




def delete_master(session:Session, master_id:int):
    db_master = get_master_by_id(session, master_id)
    if not db_master:
        return None
    db_master.is_active = False
    session.add(db_master)
    session.commit()
    session.refresh(db_master)
    return db_master