"""Embedding generation using LangChain OpenAIEmbeddings — Module 3 demos."""
import math
import os
from langchain_openai import OpenAIEmbeddings


def get_embeddings_model() -> OpenAIEmbeddings:
    """Build an OpenAIEmbeddings client configured from environment variables."""
    model = os.getenv("EMBED_MODEL", "text-embedding-3-small")
    return OpenAIEmbeddings(
        model=model,
        api_key=os.getenv("OPENAI_API_KEY"),
    )


def embed(texts: list[str]) -> list[list[float]]:
    """Embed a list of text strings into dense float vectors."""
    return get_embeddings_model().embed_documents(texts)


def cosine_similarity(a: list[float], b: list[float]) -> float:
    """Compute cosine similarity between two equal-length vectors."""
    dot = sum(x * y for x, y in zip(a, b))
    mag_a = math.sqrt(sum(x ** 2 for x in a))
    mag_b = math.sqrt(sum(x ** 2 for x in b))
    if mag_a == 0 or mag_b == 0:
        return 0.0
    return dot / (mag_a * mag_b)
