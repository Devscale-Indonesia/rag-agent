import httpx
from agents import function_tool

from src.core.settings import settings

BASE_URL = settings.rag_api_url


@function_tool
async def search(query: str, top_k: int = 5) -> str:
    """Search documents for relevant content.

    Args:
        query: The search query.
        top_k: Number of results to return.
    """
    async with httpx.AsyncClient() as client:
        resp = await client.get(f"{BASE_URL}/search/", params={"q": query, "top_k": top_k})
        return resp.text


@function_tool
async def get_page(doc_id: str, page_number: int) -> str:
    """Get a specific page from a document.

    Args:
        doc_id: The document ID.
        page_number: The page number to retrieve.
    """
    async with httpx.AsyncClient() as client:
        resp = await client.get(f"{BASE_URL}/pages/", params={"doc_id": doc_id, "page_number": page_number})
        return resp.text
