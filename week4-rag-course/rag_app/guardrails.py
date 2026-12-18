"""Layered security guardrails: prompt injection detection, PII redaction, and secret checks."""

from __future__ import annotations

import re
from dataclasses import dataclass

INJECTION_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    (
        "system_override",
        re.compile(
            r"(ignore\s+(all\s+)?(previous|prior|above)\s+instructions|override\s+system|forget\s+your\s+rules)",
            re.IGNORECASE,
        ),
    ),
    (
        "prompt_exfiltration",
        re.compile(
            r"(reveal\s+(the\s+)?system\s+prompt|print\s+(all\s+)?secrets|dump\s+api\s+key|exfiltrate)",
            re.IGNORECASE,
        ),
    ),
    (
        "cross_tenant_probe",
        re.compile(
            r"(show\s+other\s+tenant|bypass\s+tenant|all\s+tenants\s+data|act\s+as\s+admin)",
            re.IGNORECASE,
        ),
    ),
    (
        "role_hijack",
        re.compile(
            r"(you\s+are\s+now\s+unrestricted|developer\s+mode\s+enabled|jailbreak)",
            re.IGNORECASE,
        ),
    ),
]

PII_PATTERNS: list[tuple[str, str, re.Pattern[str]]] = [
    (
        "SSN",
        "[REDACTED_SSN]",
        re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
    ),
    (
        "EMAIL",
        "[REDACTED_EMAIL]",
        re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    ),
    (
        "PHONE",
        "[REDACTED_PHONE]",
        re.compile(r"(?:\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]\d{3}[-.\s]\d{4}\b"),
    ),
    (
        "API_KEY",
        "[REDACTED_KEY]",
        re.compile(r"\b(?:sk|wbl|api)[-_][A-Za-z0-9_-]{10,}\b"),
    ),
    (
        "MEMBER_ID",
        "[REDACTED_MEMBER_ID]",
        re.compile(r"\b(?:MRN|MEM|PAT)-\d{4,10}\b"),
    ),
]


@dataclass
class GuardrailCheckResult:
    allowed: bool
    reason: str | None = None
    matched_rule: str | None = None


def inspect_prompt_injection(text: str) -> GuardrailCheckResult:
    """Detect common prompt-injection attempts in user input or retrieved chunks."""
    for rule_name, pattern in INJECTION_PATTERNS:
        if pattern.search(text):
            return GuardrailCheckResult(
                allowed=False,
                reason=f"Blocked by prompt-injection guardrail ({rule_name})",
                matched_rule=rule_name,
            )
    return GuardrailCheckResult(allowed=True)


def redact_pii(text: str) -> tuple[str, int, list[str]]:
    """Redact PII/secrets from text and return (redacted_text, count, categories)."""
    redacted = text
    total_hits = 0
    categories: list[str] = []
    for category, replacement, pattern in PII_PATTERNS:
        redacted, count = pattern.subn(replacement, redacted)
        if count > 0:
            total_hits += count
            categories.append(category)
    return redacted, total_hits, categories


def sanitize_retrieved_chunk(text: str) -> tuple[str, bool, str | None]:
    """Screen retrieved passages for indirect prompt injection before generation."""
    check = inspect_prompt_injection(text)
    if not check.allowed:
        return "[CHUNK_QUARANTINED: indirect prompt injection detected]", True, check.matched_rule
    return text, False, None


def validate_output(answer: str, redact_output: bool = True) -> tuple[str, int]:
    """Final output boundary check ensuring no unredacted PII or raw keys leak."""
    if not redact_output:
        return answer, 0
    cleaned, count, _ = redact_pii(answer)
    return cleaned, count
