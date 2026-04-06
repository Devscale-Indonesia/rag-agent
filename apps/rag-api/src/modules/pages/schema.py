from pydantic import BaseModel


class PageResponse(BaseModel):
    id: str
    document_id: str
    page_number: int
    raw_content: str
    keypoints: str
    created_at: str
    updated_at: str
