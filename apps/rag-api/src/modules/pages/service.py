from sqlmodel import Session, select

from src.lib.db import engine
from src.models.page import Page
from src.modules.pages.schema import PageResponse


async def get_page(document_id: str, page_number: int):
    with Session(engine) as session:
        page = session.exec(
            select(Page).where(
                Page.document_id == document_id,
                Page.page_number == page_number,
            )
        ).first()
        if not page:
            return None
        return PageResponse(
            id=page.id,
            document_id=page.document_id,
            page_number=page.page_number,
            raw_content=page.raw_content,
            keypoints=page.keypoints,
            created_at=page.created_at.isoformat(),
            updated_at=page.updated_at.isoformat(),
        )
