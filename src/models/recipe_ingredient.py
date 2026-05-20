from models import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Float, ForeignKey
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.recipe import Recipe
    from models.ingredient import Ingredient


class RecipeIngredient(Base):
    __tablename__ = "recipe_ingredients"

    recipe_id: Mapped[int] = mapped_column(ForeignKey("recipes.id"))
    ingredient_id: Mapped[int] = mapped_column(ForeignKey("ingredients.id"))
    quantity: Mapped[float] = mapped_column(Float, nullable=False)
    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    recipe: Mapped["Recipe"] = relationship(back_populates="ingredients", init=False)
    ingredient: Mapped["Ingredient"] = relationship(init=False)
