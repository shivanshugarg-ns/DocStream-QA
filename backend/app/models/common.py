from pydantic import BaseModel
from typing import Optional


class ErrorInfo(BaseModel):
    type: str
    message: str
    detail: Optional[str] = None


class ErrorResponse(BaseModel):
    error: ErrorInfo
