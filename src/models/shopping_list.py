from models import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.group import Group
    from models.shopping_list_item import ShoppingListItem
    from models.suggestion import Suggestion


class ShoppingList(Base):
    __tablename__ = "shopping_lists"

    name: Mapped[str] = mapped_column(String, nullable=False)
    group_id: Mapped[int] = mapped_column(ForeignKey("groups.id"))
    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    group: Mapped["Group"] = relationship(back_populates="lists", init=False)
    items: Mapped[list["ShoppingListItem"]] = relationship(
        back_populates="list", default_factory=list, init=False
    )
    suggestions: Mapped[list["Suggestion"]] = relationship(
        back_populates="list", default_factory=list, init=False
    )
