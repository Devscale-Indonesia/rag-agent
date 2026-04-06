from pydantic import BaseModel


class SearchResultItem(BaseModel):
    raw_content: str
    keypoints: str
    metadata: dict
    distance: float


class SearchResponse(BaseModel):
    query: str
    results: list[SearchResultItem]
