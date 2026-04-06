from fastapi import APIRouter

from src.modules.sessions import service

router = APIRouter(prefix="/sessions", tags=["sessions"])


@router.post("/")
async def create_session():
    return await service.create_session()


@router.delete("/{session_id}")
async def delete_session(session_id: str):
    return await service.delete_session(session_id)
