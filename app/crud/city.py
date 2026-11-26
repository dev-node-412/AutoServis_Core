from sqlmodel import Session, select
from app.models.city import City
from app.schemas.city import CityCreate, CityUpdate





def create_city(session:Session, city_in:CityCreate):
    db_city = City(
        name=city_in.name,
    )
    session.add(db_city)
    session.commit()
    session.refresh(db_city)
    return db_city


def get_citys(session:Session):
    statement = select(City).where(City.is_active == True)
    db_citys = session.exec(statement).all()
    return db_citys if db_citys else []




def get_city_by_id(session:Session, city_id:int):
    statement = select(City).where(City.id == city_id).where(City.is_active == True)
    db_city = session.exec(statement).first()
    return db_city if db_city else None




def get_city_by_limit(session:Session, skip:int=0, limit:int=100):
    statement = select(City).where(City.is_active == True)
    statement = statement.offset(skip).limit(limit)
    db_citys = session.exec(statement).all()
    return db_citys if db_citys else []




def get_citys_by_min_max(session:Session, min_id:int | None=None, 
        max_id:int | None=None):
    statement = select(City).where(City.is_active == True)
    if min_id is not None:
        statement = statement.where(City.id >= min_id)
    if max_id is not None:
        statement = statement.where(City.id <= max_id)
    db_citys = session.exec(statement).all()
    return db_citys if db_citys else []




def update_city(session:Session, city_id:int, city_in:CityUpdate):
    db_city = get_city_by_id(session, city_id)
    if not db_city:
        return None
    city_data = city_in.model_dump(exclude_unset=True)
    for key, value in city_data.items():
        setattr(db_city, key, value)
    session.add(db_city)
    session.commit()
    session.refresh(db_city)
    return db_city



def delete_city(session:Session, city_id:int):
    db_city = get_city_by_id(session, city_id)
    if not db_city:
        return None
    db_city.is_active = False
    session.add(db_city)
    session.commit()
    session.refresh(db_city)
    return db_city

