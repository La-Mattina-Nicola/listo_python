from models import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.shopping_list import ShoppingList
    from models.user import User
    from models.suggestion_vote import SuggestionVote


class Suggestion(Base):
    __tablename__ = "suggestions"

    # Champs sans default EN PREMIER
    list_id: Mapped[int] = mapped_column(ForeignKey("shopping_lists.id"))
    proposed_by_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    ingredient_id: Mapped[int] = mapped_column(ForeignKey("ingredients.id"))
    quantity: Mapped[float] = mapped_column()

    # Champs avec default ENSUITE
    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    status: Mapped[str] = mapped_column(default="pending")

    # Relationships toujours avec init=False
    list: Mapped["ShoppingList"] = relationship(
        back_populates="suggestions", init=False
    )
    proposed_by: Mapped["User"] = relationship(back_populates="suggestions", init=False)
    votes: Mapped[list["SuggestionVote"]] = relationship(
        back_populates="suggestion", default_factory=list, init=False
    )
