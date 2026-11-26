from sqlmodel import Session, select
from app.models.service import Service
from app.schemas.service import ServiceUpdate, ServiceCreate



def create_service(session:Session, service_in:ServiceCreate):
    db_service = Service(
        name=service_in.name,
        address=service_in.address,
        opening_hours=service_in.opening_hours,
        email=service_in.email,
        phone=service_in.phone,
        city_id=service_in.city_id
    )
    session.add(db_service)
    session.commit()
    session.refresh(db_service)
    return db_service




def get_services_city(session:Session, city_id:int | None=None):
    statement = select(Service).where(Service.is_active == True)
    if city_id is not None:
        statement = statement.where(Service.city_id == city_id)
    db_services = session.exec(statement).all()
    return db_services if db_services else []



def get_service_by_id(session:Session, service_id:int):
    db_service = session.exec(select(Service)
                .where(Service.is_active == True)
                .where(Service.id == service_id)).first()
    return db_service if db_service else None




def get_services_by_limit_city(session:Session, skip:int=0, limit:int=50, 
                city_id:int | None=None):
    statement = select(Service).where(Service.is_active == True)
    if city_id is not None:
        statement = statement.where(Service.city_id == city_id)
    statement = statement.offset(skip).limit(limit)
    db_services = session.exec(statement).all()
    return db_services if db_services else []


def get_service_by_min_max_city(session:Session, min_id:int | None=None,
            max_id:int | None=None, city_id:int | None=None):
    statement = select(Service).where(Service.is_active == True)
    if city_id is not None:
        statement = statement.where(Service.city_id == city_id)
    if min_id is not None:
        statement = statement.where(Service.id >= min_id)
    if max_id is not None:
        statement = statement.where(Service.id <= max_id)
    db_services = session.exec(statement).all()
    return db_services if db_services else []



def update_service(session:Session, service_id:int, service_in:ServiceUpdate):
    db_service = get_service_by_id(session, service_id)
    if not db_service:
        return None
    service_data = service_in.model_dump(exclude_unset=True)
    for x, y in service_data.items():
        setattr(db_service, x, y)
    session.add(db_service)
    session.commit()
    session.refresh(db_service)
    return db_service



def delete_service(session:Session, service_id:int):
    db_service = get_service_by_id(session, service_id)
    if not db_service:
        return None
    db_service.is_active = False
    session.add(db_service)
    session.commit()
    session.refresh(db_service)
    return db_service
