from __future__ import annotations

import os
from typing import List
from langchain_core.documents import Document
from langchain_community.vectorstores import Chroma, FAISS
from langchain_core.embeddings import Embeddings

from app.core.config import settings
from app.core.embeddings import get_embeddings


class VectorStoreManager:
    def __init__(self, embeddings: Embeddings | None = None) -> None:
        self.embeddings = embeddings or get_embeddings()
        self.backend = settings.vector_store_backend.lower()
        self.persist_dir = settings.vector_store_dir
        os.makedirs(self.persist_dir, exist_ok=True)
        self.store = self._init_store()

    def _init_store(self):
        if self.backend == "faiss":
            # For FAISS, we lazily initialize in-memory and persist on demand
            return None
        # default chroma
        return Chroma(persist_directory=self.persist_dir, embedding_function=self.embeddings)

    def _get_faiss_store(self):
        if self.store is not None:
            return self.store
        path = os.path.join(self.persist_dir, "faiss.index")
        if os.path.exists(path):
            self.store = FAISS.load_local(folder_path=self.persist_dir, embeddings=self.embeddings, allow_dangerous_deserialization=True)
        else:
            self.store = FAISS.from_documents([], self.embeddings)
        return self.store

    def add_documents(self, docs: List[Document], collection_id: str = "default") -> List[str]:
        if self.backend == "faiss":
            store = self._get_faiss_store()
            ids = store.add_documents(docs)
            store.save_local(self.persist_dir)
            return ids
        # chroma supports collections via collection_name; use separate instance per collection
        chroma = Chroma(
            collection_name=collection_id,
            persist_directory=self.persist_dir,
            embedding_function=self.embeddings,
        )
        ids = chroma.add_documents(docs)
        chroma.persist()
        return ids

    def get_retriever(self, collection_id: str = "default", k: int = 4):
        if self.backend == "faiss":
            store = self._get_faiss_store()
            return store.as_retriever(search_kwargs={"k": k})
        chroma = Chroma(
            collection_name=collection_id,
            persist_directory=self.persist_dir,
            embedding_function=self.embeddings,
        )
        return chroma.as_retriever(search_kwargs={"k": k})

    def delete_collection(self, collection_id: str):
        if self.backend == "faiss":
            # Not implemented for FAISS in this scaffold
            return
        chroma = Chroma(
            collection_name=collection_id,
            persist_directory=self.persist_dir,
            embedding_function=self.embeddings,
        )
        chroma.delete_collection()
