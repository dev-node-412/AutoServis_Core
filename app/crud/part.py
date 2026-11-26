from sqlmodel import Session, select
from app.models.part import Part
from app.schemas.part import PartCreate, PartUpdate




def create_part(session:Session, part_in:PartCreate):
    db_part = Part(
        title=part_in.title,
        number_part=part_in.number_part,
        weight=part_in.weight,
        volume_part=part_in.volume_part,
        date_manufacture=part_in.date_manufacture, 
        place_manufacture=part_in.place_manufacture
    )
    session.add(db_part)
    session.commit()
    session.refresh(db_part)
    return db_part



def get_parts_by_is_active(session:Session):
    db_parts = session.exec(select(Part)
            .where(Part.is_active == True)).all()
    return db_parts if db_parts else []



def get_part_by_id(session:Session, part_id:int):
    db_part = session.exec(select(Part)
                .where(Part.is_active == True)
                .where(Part.id == part_id)).first()
    return db_part if db_part else None




def get_parts_by_limit(session:Session, skip:int=0, limit:int=50):
    statement = select(Part).where(Part.is_active == True)
    statement = statement.offset(skip).limit(limit)
    db_parts = session.exec(statement).all()
    return db_parts if db_parts else []



def get_part_by_min_max(session:Session, min_id:int | None=None,
                max_id:int | None=None):
    statement = select(Part).where(Part.is_active == True)
    if min_id is not None:
        statement = statement.where(Part.id >= min_id)
    if max_id is not None:
        statement = statement.where(Part.id <= max_id)
    db_part = session.exec(statement).all()
    return db_part if db_part else []




def update_part(session:Session, part_id:int, part_in:PartUpdate):
    db_part = get_part_by_id(session, part_id)
    if not db_part:
        return None
    part_data = part_in.model_dump(exclude_unset=True)
    for x, y in part_data.items():
        setattr(db_part, x, y)
    session.add(db_part)
    session.commit()
    session.refresh(db_part)
    return db_part



def delete_part(session:Session, part_id:int):
    db_part = get_part_by_id(session, part_id)
    if not db_part:
        return None
    db_part.is_active = False
    session.add(db_part)
    session.commit()
    session.refresh(db_part)
    return db_part


