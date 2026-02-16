from sqlalchemy import String, ForeignKey, Table, Column, Integer, UniqueConstraint, Text
from sqlalchemy.orm import mapped_column, Mapped, relationship

from models.base import CreatedBase, Base

film_category = Table(
    "film_category",
    Base.metadata,
    Column("film_id", ForeignKey("films.id"), primary_key=True),
    Column("category_id", ForeignKey("categories.id"), primary_key=True),
)


class Film(Base):
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text, nullable=True)
    release_year: Mapped[str] = mapped_column(Integer, nullable=True)

    categories = relationship("Category", secondary=film_category, back_populates="films")

    def __str__(self):
        return f"{self.id} - {self.title}"


class Category(Base):
    name: Mapped[str] = mapped_column(String(255))

    films = relationship("Film", secondary=film_category, back_populates="categories")

    def __str__(self):
        return f"{self.id} - {self.name}"
