from sqlalchemy import Column, Integer, String, Text
from app.database import Base


class Favourite(Base):
    __tablename__ = "favourites"

    id = Column(Integer, primary_key=True, index=True)
    recipe_id = Column(Integer, unique=True, index=True)
    title = Column(String(255), nullable=False)
    image = Column(String(500), nullable=True)
    ingredients = Column(Text, nullable=True)
    instructions = Column(Text, nullable=True)
    diet_type = Column(String(100), nullable=True)
