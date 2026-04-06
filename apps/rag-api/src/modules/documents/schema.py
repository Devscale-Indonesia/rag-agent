from pydantic import BaseModel


class UploadDocumentResponse(BaseModel):
    id: str
    filename: str
    task_id: str
    status: str


class DocumentItem(BaseModel):
    id: str
    filename: str
    total_pages: int
    created_at: str


class PageItem(BaseModel):
    id: str
    page_number: int
    raw_content: str
    keypoints: str
    created_at: str
    updated_at: str


class DocumentDetail(BaseModel):
    id: str
    filename: str
    total_pages: int
    created_at: str
    pages: list[PageItem]


class DeleteDocumentResponse(BaseModel):
    id: str
    deleted: bool
