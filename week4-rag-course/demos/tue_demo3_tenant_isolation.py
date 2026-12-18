"""Tuesday Demo 3: Tenant-isolation and role-based retrieval boundary proof."""

from demos.common import banner, build_seeded_engine, parse_demo_args
from rag_app.models import QueryRequest


def main() -> None:
    args = parse_demo_args("Tuesday Demo 3: Tenant-isolation test")
    banner("Tuesday Demo 3 — Tenant Isolation & Role Access Control", args.variation)

    engine = build_seeded_engine(track="ev")
    question = "What is the South Region fleet partner rebate schedule in USD?"
    caller_tenant = "tenant-ev-south" if args.variation else "tenant-ev-north"

    resp = engine.query(
        QueryRequest(question=question, tenant_id=caller_tenant, user_role="all", track="ev", use_cache=False)
    )
    print(f"Caller Tenant : {caller_tenant}")
    print(f"Question      : {question}")
    print(f"Abstained     : {resp.abstained}")
    print(f"Citations     : {[c.doc_id for c in resp.citations]}")
    print(f"Answer        : {resp.answer}")


if __name__ == "__main__":
    main()
