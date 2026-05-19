import os
import httpx
from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from app.schemas import RecipeSearchResult, RecipeDetail
from dotenv import load_dotenv

load_dotenv()

router = APIRouter()

SPOONACULAR_API_KEY = os.getenv("SPOONACULAR_API_KEY", "")
BASE_URL = "https://api.spoonacular.com"


@router.get("/", response_model=List[RecipeSearchResult])
async def search_recipes(
    ingredients: str = Query(..., description="Comma-separated ingredients e.g. egg,tomato,cheese"),
    number: int = Query(5, description="Number of results to return", le=10),
    diet: Optional[str] = Query(None, description="Diet filter: vegetarian, vegan, gluten-free")
):
    """
    Search recipes by ingredients.
    Example: /recipes?ingredients=egg,tomato&number=5&diet=vegetarian
    """
    if not SPOONACULAR_API_KEY:
        raise HTTPException(status_code=500, detail="SPOONACULAR_API_KEY not set in .env file")

    params = {
        "ingredients": ingredients,
        "number": number,
        "apiKey": SPOONACULAR_API_KEY,
        "ranking": 1,
        "ignorePantry": True
    }
    if diet:
        params["diet"] = diet

    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{BASE_URL}/recipes/findByIngredients", params=params)
            response.raise_for_status()
            data = response.json()

            results = []
            for item in data:
                results.append(RecipeSearchResult(
                    id=item["id"],
                    title=item["title"],
                    image=item.get("image"),
                    used_ingredients=[i["name"] for i in item.get("usedIngredients", [])],
                    missed_ingredients=[i["name"] for i in item.get("missedIngredients", [])]
                ))
            return results

        except httpx.HTTPStatusError as e:
            raise HTTPException(status_code=e.response.status_code, detail="Error fetching recipes from Spoonacular")
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))


@router.get("/{recipe_id}", response_model=RecipeDetail)
async def get_recipe_detail(recipe_id: int):
    """
    Get detailed information about a specific recipe by its ID.
    """
    params = {
        "apiKey": SPOONACULAR_API_KEY,
        "includeNutrition": False
    }

    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{BASE_URL}/recipes/{recipe_id}/information", params=params)
            response.raise_for_status()
            data = response.json()

            # Determine diet type
            diet_tags = []
            if data.get("vegetarian"):
                diet_tags.append("vegetarian")
            if data.get("vegan"):
                diet_tags.append("vegan")
            if data.get("glutenFree"):
                diet_tags.append("gluten-free")

            ingredients = [
                i["original"] for i in data.get("extendedIngredients", [])
            ]

            return RecipeDetail(
                id=data["id"],
                title=data["title"],
                image=data.get("image"),
                instructions=data.get("instructions", "No instructions available."),
                diet_type=", ".join(diet_tags) if diet_tags else "none",
                ingredients=ingredients
            )

        except httpx.HTTPStatusError as e:
            raise HTTPException(status_code=e.response.status_code, detail="Recipe not found")
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))
