from models import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Boolean
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.membership import Membership
    from models.shopping_list import ShoppingList


class Group(Base):
    __tablename__ = "groups"

    name: Mapped[str] = mapped_column(String, nullable=False)
    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    is_private: Mapped[bool] = mapped_column(Boolean, default=False)
    memberships: Mapped[list["Membership"]] = relationship(
        back_populates="group", default_factory=list, init=False
    )
    lists: Mapped[list["ShoppingList"]] = relationship(
        back_populates="group", default_factory=list, init=False
    )
