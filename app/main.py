from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from app.database import engine, Base
from app.routers import recipes, favourites
import os

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="🍽️ Recipe Finder API",
    description="Find recipes by ingredients and save your favourites!",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(recipes.router, prefix="/recipes", tags=["Recipes"])
app.include_router(favourites.router, prefix="/favourites", tags=["Favourites"])


@app.get("/", response_class=HTMLResponse, tags=["Frontend"])
def frontend():
    html_path = os.path.join(os.path.dirname(__file__), "..", "frontend.html")
    if os.path.exists(html_path):
        with open(html_path, "r", encoding="utf-8") as f:
            return f.read()
    return HTMLResponse("<h2>Place frontend.html in the project root folder.</h2>")
