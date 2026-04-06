from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.modules.documents.router import router as documents_router
from src.modules.frontend.router import router as frontend_router
from src.modules.pages.router import router as pages_router
from src.modules.search.router import router as search_router

app = FastAPI(title="rag-api")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(documents_router, prefix="/api")
app.include_router(pages_router, prefix="/api")
app.include_router(search_router, prefix="/api")
app.include_router(frontend_router)
