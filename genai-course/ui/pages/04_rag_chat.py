import streamlit as st
import os
import httpx

API_URL = os.getenv("API_BASE_URL", "http://api:8000")
DEFAULT_DOCS = [
    "benefits-and-healthcare",
    "employee-handbook",
    "it-security-guidelines",
    "pto-and-leave-policy",
    "remote-work-policy",
]


def _fetch_document_ids() -> list[str]:
    try:
        with httpx.Client(timeout=3.0) as client:
            res = client.get(f"{API_URL}/documents")
            if res.status_code == 200:
                docs = res.json().get("documents", [])
                if docs:
                    return docs
    except Exception:
        pass
    return DEFAULT_DOCS


st.set_page_config(page_title="Module 4: RAG Chat", page_icon="🛡️", layout="wide")
st.title("🛡️ RAG Policy Assistant & Grounding Inspector")
st.caption("Module 4: Stateless LangChain LCEL RAG over Meridian Solutions HR Documents.")

st.sidebar.subheader("RAG Parameters")
n_results = st.sidebar.slider("Number of Chunks to Retrieve:", min_value=1, max_value=5, value=3)
temperature = st.sidebar.slider("Generation Temperature:", min_value=0.0, max_value=1.5, value=0.2, step=0.1)

st.sidebar.markdown("---")
st.sidebar.subheader("Retrieval Controls (Week 3 AM)")
doc_options = ["All Documents"] + _fetch_document_ids()
selected_doc = st.sidebar.selectbox(
    "Filter by Policy Document:",
    doc_options,
    help="Applies a ChromaDB metadata `where` filter so retrieval only searches the selected document.",
)
rewrite_query = st.sidebar.checkbox(
    "Enable Query Rewriting",
    value=False,
    help="Uses a LangChain LCEL step to expand short or vague questions into clearer HR search queries before vector search.",
)

sample_queries = [
    "How many days of PTO do I get after 2 years?",
    "What is the company match on the 401(k) plan?",
    "Can I work remotely from a coffee shop without VPN?",
    "coffee shop wifi vpn rules?",
    "What is the capital of Mars? (Test Abstention)",
]

query_pick = st.selectbox("Sample questions:", sample_queries)
user_query = st.text_input("Or enter your question:", value=query_pick)

if st.button("Ask Assistant (Run RAG)", type="primary"):
    payload = {
        "query": user_query,
        "n_results": n_results,
        "temperature": temperature,
        "rewrite_query": rewrite_query,
    }
    if selected_doc != "All Documents":
        payload["filter"] = {"document_id": selected_doc}

    with st.spinner("Running LangChain RAG pipeline (rewrite -> retrieve -> generate)..."):
        try:
            with httpx.Client(timeout=20.0) as client:
                res = client.post(f"{API_URL}/generate", json=payload)
                if res.status_code == 200:
                    data = res.json()

                    if data["abstained"]:
                        st.warning("⚠️ **Model Abstained** (Confidence below threshold or out-of-domain)")
                    else:
                        st.success("✅ **Grounded Answer Generated**")

                    if data.get("rewritten_query"):
                        st.info(f"**Rewritten Search Query:** `{data['rewritten_query']}`")
                    if data.get("applied_filter"):
                        st.caption(f"Applied metadata filter: `{data['applied_filter']}`")

                    st.markdown("### Generated Answer")
                    st.write(data["answer"])

                    st.markdown("### Cited Sources")
                    if data["sources"]:
                        st.info(f"Sources referenced: {', '.join(data['sources'])}")
                    else:
                        st.caption("No explicit document citations detected.")

                    st.markdown("### Retrieved Chunks Inspection (Context passed to LLM)")
                    for i, chunk in enumerate(data.get("retrieved_chunks", [])):
                        with st.expander(f"Chunk [{i+1}] — Source: {chunk.get('document_id')} | Similarity: {chunk.get('score')}"):
                            st.write(chunk.get("text"))
                else:
                    st.error(f"API Error {res.status_code}: {res.text}")
        except Exception as e:
            st.error(f"Error querying RAG API: {e}")
