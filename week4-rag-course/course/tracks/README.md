# Domain Tracks & Source Discipline

Keep **one domain track** and project repository consistent all week:

| Track | Week 4 RAG Study Guide | Week 5 Agentic Study Guide | Starter Data & Docs |
| --- | --- | --- | --- |
| **EV** | `RAG EV-Customer Call Center UseCase (90p)` *(referenced in overview; PDF not bundled here)* | `EV Customer Care Agentic AI 2.0 (86p)` | [ev.md](ev.md) · `data/tracks/ev/` |
| **Recruiting** | `RAG TalentScreen Use Case (90p)` (`WhiteboxHub/project-talentscreen-rag`) | `Talent Management Agentic AI 2.0 (84p, LangGraph)` (`WhiteboxHub/classroom-recruiter-agentic-ai.git`) | [recruiting.md](recruiting.md) · `data/tracks/recruiting/` |
| **Healthcare** | `RAG Healthcare Medicaid Knowledge Assistant 2.0 (79p)` or `RAG Healthcare-Customer CallCenter (81p)` (`WhiteboxHub/classroom-customer-service-rag-phase-1`) | `Healthcare Medicaid Agentic AI 2.0 (119p)` | [healthcare.md](healthcare.md) · `data/tracks/healthcare/` |
| **Enterprise Knowledge (new)** | Milestone skeleton covering Knowledge Bases, Ontologies, Knowledge Graphs, Semantic Layers, Agents, and Enterprise Workflows — healthcare claims and prior authorization. Study guide: to be created from complete details provided by Sampath. | — | [enterprise-knowledge.md](enterprise-knowledge.md) · `data/tracks/enterprise_knowledge/` |

## Source Discipline Rules (from Week 4 Instructor Guide)
- Use the selected track's Week 4 RAG study guide for domain-specific documents, entities, questions, and expected behaviour.
- Safe starter documents and eval sets in `data/tracks/` contain **synthetic data only** (synthetic emails/phones/MRNs/SSNs) for testing PII redaction and tenant isolation safely.
- Never place real customer data, real PHI/PII, or real API keys in any track file or repository commit.
- Do **not** invent missing study-guide specifications where a source PDF is not present (e.g., EV 90p PDF details or Enterprise Knowledge full specification).
