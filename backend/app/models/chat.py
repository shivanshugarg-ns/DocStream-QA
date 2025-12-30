from pydantic import BaseModel
from typing import List, Optional


class ChatQuestion(BaseModel):
    session_id: str
    question: str
    collection_id: str = "default"


class SourceCitation(BaseModel):
    source: str
    file_path: Optional[str] = None
    page: Optional[int] = None
    snippet: Optional[str] = None


class ChatAnswer(BaseModel):
    session_id: str
    question: str
    answer: str
    citations: List[SourceCitation]


class ResetRequest(BaseModel):
    session_id: str
