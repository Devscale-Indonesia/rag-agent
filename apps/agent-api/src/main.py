from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.modules.agent.router import router as agent_router
from src.modules.sessions.router import router as sessions_router

app = FastAPI(title="agent-api")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(agent_router, prefix="/api")
app.include_router(sessions_router, prefix="/api")


@app.get("/")
def root():
    return {"app": "agent-api", "status": "ok"}
