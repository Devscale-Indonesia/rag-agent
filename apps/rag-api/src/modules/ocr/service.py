import base64

from src.lib.mistral import mistral_ocr


async def extract_text_from_file(file_bytes: bytes, filename: str) -> list[dict]:
    encoded = base64.standard_b64encode(file_bytes).decode("utf-8")

    document = {
        "type": "document_url",
        "document_url": f"data:application/pdf;base64,{encoded}",
    }

    data = await mistral_ocr(document)
    pages = []
    for i, page in enumerate(data.get("pages", []), start=1):
        pages.append({"page": i, "text": page.get("markdown", "")})
    return pages
