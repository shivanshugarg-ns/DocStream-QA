from fastapi import APIRouter

from app.core.vectorstore import VectorStoreManager
from app.core.session_manager import SessionManager
from app.core.qa_chain import QAService
from app.models.chat import ChatQuestion, ChatAnswer, SourceCitation, ResetRequest

router = APIRouter()

_vector_manager = VectorStoreManager()
_sessions = SessionManager()
_qa = QAService(_vector_manager, _sessions)


def _build_citations(sources):
    citations = []
    for doc in sources:
        metadata = doc.metadata or {}
        citations.append(
            SourceCitation(
                source=metadata.get("source", "unknown"),
                file_path=metadata.get("file_path"),
                page=metadata.get("page"),
                snippet=(doc.page_content[:200] if doc.page_content else None),
            )
        )
    return citations


@router.post("/ask", response_model=ChatAnswer)
async def ask(payload: ChatQuestion):
    answer, sources = _qa.ask(
        session_id=payload.session_id,
        question=payload.question,
        collection_id=payload.collection_id,
    )
    citations = _build_citations(sources)
    return ChatAnswer(
        session_id=payload.session_id,
        question=payload.question,
        answer=answer,
        citations=citations,
    )


@router.post("/reset")
async def reset(payload: ResetRequest):
    _sessions.reset(payload.session_id)
    return {"status": "reset"}
