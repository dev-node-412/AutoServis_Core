from sqlmodel import Session, select
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.security import hash_password


def create_user(session:Session, user_in:UserCreate):
    password_in = hash_password(user_in.password)
    db_user = User(
        first_name=user_in.first_name,
        last_name=user_in.last_name,
        phone=user_in.phone,
        email=user_in.email,
        role=user_in.role,
        password=password_in
    )
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user



def get_users_is_active(session:Session):
    db_users = session.exec(select(User).where(User.is_active == True)).all()
    return db_users if db_users else []



def get_user_by_id(session:Session, user_id:int):
    db_user = session.exec(select(User)
                .where(User.is_active == True)
                .where(User.id == user_id)).first()
    return db_user if db_user else None



def get_users_by_limit(session:Session, skip:int=0, limit:int=50):
    db_users = session.exec(select(User)
                .where(User.is_active == True)
                .offset(skip).limit(limit)).all()
    return db_users if db_users else []



def get_users_by_min_max(session:Session, min_id:int | None=None,
                max_id:int | None=None):
    statement = select(User).where(User.is_active == True)
    if min_id is not None:
        statement = statement.where(User.id >= min_id)
    if max_id is not None:
        statement = statement.where(User.id <= max_id)
    db_users = session.exec(statement).all()
    return db_users if db_users else []



def update_user(session:Session, user_id:int, user_in:UserUpdate):
    db_user = get_user_by_id(session, user_id)
    if not db_user:
        return None
    user_data = user_in.model_dump(exclude_unset=True)
    for x, y in user_data.items():
        setattr(db_user, x, y)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user



def delete_user(session:Session, user_id:int):
    db_user = get_user_by_id(session, user_id)
    if not db_user:
        return None
    db_user.is_active = False
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user