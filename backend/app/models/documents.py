from pydantic import BaseModel
from typing import List


class UploadedDocument(BaseModel):
    id: str
    filename: str
    size_bytes: int
    collection_id: str = "default"


class DocumentListResponse(BaseModel):
    documents: List[UploadedDocument]
