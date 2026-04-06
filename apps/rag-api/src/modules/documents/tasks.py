import asyncio
import uuid

from chonkie import SemanticChunker
from sqlmodel import Session

from src.lib.celery import celery_app
from src.lib.chroma import get_collection
from src.lib.db import engine
from src.models.document import Document
from src.models.page import Page
from src.modules.documents.keypoints import extract_keypoints
from src.modules.ocr.service import extract_text_from_file

chunker = SemanticChunker(
    embedding_model="minishlab/potion-base-32M",
    chunk_size=256,
    threshold=0.5,
)


async def _process(document_id: str, file_bytes: bytes, filename: str):
    pages = await extract_text_from_file(file_bytes, filename)

    chroma_ids = []
    chroma_docs = []
    chroma_metas = []

    with Session(engine) as session:
        doc = session.get(Document, document_id)
        if doc:
            doc.total_pages = len(pages)
            session.add(doc)

        for page in pages:
            page_num = page["page"]
            text = page["text"]

            keypoints = ""
            if text.strip():
                keypoints = await extract_keypoints(text)

            page_record = Page(
                document_id=document_id,
                page_number=page_num,
                raw_content=text,
                keypoints=keypoints,
            )
            session.add(page_record)

            chunks = chunker.chunk(keypoints) if keypoints else []
            for chunk in chunks:
                chunk_id = str(uuid.uuid4())
                chroma_ids.append(chunk_id)
                chroma_docs.append(chunk.text)
                chroma_metas.append({
                    "document_id": document_id,
                    "page_id": page_num,
                    "filename": filename,
                })

        session.commit()

    if chroma_ids:
        get_collection().add(ids=chroma_ids, documents=chroma_docs, metadatas=chroma_metas)

    return {"document_id": document_id, "pages": len(pages), "chunks": len(chroma_ids)}


@celery_app.task(name="process_document")
def process_document(document_id: str, file_bytes_hex: str, filename: str):
    file_bytes = bytes.fromhex(file_bytes_hex)
    return asyncio.run(_process(document_id, file_bytes, filename))
