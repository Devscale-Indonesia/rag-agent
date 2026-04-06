from typing import Annotated

from fastapi import APIRouter, File, UploadFile

from src.modules.documents import service

router = APIRouter(prefix="/documents", tags=["documents"])


@router.post("/")
async def upload_document(file: Annotated[UploadFile, File()]):
    return await service.upload(file)


@router.get("/")
async def list_documents():
    return await service.list_documents()


@router.get("/{document_id}")
async def get_document(document_id: str):
    return await service.get_by_id(document_id)


@router.delete("/{document_id}")
async def delete_document(document_id: str):
    return await service.delete(document_id)
