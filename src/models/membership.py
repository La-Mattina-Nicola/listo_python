from models import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, String
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.user import User
    from models.group import Group


class Membership(Base):
    __tablename__ = "memberships"

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    group_id: Mapped[int] = mapped_column(ForeignKey("groups.id"))
    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    role: Mapped[str] = mapped_column(String, default="member")
    joined_at: Mapped[str] = mapped_column(String, default="now")
    user: Mapped["User"] = relationship(back_populates="memberships", init=False)
    group: Mapped["Group"] = relationship(back_populates="memberships", init=False)
