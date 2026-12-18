"""Ingestion pipeline: parse -> PII redact -> chunk -> tokenize -> index with tenant metadata."""

from __future__ import annotations

import io
import math
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from pypdf import PdfReader

from rag_app.config import RagConfig
from rag_app.guardrails import inspect_prompt_injection, redact_pii
from rag_app.models import ChunkRecord, DocumentInput

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "has", "he",
    "in", "is", "it", "its", "of", "on", "or", "that", "the", "to", "was", "were",
    "will", "with", "this", "these", "those", "can", "if", "not", "no", "yes",
}


def tokenize(text: str) -> list[str]:
    """Lowercase alphanumeric tokenizer with light stopword removal."""
    raw = re.findall(r"[a-z0-9]{2,}", text.lower())
    filtered = [tok for tok in raw if tok not in STOPWORDS]
    return filtered or raw


def chunk_text(text: str, chunk_size: int = 320, overlap: int = 60) -> list[str]:
    """Deterministic sliding-window character chunker aligned to word boundaries."""
    normalized = re.sub(r"\s+", " ", text).strip()
    if not normalized:
        return []
    if len(normalized) <= chunk_size:
        return [normalized]

    chunks: list[str] = []
    start = 0
    step = max(chunk_size - overlap, 40)
    while start < len(normalized):
        end = min(start + chunk_size, len(normalized))
        if end < len(normalized):
            space_idx = normalized.rfind(" ", start + step // 2, end)
            if space_idx > start:
                end = space_idx
        piece = normalized[start:end].strip()
        if piece:
            chunks.append(piece)
        if end >= len(normalized):
            break
        start = max(end - overlap, start + 1)
    return chunks


@dataclass
class InMemoryVectorIndex:
    """Stores chunks, token frequencies, and corpus IDF weights for deterministic hybrid search."""

    chunks: list[ChunkRecord] = field(default_factory=list)
    chunk_tokens: dict[str, list[str]] = field(default_factory=dict)
    chunk_tf: dict[str, Counter[str]] = field(default_factory=dict)
    doc_freq: Counter[str] = field(default_factory=Counter)
    avg_doc_len: float = 1.0
    index_version: str = "idx-2026w4-v1"

    def clear(self) -> None:
        self.chunks.clear()
        self.chunk_tokens.clear()
        self.chunk_tf.clear()
        self.doc_freq.clear()
        self.avg_doc_len = 1.0

    def add_chunks(self, new_chunks: list[ChunkRecord]) -> int:
        for ch in new_chunks:
            tokens = tokenize(f"{ch.title} {ch.text}")
            self.chunks.append(ch)
            self.chunk_tokens[ch.chunk_id] = tokens
            tf = Counter(tokens)
            self.chunk_tf[ch.chunk_id] = tf
            for term in tf.keys():
                self.doc_freq[term] += 1
        total_len = sum(len(t) for t in self.chunk_tokens.values())
        self.avg_doc_len = total_len / max(len(self.chunks), 1)
        return len(new_chunks)

    def idf(self, term: str) -> float:
        n = max(len(self.chunks), 1)
        df = self.doc_freq.get(term, 0)
        return math.log((n + 1.0) / (df + 1.0)) + 1.0


def ingest_documents(
    documents: list[DocumentInput],
    index: InMemoryVectorIndex,
    config: RagConfig,
) -> dict[str, object]:
    """Run parse -> PII scan/redact -> chunk -> attach metadata/access -> index."""
    created_chunks: list[ChunkRecord] = []
    redacted_total = 0
    flagged_injections = 0

    for doc in documents:
        body = doc.text
        pii_count = 0
        if config.redact_pii_on_ingest:
            body, pii_count, _ = redact_pii(body)
            redacted_total += pii_count

        pieces = chunk_text(body, chunk_size=config.chunk_size, overlap=config.chunk_overlap)
        for i, piece in enumerate(pieces):
            inj = inspect_prompt_injection(piece)
            if not inj.allowed:
                flagged_injections += 1
            created_chunks.append(
                ChunkRecord(
                    chunk_id=f"{doc.doc_id}#c{i}",
                    doc_id=doc.doc_id,
                    title=doc.title,
                    text=piece,
                    tenant_id=doc.tenant_id,
                    track=doc.track,
                    access_role=doc.access_role,
                    chunk_index=i,
                    pii_redacted_count=pii_count if i == 0 else 0,
                    injection_flagged=not inj.allowed,
                    metadata={**doc.metadata, "source_uri": doc.source_uri},
                )
            )

    index.index_version = config.index_version
    added = index.add_chunks(created_chunks)
    return {
        "documents_ingested": len(documents),
        "chunks_indexed": added,
        "total_index_chunks": len(index.chunks),
        "pii_redactions": redacted_total,
        "injection_flagged_chunks": flagged_injections,
        "index_version": index.index_version,
    }


def extract_text_from_pdf_bytes(raw_bytes: bytes) -> tuple[str, int]:
    """Extract readable text and page count from raw PDF bytes using pypdf."""
    reader = PdfReader(io.BytesIO(raw_bytes))
    pages: list[str] = []
    for page in reader.pages:
        extracted = (page.extract_text() or "").strip()
        if extracted:
            pages.append(extracted)
    return "\n\n".join(pages), len(reader.pages)


def infer_doc_type(filename: str) -> str:
    """Infer structured document family from filename for metadata filtering."""
    low = filename.lower()
    if "resume" in low or "cv" in low:
        return "resume"
    if "jd" in low or "job_desc" in low or "job-desc" in low:
        return "job_description"
    if "interview" in low or "rubric" in low:
        return "interview_guideline"
    if "policy" in low or "policies" in low:
        return "hiring_policy"
    if "sop" in low:
        return "recruitment_sop"
    if "internal" in low or "kb" in low or "level" in low:
        return "internal_knowledge"
    return "knowledge_doc"


def parse_file_to_document(
    *,
    filename: str,
    raw_bytes: bytes,
    tenant_id: str,
    track: str,
    access_role: str = "all",
    doc_type: str | None = None,
    source_uri: str | None = None,
) -> DocumentInput:
    """Parse an uploaded or local .pdf/.md/.txt file into a DocumentInput record."""
    suffix = Path(filename).suffix.lower()
    stem = Path(filename).stem
    inferred_type = doc_type or infer_doc_type(filename)
    page_count = 1

    if suffix == ".pdf":
        text, page_count = extract_text_from_pdf_bytes(raw_bytes)
    elif suffix in {".md", ".txt", ".csv"}:
        text = raw_bytes.decode("utf-8", errors="replace")
    else:
        raise ValueError(f"Unsupported file format '{suffix}'. Supported: .pdf, .md, .txt")

    if not text.strip():
        raise ValueError(f"No extractable text found in '{filename}'.")

    title = stem.replace("_", " ").replace("-", " ").title()
    return DocumentInput(
        doc_id=f"file-{re.sub(r'[^a-z0-9]+', '-', stem.lower()).strip('-')}",
        title=title,
        text=text,
        tenant_id=tenant_id,
        track=track,
        access_role=access_role,
        source_uri=source_uri or f"upload://{track}/{filename}",
        metadata={
            "doc_type": inferred_type,
            "source_file": filename,
            "file_format": suffix.lstrip("."),
            "page_count": page_count,
        },
    )


DEFAULT_TRACK_TENANT = {
    "ev": "tenant-ev-north",
    "recruiting": "tenant-rec-alpha",
    "healthcare": "tenant-hc-clinicA",
    "enterprise_knowledge": "tenant-ent-payer",
}


def load_folder_documents(folder: Path, track: str) -> list[DocumentInput]:
    """Load all .pdf, .md, and .txt files in a track's docs/ folder as DocumentInput objects."""
    if not folder.exists():
        return []
    default_tenant = DEFAULT_TRACK_TENANT.get(track, "default")
    docs: list[DocumentInput] = []
    for path in sorted(folder.iterdir()):
        if not path.is_file() or path.suffix.lower() not in {".pdf", ".md", ".txt"}:
            continue
        inferred_type = infer_doc_type(path.name)
        role = "recruiter" if (track == "recruiting" and inferred_type == "hiring_policy") else "all"
        docs.append(
            parse_file_to_document(
                filename=path.name,
                raw_bytes=path.read_bytes(),
                tenant_id=default_tenant,
                track=track,
                access_role=role,
                doc_type=inferred_type,
                source_uri=f"file://{path.name}",
            )
        )
    return docs
