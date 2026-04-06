import uuid

from fastapi import UploadFile
from sqlmodel import Session, select

from src.lib.chroma import get_collection
from src.lib.db import engine
from src.models.document import Document
from src.models.page import Page
from src.modules.documents.schema import (
    DeleteDocumentResponse,
    DocumentDetail,
    DocumentItem,
    PageItem,
    UploadDocumentResponse,
)
from src.modules.documents.tasks import process_document


async def upload(file: UploadFile):
    file_bytes = await file.read()
    document_id = str(uuid.uuid4())
    filename = file.filename or ""

    with Session(engine) as session:
        doc = Document(id=document_id, filename=filename)
        session.add(doc)
        session.commit()

    task = process_document.delay(document_id, file_bytes.hex(), filename)

    return UploadDocumentResponse(
        id=document_id,
        filename=filename,
        task_id=task.id,
        status="processing",
    )


async def list_documents():
    with Session(engine) as session:
        docs = session.exec(select(Document)).all()
        return [
            DocumentItem(
                id=doc.id,
                filename=doc.filename,
                total_pages=doc.total_pages,
                created_at=doc.created_at.isoformat(),
            )
            for doc in docs
        ]


async def delete(document_id: str):
    with Session(engine) as session:
        pages = session.exec(
            select(Page).where(Page.document_id == document_id)
        ).all()
        for p in pages:
            session.delete(p)
        doc = session.get(Document, document_id)
        if doc:
            session.delete(doc)
        session.commit()

    collection = get_collection()
    chroma_results = collection.get(where={"document_id": document_id})
    if chroma_results["ids"]:
        collection.delete(ids=chroma_results["ids"])

    return DeleteDocumentResponse(id=document_id, deleted=True)


async def get_by_id(document_id: str):
    with Session(engine) as session:
        doc = session.get(Document, document_id)
        if not doc:
            return None
        pages = session.exec(
            select(Page).where(Page.document_id == document_id)
        ).all()
        return DocumentDetail(
            id=doc.id,
            filename=doc.filename,
            total_pages=doc.total_pages,
            created_at=doc.created_at.isoformat(),
            pages=[
                PageItem(
                    id=p.id,
                    page_number=p.page_number,
                    raw_content=p.raw_content,
                    keypoints=p.keypoints,
                    created_at=p.created_at.isoformat(),
                    updated_at=p.updated_at.isoformat(),
                )
                for p in pages
            ],
        )
