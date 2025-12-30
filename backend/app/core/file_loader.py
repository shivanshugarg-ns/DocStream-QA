import os
from typing import List
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, TextLoader


def load_file(file_path: str, file_name: str) -> List[Document]:
    ext = os.path.splitext(file_name)[1].lower()
    if ext == ".pdf":
        loader = PyPDFLoader(file_path)
        docs = loader.load()
    elif ext == ".docx":
        loader = Docx2txtLoader(file_path)
        docs = loader.load()
    elif ext in {".txt", ".md"}:
        loader = TextLoader(file_path)
        docs = loader.load()
    else:
        raise ValueError(f"Unsupported file type: {ext}")

    for d in docs:
        d.metadata["source"] = file_name
        d.metadata["file_path"] = file_path
    return docs
