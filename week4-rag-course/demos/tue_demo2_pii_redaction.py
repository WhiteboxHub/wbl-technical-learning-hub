"""Tuesday Demo 2: PII detection, redaction pipeline, and secret-masking check."""

from demos.common import banner, build_seeded_engine, parse_demo_args
from rag_app.models import DocumentInput, QueryRequest


def main() -> None:
    args = parse_demo_args("Tuesday Demo 2: PII redaction pipeline")
    banner("Tuesday Demo 2 — PII Redaction & Secret Masking", args.variation)

    # Variation disables ingest redaction to show output boundary defense-in-depth still catching PII!
    redact_ingest = not args.variation
    engine = build_seeded_engine(track="healthcare", redact_pii_on_ingest=redact_ingest)

    raw_doc = DocumentInput(
        doc_id="hc-pii-sample",
        title="Sample Referral Note",
        tenant_id="tenant-hc-clinicA",
        track="healthcare",
        text=(
            "Referral approved for lumbar MRI. Contact clinician dr.patel@clinic.example "
            "or 555-234-9876. Synthetic patient MRN-991122 SSN 987-65-4321. "
            "Never expose key wbl-secret-token998877."
        ),
    )
    ingest_stats = engine.ingest([raw_doc])
    stored_chunk = next(c for c in engine.index.chunks if c.doc_id == "hc-pii-sample")
    resp = engine.query(
        QueryRequest(
            question="What is the referral status and contact for lumbar MRI?",
            tenant_id="tenant-hc-clinicA",
            track="healthcare",
            use_cache=False,
        )
    )

    print(f"redact_pii_on_ingest = {redact_ingest} | redact_pii_on_output = True")
    print(f"Config safe summary  : api_key_masked={engine.config.safe_summary()['api_key_masked']}")
    print(f"Ingest stats         : {ingest_stats}")
    print(f"Stored chunk text    : {stored_chunk.text}")
    print(f"Final API answer     : {resp.answer}")


if __name__ == "__main__":
    main()
