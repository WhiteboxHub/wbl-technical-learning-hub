"""Async helpers and background task handlers."""

import asyncio
from datetime import datetime, timezone

# In-memory audit trail for observing background task execution in development/tests
audit_events: list[dict[str, str]] = []


async def fetch_external_academic_summary(department: str | None = None) -> dict[str, object]:
    """Simulate two concurrent async I/O calls (e.g., scholarship + accreditation services)."""

    async def check_scholarship_feed() -> dict[str, object]:
        await asyncio.sleep(0.05)
        return {"scholarship_window": "open", "department_filter": department or "all"}

    async def check_registrar_status() -> dict[str, object]:
        await asyncio.sleep(0.05)
        return {"registrar_sync": "healthy", "term": "Fall 2026"}

    scholarship, registrar = await asyncio.gather(
        check_scholarship_feed(),
        check_registrar_status(),
    )
    return {
        "scholarship": scholarship,
        "registrar": registrar,
    }


def record_student_audit_event(action: str, student_code: str, email: str) -> None:
    """Background task simulating welcome email dispatch and audit logging."""
    audit_events.append(
        {
            "action": action,
            "student_code": student_code,
            "email": email,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
    )
    if len(audit_events) > 100:
        del audit_events[0]
