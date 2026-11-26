from sqlmodel import Session
from fastapi import HTTPException, Depends, APIRouter
from app.database import get_session
from app.schemas.review import ReviewCreate, ReviewRead, ReviewUpdate
from app.crud.review import (create_review, get_review_by_id, get_reviews, 
        get_reviews_by_limit, get_reviews_by_rating, update_review,
        delete_review)
from app.enums import UserRole
from app.security import require_roles, get_current_user



# Відгуки
router = APIRouter(tags=['Reviews'])



@router.post('/',response_model=ReviewRead, status_code=201)
def review_create(review_in:ReviewCreate, 
        session:Session=Depends(get_session),
        current_user=Depends(get_current_user)):
    db_review = create_review(session=session, review_in=review_in)
    if not db_review:
        raise HTTPException(status_code=400, 
                detail=f"Не коректно введені дані при створені відгуків ")
    return db_review




@router.get('/reviews', response_model=list[ReviewRead], status_code=200)
def reviews_get(session:Session=Depends(get_session)):
    db_reviews = get_reviews(session=session)
    if not db_reviews:
        raise HTTPException(status_code=404, 
            detail=f"Відгуки відсутні")
    return db_reviews



@router.get('/limit', response_model=list[ReviewRead], status_code=200)
def reviews_by_limit_get(skip:int=0, limit:int=50,
        session:Session=Depends(get_session)):
    db_reviews = get_reviews_by_limit(session=session, skip=skip,
                limit=limit)
    if not db_reviews:
        raise HTTPException(status_code=404, 
            detail=f"Відгуки відсутні")
    return db_reviews



@router.get('/min_rating/max_rating', response_model=list[ReviewRead], status_code=200)
def reviews_by_rating_get(min_rating:int | None=None, max_rating:int | None=None,
            session:Session=Depends(get_session)):
    db_reviews = get_reviews_by_rating(session=session, min_rating=min_rating,
                max_rating=max_rating)
    if not db_reviews:
        raise HTTPException(status_code=404, 
            detail=f"Відгуки за мінімальним {min_rating} та максимальним {max_rating} рейтингом відсутні")
    return db_reviews





@router.get('/{review_id}', response_model=ReviewRead, status_code=200)
def review_by_id_get(review_id:int, session:Session=Depends(get_session)):
    db_review = get_review_by_id(session=session, review_id=review_id)
    if not db_review:
        raise HTTPException(status_code=404, 
            detail=f"Відгук за номером {review_id} відсутній")
    return db_review



@router.patch('/{review_id}', response_model=ReviewRead, status_code=200)
def review_update(review_id:int, review_in:ReviewUpdate,
            session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN))):
    db_review = update_review(session=session, review_id=review_id,
                review_in=review_in)
    if not db_review:
        raise HTTPException(status_code=404, 
                detail=f"Відгук за номером {review_id} відсутній")
    return db_review



@router.delete('/{review_id}', response_model=ReviewRead, status_code=200)
def review_delete(review_id:int, session:Session=Depends(get_session),
        current_user=Depends(require_roles(UserRole.DIRECTOR, UserRole.ADMIN))):
    db_review = delete_review(session=session, review_id=review_id)
    if not db_review:
        raise HTTPException(status_code=404, 
                detail=f"Відгук за номером {review_id} відсутній")
    return db_review


