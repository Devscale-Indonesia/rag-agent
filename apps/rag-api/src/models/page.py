import uuid
from datetime import UTC, datetime

from sqlmodel import Field, Relationship, SQLModel


class Page(SQLModel, table=True):
    __tablename__ = "pages"

    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True)
    document_id: str = Field(foreign_key="documents.id")
    page_number: int
    raw_content: str = ""
    keypoints: str = ""
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

    document: "Document" = Relationship(back_populates="pages")  # noqa: F821  # ty: ignore[unresolved-reference]
