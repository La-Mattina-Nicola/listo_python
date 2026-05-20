from models import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String


class Ingredient(Base):
    __tablename__ = "ingredients"

    name: Mapped[str] = mapped_column(String, nullable=False)
    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    unit: Mapped[str] = mapped_column(String, default="unit")
