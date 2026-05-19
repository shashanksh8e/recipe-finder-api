from pydantic import BaseModel
from typing import Optional


class RecipeSearchResult(BaseModel):
    id: int
    title: str
    image: Optional[str] = None
    used_ingredients: Optional[list] = []
    missed_ingredients: Optional[list] = []


class RecipeDetail(BaseModel):
    id: int
    title: str
    image: Optional[str] = None
    instructions: Optional[str] = None
    diet_type: Optional[str] = None
    ingredients: Optional[list] = []


class FavouriteCreate(BaseModel):
    recipe_id: int
    title: str
    image: Optional[str] = None
    ingredients: Optional[str] = None
    instructions: Optional[str] = None
    diet_type: Optional[str] = None


class FavouriteResponse(BaseModel):
    id: int
    recipe_id: int
    title: str
    image: Optional[str] = None
    ingredients: Optional[str] = None
    instructions: Optional[str] = None
    diet_type: Optional[str] = None

    class Config:
        from_attributes = True
