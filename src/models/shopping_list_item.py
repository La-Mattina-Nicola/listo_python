from models import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Float, Enum, ForeignKey
from typing import TYPE_CHECKING
import enum

if TYPE_CHECKING:
    from models.shopping_list import ShoppingList
    from models.ingredient import Ingredient


class ItemStatus(str, enum.Enum):
    pending = "pending"
    to_buy = "to_buy"
    checked = "checked"
    bought = "bought"


class ShoppingListItem(Base):
    __tablename__ = "shopping_list_items"

    list_id: Mapped[int] = mapped_column(ForeignKey("shopping_lists.id"))
    ingredient_id: Mapped[int] = mapped_column(ForeignKey("ingredients.id"))
    quantity: Mapped[float] = mapped_column(Float)
    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    status: Mapped[ItemStatus] = mapped_column(
        Enum(ItemStatus), default=ItemStatus.to_buy
    )
    list: Mapped["ShoppingList"] = relationship(back_populates="items", init=False)
    ingredient: Mapped["Ingredient"] = relationship(init=False)
