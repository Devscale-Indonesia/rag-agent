import uuid
from datetime import UTC, datetime

from sqlmodel import Field, Relationship, SQLModel


class Document(SQLModel, table=True):
    __tablename__ = "documents"

    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    filename: str
    total_pages: int = 0
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

    pages: list["Page"] = Relationship(back_populates="document")  # noqa: F821  # ty: ignore[unresolved-reference]
