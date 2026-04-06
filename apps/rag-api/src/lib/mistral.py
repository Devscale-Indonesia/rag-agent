import httpx

from src.core.settings import settings

BASE_URL = "https://api.mistral.ai/v1"


async def mistral_ocr(document: dict) -> dict:
    async with httpx.AsyncClient(timeout=120) as client:
        resp = await client.post(
            f"{BASE_URL}/ocr",
            headers={
                "Authorization": f"Bearer {settings.mistral_api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": "mistral-ocr-latest",
                "document": document,
            },
        )
        resp.raise_for_status()
    return resp.json()
