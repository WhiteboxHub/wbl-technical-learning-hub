"""Pytest test suite for GenAI RAG API (LangChain LCEL).
Covers tokenization, chunking, embeddings, retrieval, query rewriting,
metadata filtering, grounded generation, abstention, and structured evaluation.
"""
from unittest.mock import MagicMock, patch
from fastapi.testclient import TestClient
from langchain_core.messages import AIMessage
from langchain_core.runnables import RunnableLambda

from app.main import app
from app import tokenizer
from app.evaluator import EvaluationResult

client = TestClient(app)


def test_health_endpoint():
    res = client.get("/health")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "ok"
    assert "chroma" in data
    assert "openai" in data


def test_tokenize_basic():
    res = client.post("/tokenize", json={"text": "Meridian Solutions provides cloud software."})
    assert res.status_code == 200
    data = res.json()
    assert data["token_count"] > 0
    assert len(data["tokens"]) == data["token_count"]
    assert len(data["words"]) == data["token_count"]
    assert data["truncated"] is False


def test_tokenize_truncation_warning():
    sample_text = "word " * 1000
    tokens = tokenizer.tokenize(sample_text, model="text-embedding-3-small")
    assert tokens["token_count"] > 0
    assert tokens["context_limit"] == 8191


def test_chunking_fixed():
    text = "Sentence one. Sentence two. Sentence three. Sentence four. Sentence five."
    res = client.post("/chunk", json={
        "text": text,
        "strategy": "fixed",
        "chunk_size": 4,
        "chunk_overlap": 1,
    })
    assert res.status_code == 200
    data = res.json()
    assert data["total_chunks"] >= 1
    assert "chunks" in data
    for c in data["chunks"]:
        assert "text" in c
        assert "token_count" in c


def test_chunking_recursive():
    sample_text = """# Policy Document
This is section 1 covering employee benefits and 401k plans.
All full time employees are eligible.

This is section 2 covering paid time off and vacation days.
Accrual is 15 days per year."""
    res = client.post("/chunk", json={
        "text": sample_text,
        "strategy": "recursive",
        "chunk_size": 20,
        "chunk_overlap": 5,
    })
    assert res.status_code == 200
    data = res.json()
    assert data["total_chunks"] >= 1
    assert data["strategy"] == "recursive"


def test_chunking_invalid_strategy():
    res = client.post("/chunk", json={"text": "Hello", "strategy": "invalid_strategy"})
    assert res.status_code == 422


@patch("app.embeddings.get_embeddings_model")
def test_embed_mocked(mock_get_model):
    mock_get_model.return_value.embed_documents.return_value = [[0.1] * 1536]

    res = client.post("/embed", json={"texts": ["How much PTO do I get?"]})
    assert res.status_code == 200
    data = res.json()
    assert data["dimensions"] == 1536
    assert len(data["embeddings"]) == 1
    assert len(data["embeddings"][0]) == 1536


def test_embed_empty_texts():
    res = client.post("/embed", json={"texts": []})
    assert res.status_code == 422


@patch("app.rag.similarity_search")
@patch("app.rag._get_llm")
def test_generate_grounded(mock_get_llm, mock_search):
    mock_search.return_value = [{
        "text": "Meridian provides 15 days of PTO for 0 to 2 years of service.",
        "score": 0.88,
        "document_id": "pto-and-leave-policy",
        "metadata": {"document_id": "pto-and-leave-policy"},
    }]
    mock_get_llm.return_value = RunnableLambda(
        lambda _: AIMessage(content="According to [1], employees with 0-2 years get 15 days of PTO.")
    )

    res = client.post("/generate", json={"query": "How many PTO days for new hires?"})
    assert res.status_code == 200
    data = res.json()
    assert data["abstained"] is False
    assert "pto-and-leave-policy" in data["sources"]
    assert "[1]" in data["answer"]
    assert data["rewritten_query"] is None


@patch("app.rag.similarity_search")
def test_generate_abstention_on_low_score(mock_search):
    mock_search.return_value = [{
        "text": "Irrelevant text about gardening.",
        "score": 0.15,
        "document_id": "general",
        "metadata": {},
    }]

    res = client.post("/generate", json={"query": "What is the capital of Mars?"})
    assert res.status_code == 200
    data = res.json()
    assert data["abstained"] is True
    assert "cannot find information" in data["answer"].lower()
    assert data["sources"] == []


@patch("app.rag.similarity_search")
@patch("app.rag._get_llm")
def test_generate_with_query_rewriting(mock_get_llm, mock_search):
    mock_search.return_value = [{
        "text": "Public Wi-Fi requires an active Meridian WireGuard VPN session.",
        "score": 0.86,
        "document_id": "remote-work-policy",
        "metadata": {"document_id": "remote-work-policy"},
    }]
    mock_get_llm.side_effect = [
        RunnableLambda(lambda _: AIMessage(content="Meridian Solutions coffee shop public Wi-Fi VPN policy")),
        RunnableLambda(lambda _: AIMessage(content="According to [1], you must connect via the Meridian WireGuard VPN.")),
    ]

    res = client.post("/generate", json={
        "query": "coffee shop wifi vpn rules?",
        "rewrite_query": True,
    })
    assert res.status_code == 200
    data = res.json()
    assert data["abstained"] is False
    assert data["rewritten_query"] == "Meridian Solutions coffee shop public Wi-Fi VPN policy"
    mock_search.assert_called_once_with(
        "Meridian Solutions coffee shop public Wi-Fi VPN policy",
        n_results=3,
        filter_meta=None,
    )


@patch("app.rag.similarity_search")
@patch("app.rag._get_llm")
def test_generate_with_metadata_filter(mock_get_llm, mock_search):
    mock_search.return_value = [{
        "text": "Unused PTO carryover is capped at 10 days.",
        "score": 0.84,
        "document_id": "pto-and-leave-policy",
        "metadata": {"document_id": "pto-and-leave-policy"},
    }]
    mock_get_llm.return_value = RunnableLambda(
        lambda _: AIMessage(content="According to [1], PTO carryover is capped at 10 days.")
    )

    doc_filter = {"document_id": "pto-and-leave-policy"}
    res = client.post("/generate", json={
        "query": "How much PTO rolls over?",
        "filter": doc_filter,
    })
    assert res.status_code == 200
    data = res.json()
    assert data["applied_filter"] == doc_filter
    mock_search.assert_called_once_with(
        "How much PTO rolls over?",
        n_results=3,
        filter_meta=doc_filter,
    )


@patch("app.evaluator._get_llm")
def test_evaluate_structured_output(mock_get_llm):
    mock_llm = MagicMock()
    mock_llm.with_structured_output.return_value = RunnableLambda(
        lambda _: EvaluationResult(
            faithfulness=1.0,
            relevance=0.95,
            reasoning="The answer matches the context and directly answers the question.",
        )
    )
    mock_get_llm.return_value = mock_llm

    res = client.post("/evaluate", json={
        "question": "What is the 401(k) match?",
        "answer": "Meridian matches 100% up to 5% of base salary.",
        "contexts": ["Meridian provides a 100% match up to 5% of eligible base salary."],
    })
    assert res.status_code == 200
    data = res.json()
    assert data["faithfulness"] == 1.0
    assert data["relevance"] == 0.95
    assert "matches the context" in data["reasoning"]
