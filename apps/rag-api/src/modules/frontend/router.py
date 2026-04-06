from pathlib import Path

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter(tags=["frontend"])
templates = Jinja2Templates(
    directory=Path(__file__).resolve().parent.parent.parent.parent / "templates"
)


@router.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(request, "documents.html")


@router.get("/documents", response_class=HTMLResponse)
def documents_page(request: Request):
    return templates.TemplateResponse(request, "documents.html")


@router.get("/documents/{document_id}", response_class=HTMLResponse)
def document_detail_page(request: Request, document_id: str):
    return templates.TemplateResponse(
        request, "document_detail.html", {"document_id": document_id}
    )


@router.get("/upload", response_class=HTMLResponse)
def upload_page(request: Request):
    return templates.TemplateResponse(request, "upload.html")


@router.get("/search", response_class=HTMLResponse)
def search_page(request: Request):
    return templates.TemplateResponse(request, "search.html")
