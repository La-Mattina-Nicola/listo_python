from models import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Boolean, ForeignKey
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.suggestion import Suggestion
    from models.user import User


class SuggestionVote(Base):
    __tablename__ = "suggestion_votes"

    suggestion_id: Mapped[int] = mapped_column(ForeignKey("suggestions.id"))
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    vote: Mapped[bool] = mapped_column(nullable=False)
    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    suggestion: Mapped["Suggestion"] = relationship(back_populates="votes", init=False)
    user: Mapped["User"] = relationship(back_populates="votes", init=False)
