import os
import uuid
import tempfile
from typing import List

from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.core.file_loader import load_file
from app.core.vectorstore import VectorStoreManager
from app.core.config import settings
from app.models.documents import UploadedDocument, DocumentListResponse

router = APIRouter()

vector_manager = VectorStoreManager()

documents_registry: List[UploadedDocument] = []


@router.post("/upload", response_model=DocumentListResponse)
async def upload_documents(
    files: List[UploadFile] = File(...),
    collection_id: str = Form("default"),
):
    uploaded_items: List[UploadedDocument] = []
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.max_chunk_size,
        chunk_overlap=settings.chunk_overlap,
    )

    for file in files:
        suffix = os.path.splitext(file.filename)[1]
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            content = await file.read()
            tmp.write(content)
            temp_path = tmp.name

        try:
            docs = load_file(temp_path, file.filename)
            docs = splitter.split_documents(docs)
            ids = vector_manager.add_documents(docs, collection_id=collection_id)
            # Record a single entry per uploaded file (not per chunk)
            doc_meta = UploadedDocument(
                id=str(uuid.uuid4()),
                filename=file.filename,
                size_bytes=len(content),
                collection_id=collection_id,
            )
            documents_registry.append(doc_meta)
            uploaded_items.append(doc_meta)
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

    return DocumentListResponse(documents=uploaded_items)


@router.get("", response_model=DocumentListResponse)
async def list_documents(collection_id: str = "default"):
    docs = [d for d in documents_registry if d.collection_id == collection_id]
    return DocumentListResponse(documents=docs)


@router.delete("/{document_id}")
async def delete_document(document_id: str):
    global documents_registry
    before = len(documents_registry)
    documents_registry = [d for d in documents_registry if d.id != document_id]
    if len(documents_registry) == before:
        raise HTTPException(status_code=404, detail="Document not found")
    return {"status": "deleted"}
