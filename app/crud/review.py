from sqlmodel import Session, select
from app.models.review import Review
from app.schemas.review import ReviewCreate, ReviewUpdate



def create_review(session:Session, review_in:ReviewCreate):
    db_review = Review(
        text=review_in.text,
        rating=review_in.rating
    )
    session.add(db_review)
    session.commit()
    session.refresh(db_review)
    return db_review


def get_reviews(session:Session):
    db_reviews = session.exec(select(Review)
                .where(Review.is_active == True)).all()
    return db_reviews if db_reviews else []



def get_review_by_id(session:Session, review_id:int):
    db_review = session.exec(select(Review)
                .where(Review.is_active == True)
                .where(Review.id == review_id)).first()
    return db_review if db_review else None


def get_reviews_by_limit(session:Session, skip:int=0, limit:int=50):
    db_reviews = session.exec(select(Review)
                .where(Review.is_active == True)
                .offset(skip).limit(limit)).all()
    return db_reviews if db_reviews else []



def get_reviews_by_rating(session:Session, min_rating:int | None=None, 
            max_rating:int | None=None):
    statement = select(Review).where(Review.is_active == True)
    if min_rating is not None:
        statement = statement.where(Review.rating >= min_rating)
    if max_rating is not None:
        statement = statement.where(Review.rating <= max_rating)
    db_reviews = session.exec(statement).all()
    return db_reviews if db_reviews else []



def update_review(session:Session, review_id:int, review_in:ReviewUpdate):
    db_review = get_review_by_id(session, review_id)
    if not db_review:
        return None
    review_data = review_in.model_dump(exclude_unset=True)
    for x, y in review_data.items():
        setattr(db_review, x, y)
    session.add(db_review)
    session.commit()
    session.refresh(db_review)
    return db_review




def delete_review(session:Session, review_id:int):
    db_review = get_review_by_id(session, review_id)
    if not db_review:
        return None
    db_review.is_active = False
    session.add(db_review)
    session.commit()
    session.refresh(db_review)
    return db_review



