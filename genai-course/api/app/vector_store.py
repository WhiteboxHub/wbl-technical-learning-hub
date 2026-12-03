"""LangChain ChromaDB vector store interface — Module 3 demos."""
import os
from typing import Any
import chromadb
from langchain_chroma import Chroma
from langchain_core.documents import Document
from .embeddings import get_embeddings_model

_client: Any = None
COLLECTION_NAME = "hr_documents"


def get_client() -> Any:
    """Return a cached ChromaDB HTTP client."""
    global _client
    if _client is None:
        host = os.getenv("CHROMA_HOST", "vector-db")
        port = int(os.getenv("CHROMA_PORT", "8000"))
        _client = chromadb.HttpClient(host=host, port=port)
    return _client


def get_collection():
    """Return the raw ChromaDB collection for startup counts and document listing."""
    return get_client().get_or_create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )


def get_vectorstore() -> Chroma:
    """Return a LangChain Chroma vector store bound to the configured embedding model."""
    return Chroma(
        client=get_client(),
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings_model(),
        collection_metadata={"hnsw:space": "cosine"},
    )


def add_chunks(document_id: str, chunks: list[dict], metadata: dict | None = None) -> int:
    """Store chunked text as LangChain Documents in ChromaDB with deterministic IDs."""
    base_meta = metadata or {}
    docs = [
        Document(
            page_content=c["text"],
            metadata={
                **base_meta,
                "document_id": document_id,
                "chunk_index": i,
                "token_count": c["token_count"],
            },
        )
        for i, c in enumerate(chunks)
    ]
    ids = [f"{document_id}__chunk_{i}" for i in range(len(chunks))]
    get_vectorstore().add_documents(documents=docs, ids=ids)
    return len(docs)


def similarity_search(query_text: str, n_results: int = 3,
                      filter_meta: dict | None = None) -> list[dict]:
    """Query ChromaDB via LangChain similarity_search_with_score and return scored dicts."""
    pairs = get_vectorstore().similarity_search_with_score(
        query=query_text,
        k=n_results,
        filter=filter_meta or None,
    )
    out = []
    for doc, dist in pairs:
        # Chroma cosine distance: similarity = 1 - distance
        score = round(1.0 - float(dist), 4)
        meta = dict(doc.metadata or {})
        out.append({
            "text": doc.page_content,
            "score": score,
            "document_id": meta.get("document_id", "unknown"),
            "metadata": meta,
        })
    return out


def delete_document(document_id: str) -> None:
    """Delete all chunks belonging to a document_id."""
    get_collection().delete(where={"document_id": document_id})


def list_documents() -> list[str]:
    """Return a sorted list of distinct document_id values stored in ChromaDB."""
    col = get_collection()
    total = col.count()
    if total == 0:
        return []
    results = col.get(include=["metadatas"], limit=total)
    seen: set[str] = set()
    for meta in results["metadatas"]:
        doc_id = meta.get("document_id")
        if doc_id:
            seen.add(doc_id)
    return sorted(seen)
