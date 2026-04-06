from sqlmodel import Session, select

from src.lib.chroma import get_collection
from src.lib.db import engine
from src.models.page import Page
from src.modules.search.schema import SearchResponse, SearchResultItem


async def search(query: str, top_k: int = 5):
    collection = get_collection()
    results = collection.query(
        query_texts=[query],
        n_results=top_k,
        include=["metadatas", "distances"],
    )
    items = []
    with Session(engine) as session:
        for meta, dist in zip(
            results["metadatas"][0] if results["metadatas"] else [],
            results["distances"][0] if results["distances"] else [],
            strict=False,
        ):
            page = session.exec(
                select(Page).where(
                    Page.document_id == meta["document_id"],
                    Page.page_number == meta["page_id"],
                )
            ).first()
            items.append(SearchResultItem(
                raw_content=page.raw_content if page else "",
                keypoints=page.keypoints if page else "",
                metadata=meta,
                distance=dist,
            ))
    return SearchResponse(query=query, results=items)
