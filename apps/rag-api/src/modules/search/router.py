from fastapi import APIRouter

from src.modules.search import service

router = APIRouter(prefix="/search", tags=["search"])


@router.get("/")
async def search(q: str, top_k: int = 5):
    return await service.search(q, top_k)
