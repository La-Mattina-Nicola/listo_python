from models import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.membership import Membership
    from models.suggestion_vote import SuggestionVote


class User(Base):
    __tablename__ = "users"

    name: Mapped[str] = mapped_column(String, nullable=False)
    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    memberships: Mapped[list["Membership"]] = relationship(
        back_populates="user", default_factory=list, init=False
    )
    votes: Mapped[list["SuggestionVote"]] = relationship(
        back_populates="user", default_factory=list, init=False
    )
