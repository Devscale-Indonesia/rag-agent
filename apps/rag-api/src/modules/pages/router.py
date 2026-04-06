from fastapi import APIRouter

from src.modules.pages import service

router = APIRouter(prefix="/pages", tags=["pages"])


@router.get("/")
async def get_page(doc_id: str, page_number: int):
    return await service.get_page(doc_id, page_number)
