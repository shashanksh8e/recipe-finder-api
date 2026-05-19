from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.favourite import Favourite
from app.schemas import FavouriteCreate, FavouriteResponse

router = APIRouter()


@router.post("/", response_model=FavouriteResponse, status_code=201)
def save_favourite(favourite: FavouriteCreate, db: Session = Depends(get_db)):
    """
    Save a recipe to your favourites.
    """
    existing = db.query(Favourite).filter(Favourite.recipe_id == favourite.recipe_id).first()
    if existing:
        raise HTTPException(status_code=400, detail="Recipe already in favourites")

    db_favourite = Favourite(**favourite.model_dump())
    db.add(db_favourite)
    db.commit()
    db.refresh(db_favourite)
    return db_favourite


@router.get("/", response_model=List[FavouriteResponse])
def list_favourites(db: Session = Depends(get_db)):
    """
    Get all saved favourite recipes.
    """
    return db.query(Favourite).all()


@router.delete("/{favourite_id}", status_code=200)
def delete_favourite(favourite_id: int, db: Session = Depends(get_db)):
    """
    Remove a recipe from favourites by its ID.
    """
    favourite = db.query(Favourite).filter(Favourite.id == favourite_id).first()
    if not favourite:
        raise HTTPException(status_code=404, detail="Favourite not found")

    db.delete(favourite)
    db.commit()
    return {"message": f"Favourite '{favourite.title}' removed successfully"}
