from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from src.modules.agent import agent
from src.modules.agent.schema import ChatRequest

router = APIRouter(prefix="/chat", tags=["chat"])


@router.get("/")
async def chat_history(session_id: str):
    return await agent.get_history(session_id)


@router.post("/")
async def chat(req: ChatRequest):
    return StreamingResponse(
        agent.run_stream(req.message, req.session_id),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )
