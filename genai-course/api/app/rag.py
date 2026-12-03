"""Stateless LangChain LCEL RAG pipeline — Module 4 demos.

Pipeline:
  1. (Optional) Rewrite query via LCEL for clearer HR policy retrieval
  2. Retrieve top-n chunks from ChromaDB (with optional metadata filter)
  3. Abstain if no chunk exceeds the similarity threshold
  4. Format numbered context blocks [1], [2], [3]
  5. Generate grounded answer via LCEL (ChatPromptTemplate | ChatOpenAI | StrOutputParser)
  6. Extract cited sources and return structured result
"""
import os
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from .vector_store import similarity_search

ABSTENTION_THRESHOLD = 0.30  # scores below this -> abstain
ABSTENTION_MSG = (
    "I cannot find information about this topic in the Meridian Solutions HR documents. "
    "Please contact HR directly at hr@meridian.com."
)

REWRITE_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        "You rewrite user questions into clear, concise search queries for retrieving "
        "Meridian Solutions HR policy documents (PTO, healthcare benefits, remote work, "
        "IT security, employee handbook). Expand abbreviations or vague phrasing without "
        "adding new facts or answering the question. Return ONLY the rewritten query text.",
    ),
    ("human", "{query}"),
])

RAG_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an HR policy assistant for Meridian Solutions. "
        "Answer the employee's question using ONLY the context blocks provided below. "
        "Cite your sources by their block number, e.g. [1], [2]. "
        "If the context does not contain enough information, say so explicitly — "
        "do NOT make up information.\n\n"
        "CONTEXT:\n{context}",
    ),
    ("human", "{query}"),
])


def _get_llm(temperature: float = 0.2) -> ChatOpenAI:
    """Create a ChatOpenAI instance configured from environment variables."""
    model = os.getenv("LLM_MODEL", "gpt-4o-mini")
    return ChatOpenAI(
        model=model,
        temperature=temperature,
        api_key=os.getenv("OPENAI_API_KEY"),
    )


def rewrite_search_query(query: str) -> str:
    """Rewrite a short or vague query into a retrieval-optimized search query via LCEL."""
    chain = REWRITE_PROMPT | _get_llm(temperature=0.0) | StrOutputParser()
    rewritten = chain.invoke({"query": query}).strip()
    return rewritten or query


def _format_context(results: list[dict]) -> str:
    """Format retrieved chunks as numbered context blocks for citation prompts."""
    return "\n\n".join(
        f"[{i + 1}] (source: {r['document_id']}, score: {r['score']})\n{r['text']}"
        for i, r in enumerate(results)
    )


def retrieve_and_generate(
    query: str,
    n_results: int = 3,
    temperature: float = 0.2,
    filter_meta: dict | None = None,
    rewrite_query: bool = False,
) -> dict:
    """Run stateless RAG: optional query rewrite, filtered retrieval, abstention, LCEL generation."""
    abstention_disabled = os.getenv("ABSTENTION_DISABLED", "0") == "1"

    # 1. Optional query rewriting
    search_query = rewrite_search_query(query) if rewrite_query else query

    # 2. Retrieve scored chunks (with optional metadata filter)
    results = similarity_search(search_query, n_results=n_results, filter_meta=filter_meta)

    # 3. Abstention check
    top_score = results[0]["score"] if results else 0.0
    if not abstention_disabled and top_score < ABSTENTION_THRESHOLD:
        return {
            "answer": ABSTENTION_MSG,
            "sources": [],
            "retrieved_chunks": results,
            "abstained": True,
            "top_score": top_score,
            "rewritten_query": search_query if rewrite_query else None,
            "applied_filter": filter_meta,
        }

    # 4. Build context and invoke LCEL generation chain
    temp_override = os.getenv("TEMPERATURE_OVERRIDE", "")
    effective_temp = float(temp_override) if temp_override else temperature

    context_blocks = _format_context(results)
    rag_chain = RAG_PROMPT | _get_llm(temperature=effective_temp) | StrOutputParser()
    answer = rag_chain.invoke({"context": context_blocks, "query": query})

    # 5. Extract cited sources in order of appearance
    sources = [
        r["document_id"]
        for i, r in enumerate(results)
        if f"[{i + 1}]" in answer
    ]

    return {
        "answer": answer,
        "sources": list(dict.fromkeys(sources)),
        "retrieved_chunks": results,
        "abstained": False,
        "top_score": top_score,
        "rewritten_query": search_query if rewrite_query else None,
        "applied_filter": filter_meta,
    }
