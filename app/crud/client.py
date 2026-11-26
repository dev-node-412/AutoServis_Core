from sqlmodel import Session, select
from app.models.client import Client
from app.schemas.client import ClientCreate, ClientUpdate





def create_client(session:Session, client_in:ClientCreate):
    db_client = Client(
        first_name=client_in.first_name,
        last_name=client_in.last_name,
        phone=client_in.phone,
        email=client_in.email
    )
    session.add(db_client)
    session.commit()
    session.refresh(db_client)
    return db_client




def get_clients_is_active(session:Session):
    db_clients = session.exec(select(Client).where(Client.is_active == True)).all()
    return db_clients if db_clients else []



def get_client_by_id(session:Session, client_id:int):
    db_client = session.exec(select(Client).where(Client.id == client_id)
            .where(Client.is_active == True)).first()
    return db_client if db_client else None




def get_clients_by_limit(session:Session, skip:int=0, limit:int=100):
    statement = select(Client).where(Client.is_active == True)
    statement = statement.offset(skip).limit(limit)
    db_clients = session.exec(statement).all()
    return db_clients if db_clients else []



def get_clients_by_min_max(session:Session, min_id:int | None=None, max_id:int | None=None):
    statement = select(Client).where(Client.is_active == True)
    if min_id is not None:
        statement = statement.where(Client.id >= min_id)
    if max_id is not None:
        statement = statement.where(Client.id <= max_id)
    db_clients = session.exec(statement).all()
    return db_clients if db_clients else []




def update_client(session:Session, client_id:int, client_in:ClientUpdate):
    db_client = get_client_by_id(session, client_id)
    if not db_client:
        return None
    client_data = client_in.model_dump(exclude_unset=True)
    for key, value in client_data.items():
        setattr(db_client, key, value)
    session.add(db_client)
    session.commit()
    session.refresh(db_client)
    return db_client




def delete_client(session:Session, client_id:int):
    db_client = get_client_by_id(session, client_id)
    if not db_client:
        return None
    db_client.is_active = False
    session.add(db_client)
    session.commit()
    session.refresh(db_client)
    return db_client