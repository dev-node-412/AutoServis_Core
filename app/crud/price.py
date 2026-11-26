from sqlmodel import Session, select
from app.models.price import Price
from app.schemas.price import PriceCreate, PriceUpdate



def create_price(session:Session, price_in:PriceCreate):
    db_price = Price(
        amount=price_in.amount,
        price_type=price_in.price_type,
        currency=price_in.currency
    )
    session.add(db_price)
    session.commit()
    session.refresh(db_price)
    return db_price




def get_prices_is_active(session:Session):
    db_prices = session.exec(select(Price).where(Price.is_active == True)).all()
    return db_prices if db_prices else []




def get_price_by_id(session:Session, price_id:int):
    db_price = session.exec(select(Price)
            .where(Price.is_active == True)
            .where(Price.id == price_id)).first()
    return db_price if db_price else None



def get_prices_by_limit(session:Session, skip:int=0, 
                limit:int=50):
    statement = (select(Price).where(Price.is_active == True)
                .offset(skip).limit(limit))
    db_prices = session.exec(statement).all()
    return db_prices if db_prices else []



def get_prices_by_min_max_amount(session:Session, min_amount:float | None=None,
                    max_amount:float | None=None):
    statement = select(Price).where(Price.is_active == True)
    if min_amount is not None:
        statement = statement.where(Price.amount >= min_amount)
    if max_amount is not None:
        statement = statement.where(Price.amount <= max_amount)
    db_prices = session.exec(statement).all()
    return db_prices if db_prices else []



def update_price(session:Session, price_id:int, price_in:PriceUpdate):
    db_price = get_price_by_id(session, price_id)
    if not db_price:
        return None
    price_data = price_in.model_dump(exclude_unset=True)
    for x, y in price_data.items():
        setattr(db_price, x, y)
    session.add(db_price)
    session.commit()
    session.refresh(db_price)
    return db_price



def delete_price(session:Session, price_id:int):
    db_price = get_price_by_id(session, price_id)
    if not db_price:
        return None
    db_price.is_active = False
    session.add(db_price)
    session.commit()
    session.refresh(db_price)
    return db_price


