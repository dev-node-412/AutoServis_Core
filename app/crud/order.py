from sqlmodel import Session, select
from app.models.order import Order
from app.schemas.order import OrderCreate, OrderUpdate




def create_order(session:Session, order_in:OrderCreate):
    db_order = Order(
        number_order=order_in.number_order,
        address=order_in.address
    )
    session.add(db_order)
    session.commit()
    session.refresh(db_order)
    return db_order



def get_orders_by_is_active(session:Session):
    db_orders = session.exec(select(Order).where(Order.is_active == True)).all()
    return db_orders if db_orders else []




def get_order_by_number_id(session:Session, number_id:int):
    db_order = session.exec(select(Order)
            .where(Order.is_active == True)
            .where(Order.id == number_id)).first()
    return db_order if db_order else None



def get_orders_by_limit_price(session:Session, skip:int=0, limit:int=50, 
            price_id:int | None=None):
    statement = select(Order).where(Order.is_active == True)
    if price_id is not None:
        statement = statement.where(Order.price_id == price_id)
    statement = statement.offset(skip).limit(limit)
    db_orders = session.exec(statement).all()
    return db_orders if db_orders else []



def get_orders_by_min_max(session:Session, min_id:int | None=None,
                max_id:int | None=None):
    statement = select(Order).where(Order.is_active == True)
    if min_id is not None:
        statement = statement.where(Order.id >= min_id)
    if max_id is not None:
        statement = statement.where(Order.id <= max_id)
    db_orders = session.exec(statement).all()
    return db_orders if db_orders else []




def update_order(session:Session, order_id:int, order_in:OrderUpdate):
    db_order = session.exec(select(Order)
                .where(Order.is_active == True)
                .where(Order.id == order_id)).first()
    if not db_order:
        return None
    order_data = order_in.model_dump(exclude_unset=True)
    for x, y in order_data.items():
        setattr(db_order, x, y)
    session.add(db_order)
    session.commit()
    session.refresh(db_order)
    return db_order



def delete_order(session:Session, order_id:int):
    db_order = session.exec(select(Order).where(Order.is_active == True)
                .where(Order.id == order_id)).first()
    if not db_order:
        return None
    db_order.is_active = False
    session.add(db_order)
    session.commit()
    session.refresh(db_order)
    return db_order
