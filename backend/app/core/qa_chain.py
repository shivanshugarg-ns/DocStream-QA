from __future__ import annotations

from typing import List, Tuple
from langchain_openai import ChatOpenAI
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from app.core.config import settings
from app.core.vectorstore import VectorStoreManager
from app.core.session_manager import SessionManager


class QAService:
    def __init__(self, vector_manager: VectorStoreManager, sessions: SessionManager) -> None:
        self.vector_manager = vector_manager
        self.sessions = sessions
        self.llm = ChatOpenAI(
            model=settings.openai_model_name,
            openai_api_key=settings.openai_api_key,
            temperature=0.1,
        )

    def _build_chain(self, collection_id: str):
        retriever = self.vector_manager.get_retriever(collection_id=collection_id)
        system_prompt = (
            "You are a helpful assistant that answers questions based on provided documents. "
            "Cite sources concisely."
        )
        prompt = ChatPromptTemplate.from_messages(
            [("system", system_prompt), ("human", "{question}\n\nContext:\n{context}")]
        )
        chain = (
            prompt
            | self.llm
            | StrOutputParser()
        )
        return chain, retriever

    def ask(self, session_id: str, question: str, collection_id: str = "default") -> Tuple[str, List[Document]]:
        chain, retriever = self._build_chain(collection_id)
        # Build context from retrieved docs using retriever.invoke (new LC interface)
        docs_result = retriever.invoke(question)
        docs: List[Document] = list(docs_result) if isinstance(docs_result, list) else []
        context = "\n\n".join([d.page_content for d in docs])
        answer = chain.invoke({"question": question, "context": context})
        # store history minimally
        self.sessions.append(session_id, question, answer)
        return answer, docs
