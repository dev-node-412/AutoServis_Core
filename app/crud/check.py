from sqlmodel import Session, select
from app.models.check import Check
from app.schemas.check import CheckCreate, CheckUpdate




def create_check(session:Session, check_in:CheckCreate):
    db_check = Check(
        number=check_in.number,
        address=check_in.address,
        total_sum=check_in.total_sum
    )
    session.add(db_check)
    session.commit()
    session.refresh(db_check)
    return db_check



def get_checks(session:Session):
    statement = select(Check).where(Check.is_active == True)
    db_checks = session.exec(statement).all()
    return db_checks if db_checks else []


def get_check_by_id(session:Session, check_id:int):
    # переглядаєм за номером
    statement = select(Check).where(Check.id == check_id).where(Check.is_active == True)
    db_check = session.exec(statement).first()
    return db_check if db_check else None



def get_check_by_limit(session:Session, skip:int=0, limit:int=100):
    statement = select(Check).where(Check.is_active == True)
    statement = statement.offset(skip).limit(limit)
    db_checks = session.exec(statement).all()
    return db_checks if db_checks else []




def get_check_by_min_max(session:Session, min_total_sum:float | None=None, 
        max_total_sum:float | None= None):
    statement = select(Check).where(Check.is_active == True)
    if min_total_sum is not None:
        statement = statement.where(Check.total_sum >= min_total_sum)
    if max_total_sum is not None:
        statement = statement.where(Check.total_sum <= max_total_sum)
    db_checks = session.exec(statement).all()
    return db_checks if db_checks else []


def update_check(session:Session, check_id:int, check_in:CheckUpdate):
    db_check = get_check_by_id(session, check_id)
    if not db_check:
        return None
    check_data = check_in.model_dump(exclude_unset=True)
    for key, value in check_data.items():
        setattr(db_check, key, value)
    session.add(db_check)
    session.commit()
    session.refresh(db_check)
    return db_check




def delete_check(session:Session, check_id:int):
    db_check = get_check_by_id(session, check_id)
    if not db_check:
        return None
    db_check.is_active = False
    session.add(db_check)
    session.commit()
    session.refresh(db_check)
    return db_check





