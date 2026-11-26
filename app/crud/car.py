from sqlmodel import Session, select
from app.schemas.car import CarCreate, CarUpdate
from app.models.car import Car



def create_car(session:Session, car_in:CarCreate):
    db_car = Car(
        car_make=car_in.car_make,
        number_auto=car_in.number_auto,
        vin_code=car_in.vin_code,
        type_of_fuel=car_in.type_of_fuel,
        mileage=car_in.mileage
    )
    session.add(db_car)
    session.commit()
    session.refresh(db_car)
    return db_car



def get_cars(session:Session):
    # переглядаєм всі авто
    statement = select(Car).where(Car.is_active == True)
    db_cars = session.exec(statement).all()
    return db_cars if db_cars else []



def get_car_by_id(session:Session, car_id:int):
    # переглядаєм за номером
    statement = select(Car).where(Car.id == car_id).where(Car.is_active == True)
    db_car = session.exec(statement).first()
    return db_car if db_car else None



def get_cars_by_limit(session:Session, skip:int=0, limit:int=100):
    # переглядаєм за кількістю
    statement = select(Car).where(Car.is_active == True)
    statement = statement.offset(skip).limit(limit)
    db_cars = session.exec(statement).all()
    return db_cars if db_cars else []



def get_car_by_mileage(session:Session, min_mileage:int | None=None, 
                max_mileage:int | None=None):
    # переглядаєм за мін, макс пробіг
    statement = select(Car).where(Car.is_active == True)
    if min_mileage is not None:
        statement = statement.where(Car.mileage >= min_mileage)
    if max_mileage is not None:
        statement = statement.where(Car.mileage <= max_mileage)
    db_car = session.exec(statement).all()
    return db_car if db_car else []



def update_car(session:Session, car_id:int, car_in:CarUpdate):
    db_car = get_car_by_id(session, car_id)
    if not db_car:
        return None
    car_data = car_in.model_dump(exclude_unset=True)
    for key, value in car_data.items():
        setattr(db_car, key, value)
    session.add(db_car)
    session.commit()
    session.refresh(db_car)
    return db_car




def delete_car(session:Session, car_id:int):
    db_car = get_car_by_id(session, car_id)
    if not db_car:
        return None
    db_car.is_active = False
    session.add(db_car)
    session.commit()
    session.refresh(db_car)
    return db_car




