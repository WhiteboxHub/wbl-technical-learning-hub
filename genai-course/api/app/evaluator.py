"""LLM-as-judge evaluator using LangChain structured outputs — Module 5 demos."""
import os
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field


class EvaluationResult(BaseModel):
    """Structured rubric output returned by the LLM judge."""

    faithfulness: float = Field(
        ge=0.0,
        le=1.0,
        description="1.0 = fully grounded in provided context, 0.0 = fabricated or contradicts context.",
    )
    relevance: float = Field(
        ge=0.0,
        le=1.0,
        description="1.0 = directly and completely answers the question, 0.0 = off-topic or empty.",
    )
    reasoning: str = Field(
        description="One-sentence explanation justifying the scores.",
    )


JUDGE_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an impartial evaluator of RAG (Retrieval-Augmented Generation) answers. "
        "Given a question, an answer, and the retrieved context passages, score the answer on:\n"
        "- faithfulness (0.0-1.0): Is every claim in the answer supported by the provided context?\n"
        "- relevance (0.0-1.0): Does the answer actually address the question?\n"
        "Provide a concise one-sentence reasoning.",
    ),
    (
        "human",
        "QUESTION: {question}\n\nANSWER: {answer}\n\nCONTEXT:\n{context}",
    ),
])


def _get_llm() -> ChatOpenAI:
    """Create a deterministic ChatOpenAI client for structured evaluation."""
    model = os.getenv("LLM_MODEL", "gpt-4o-mini")
    return ChatOpenAI(
        model=model,
        temperature=0.0,
        api_key=os.getenv("OPENAI_API_KEY"),
    )


def evaluate(question: str, answer: str, contexts: list[str]) -> dict:
    """Evaluate faithfulness and relevance via an LCEL structured-output judge chain."""
    context_text = "\n\n".join(f"[{i + 1}] {c}" for i, c in enumerate(contexts))
    structured_llm = _get_llm().with_structured_output(EvaluationResult)
    chain = JUDGE_PROMPT | structured_llm
    result: EvaluationResult = chain.invoke({
        "question": question,
        "answer": answer,
        "context": context_text,
    })
    return {
        "faithfulness": float(result.faithfulness),
        "relevance": float(result.relevance),
        "reasoning": result.reasoning,
    }
