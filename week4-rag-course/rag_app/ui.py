"""Self-contained interactive Web UI for Candidates & Instructors (Chatbot + Live Classroom Console)."""


def render_chatbot_console() -> str:
    """Return HTML for the interactive Week 4 RAG Chatbot & Live Classroom Console."""
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Week 4 RAG Chatbot &amp; Live Classroom Console</title>
<style>
  :root {
    --bg: #0b1220; --panel: #131d33; --panel-2: #192642; --border: #2a3c61;
    --text: #e8eefc; --muted: #9db0d4; --accent: #4f8cff; --ok: #22c55e;
    --warn: #f59e0b; --danger: #ef4444; --chip: #1e2f52;
  }
  * { box-sizing: border-box; }
  body { margin: 0; font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif; background: var(--bg); color: var(--text); }
  header { padding: 14px 24px; background: var(--panel); border-bottom: 1px solid var(--border); display: flex; flex-wrap: wrap; gap: 14px; align-items: center; justify-content: space-between; }
  header h1 { margin: 0; font-size: 18px; font-weight: 700; }
  header .sub { font-size: 12px; color: var(--muted); }
  .wrap { display: grid; grid-template-columns: 350px 1fr; gap: 16px; padding: 16px 24px; max-width: 1480px; margin: 0 auto; }
  @media (max-width: 960px) { .wrap { grid-template-columns: 1fr; } }
  .card { background: var(--panel); border: 1px solid var(--border); border-radius: 10px; padding: 14px; margin-bottom: 14px; }
  .card h2 { margin: 0 0 10px; font-size: 14px; text-transform: uppercase; letter-spacing: 0.04em; color: var(--muted); }
  label { display: block; font-size: 12px; color: var(--muted); margin: 8px 0 4px; }
  select, input[type=text], textarea { width: 100%; background: var(--panel-2); color: var(--text); border: 1px solid var(--border); border-radius: 6px; padding: 8px 10px; font-size: 13px; }
  .row { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }
  button { background: var(--accent); color: #fff; border: 0; border-radius: 6px; padding: 8px 12px; font-size: 13px; font-weight: 600; cursor: pointer; }
  button.secondary { background: var(--panel-2); border: 1px solid var(--border); color: var(--text); }
  button.good { background: #15803d; }
  button:disabled { opacity: 0.5; cursor: not-allowed; }
  .chip { background: var(--chip); color: var(--text); border: 1px solid var(--border); border-radius: 999px; padding: 5px 10px; font-size: 12px; cursor: pointer; text-align: left; }
  .chip:hover { border-color: var(--accent); }
  .chat-log { height: 420px; overflow-y: auto; background: #0e1729; border: 1px solid var(--border); border-radius: 8px; padding: 12px; display: flex; flex-direction: column; gap: 12px; }
  .msg { padding: 10px 12px; border-radius: 8px; max-width: 92%; font-size: 13.5px; line-height: 1.45; }
  .msg.user { align-self: flex-end; background: #1d3a6e; border: 1px solid #355ca3; }
  .msg.bot { align-self: flex-start; background: var(--panel-2); border: 1px solid var(--border); width: 100%; }
  .badges { display: flex; gap: 6px; flex-wrap: wrap; margin: 6px 0; }
  .badge { font-size: 11px; padding: 2px 7px; border-radius: 4px; background: #223458; color: var(--muted); font-family: ui-monospace, monospace; }
  .badge.ok { background: rgba(34,197,94,0.16); color: #86efac; }
  .badge.warn { background: rgba(245,158,11,0.18); color: #fcd34d; }
  .badge.danger { background: rgba(239,68,68,0.18); color: #fca5a5; }
  .cite { margin-top: 6px; padding: 6px 8px; border-left: 3px solid var(--accent); background: rgba(79,140,255,0.08); font-size: 12px; }
  .doc-list { max-height: 220px; overflow-y: auto; font-size: 12px; }
  .doc-item { padding: 6px 0; border-bottom: 1px solid rgba(255,255,255,0.06); }
  .waterfall { margin-top: 8px; font-family: ui-monospace, monospace; font-size: 11.5px; background: #0a111f; padding: 8px; border-radius: 6px; }
  .status-bar { font-size: 12px; color: var(--muted); }
  a { color: #7db0ff; }
</style>
</head>
<body>
<header>
  <div>
    <h1>Week 4 RAG Chatbot &amp; Live Classroom Console</h1>
    <div class="sub">Whitebox Learning • AM Clinics + PM Milestones 1–5 • Local FastAPI Reference Stack</div>
  </div>
  <div class="row">
    <span id="healthBadge" class="badge">Connecting...</span>
    <a href="/docs" target="_blank">Swagger API Docs</a>
  </div>
</header>

<div class="wrap">
  <!-- LEFT SIDEBAR: TRACK, PDF UPLOAD, KNOBS, INDEXED DOCS -->
  <aside>
    <div class="card">
      <h2>1. Track &amp; Corpus Loader</h2>
      <label for="trackSelect">Domain Track</label>
      <div class="row">
        <select id="trackSelect">
          <option value="recruiting">Recruiting (TalentScreen + PDFs)</option>
          <option value="healthcare">Healthcare (Call Center + Claims)</option>
          <option value="ev">EV (Battery, Fast Charge, Telemetry)</option>
          <option value="enterprise_knowledge">Enterprise Knowledge (Skeleton)</option>
        </select>
        <button id="loadTrackBtn" onclick="loadTrack()">Load Track</button>
      </div>
      <div id="trackMeta" class="status-bar" style="margin-top:8px;"></div>
    </div>

    <div class="card">
      <h2>2. Upload PDFs / Docs Live</h2>
      <label for="pdfUpload">Add `.pdf`, `.md`, or `.txt` (e.g., Resume PDF, JD, SOP)</label>
      <input id="pdfUpload" type="file" multiple accept=".pdf,.md,.txt" />
      <div class="row" style="margin-top:8px;">
        <select id="uploadRole" style="flex:1;">
          <option value="all">Access Role: all</option>
          <option value="recruiter">Access Role: recruiter</option>
          <option value="billing">Access Role: billing</option>
        </select>
        <button class="secondary" onclick="uploadFiles()">Upload &amp; Ingest</button>
      </div>
      <div id="uploadStatus" class="status-bar" style="margin-top:6px;"></div>
    </div>

    <div class="card">
      <h2>3. Indexed Library (<span id="docCount">0</span> docs)</h2>
      <div id="docList" class="doc-list">Loading...</div>
    </div>

    <div class="card">
      <h2>4. Friday Eval Gate</h2>
      <button class="good" style="width:100%;" onclick="runEvalGate()">Run Track Evaluation Gate</button>
      <pre id="evalOut" style="white-space:pre-wrap;font-size:11.5px;margin:8px 0 0;color:#cbd5e1;"></pre>
    </div>
  </aside>

  <!-- RIGHT MAIN: CHATBOT + CONTROLS + LIVE TRACE -->
  <main>
    <div class="card">
      <h2>Live Pipeline Controls (Instructor Toggle Board)</h2>
      <div class="row">
        <div style="flex:1;min-width:140px;">
          <label for="tenantInput">Tenant ID</label>
          <input id="tenantInput" type="text" value="tenant-rec-alpha" />
        </div>
        <div style="flex:1;min-width:110px;">
          <label for="roleSelect">User Role (RBAC)</label>
          <select id="roleSelect">
            <option value="recruiter">recruiter</option>
            <option value="all">all</option>
            <option value="billing">billing</option>
          </select>
        </div>
        <div style="flex:1;min-width:110px;">
          <label for="modeSelect">Retrieval Mode</label>
          <select id="modeSelect">
            <option value="hybrid">hybrid (BM25+Vec)</option>
            <option value="vector">vector only</option>
            <option value="bm25">bm25 only</option>
          </select>
        </div>
        <div style="flex:1;min-width:95px;">
          <label for="rerankSelect">Rerank</label>
          <select id="rerankSelect">
            <option value="true">on</option>
            <option value="false">off</option>
          </select>
        </div>
        <div style="flex:1;min-width:95px;">
          <label for="cacheSelect">Cache</label>
          <select id="cacheSelect">
            <option value="true">on</option>
            <option value="false">off</option>
          </select>
        </div>
        <div style="flex:1;min-width:110px;">
          <label for="tierSelect">Model Tier</label>
          <select id="tierSelect">
            <option value="standard">standard</option>
            <option value="fast">fast</option>
          </select>
        </div>
      </div>

      <label style="margin-top:10px;">One-Click Classroom Demo Scenarios (Click to Test)</label>
      <div id="scenarioChips" class="row" style="margin-top:4px;"></div>
    </div>

    <div class="card">
      <h2>RAG Chatbot</h2>
      <div id="chatLog" class="chat-log"></div>
      <div class="row" style="margin-top:10px;">
        <input id="questionInput" type="text" style="flex:1;" placeholder="Ask a question across Resumes PDFs, JDs, Rubrics, Policies, SOPs..." onkeydown="if(event.key==='Enter') sendQuery();" />
        <button onclick="sendQuery()">Ask Chatbot</button>
        <button class="secondary" onclick="clearCache()">Clear Cache</button>
      </div>
    </div>
  </main>
</div>

<script>
const trackDefaults = {
  recruiting: { tenant: "tenant-rec-alpha", role: "recruiter" },
  healthcare: { tenant: "tenant-hc-clinicA", role: "billing" },
  ev: { tenant: "tenant-ev-north", role: "all" },
  enterprise_knowledge: { tenant: "tenant-ent-payer", role: "all" }
};

function appendMsg(role, html) {
  const log = document.getElementById("chatLog");
  const div = document.createElement("div");
  div.className = "msg " + role;
  div.innerHTML = html;
  log.appendChild(div);
  log.scrollTop = log.scrollHeight;
}

function escapeHtml(str) {
  return String(str).replace(/[&<>"']/g, s => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[s]));
}

async function refreshStatus() {
  const h = await fetch("/health").then(r => r.json());
  document.getElementById("healthBadge").textContent = `OK • ${h.indexed_chunks} chunks`;
  document.getElementById("healthBadge").className = "badge ok";
  const docs = await fetch("/documents").then(r => r.json());
  document.getElementById("docCount").textContent = docs.length;
  document.getElementById("docList").innerHTML = docs.map(d =>
    `<div class="doc-item"><strong>${escapeHtml(d.title)}</strong><br/>` +
    `<span class="badge">${escapeHtml(d.doc_type)}</span> ` +
    `<span class="badge">${escapeHtml(d.tenant_id)}</span> ` +
    `<span class="badge">role:${escapeHtml(d.access_role)}</span> ` +
    `<span class="badge">${d.chunk_count} chunks</span>` +
    (d.pii_redacted_count > 0 ? ` <span class="badge warn">PII redacted:${d.pii_redacted_count}</span>` : "") +
    `</div>`
  ).join("");
}

async function loadTrackInfo(track) {
  const info = await fetch(`/tracks/${track}/starter-info`).then(r => r.json());
  document.getElementById("trackMeta").textContent = info.summary;
  const chips = document.getElementById("scenarioChips");
  chips.innerHTML = "";
  (info.scenarios || []).forEach(sc => {
    const btn = document.createElement("button");
    btn.className = "chip";
    btn.textContent = sc.label;
    btn.onclick = () => {
      document.getElementById("questionInput").value = sc.question;
      if (sc.tenant_id) document.getElementById("tenantInput").value = sc.tenant_id;
      if (sc.user_role) document.getElementById("roleSelect").value = sc.user_role;
      sendQuery();
    };
    chips.appendChild(btn);
  });
}

async function loadTrack() {
  const track = document.getElementById("trackSelect").value;
  const def = trackDefaults[track] || { tenant: "default", role: "all" };
  document.getElementById("tenantInput").value = def.tenant;
  document.getElementById("roleSelect").value = def.role;
  const res = await fetch(`/ingest/track/${track}`, { method: "POST" }).then(r => r.json());
  await refreshStatus();
  await loadTrackInfo(track);
  appendMsg("bot", `Loaded track <strong>${escapeHtml(track)}</strong>: ${res.documents_ingested} docs, ${res.chunks_indexed} chunks indexed, ${res.pii_redactions} PII item(s) redacted.`);
}

async function uploadFiles() {
  const input = document.getElementById("pdfUpload");
  if (!input.files.length) return;
  const fd = new FormData();
  for (const f of input.files) fd.append("files", f);
  fd.append("track", document.getElementById("trackSelect").value);
  fd.append("tenant_id", document.getElementById("tenantInput").value);
  fd.append("access_role", document.getElementById("uploadRole").value);
  const res = await fetch("/ingest/upload", { method: "POST", body: fd }).then(r => r.json());
  document.getElementById("uploadStatus").textContent =
    `Uploaded ${res.documents_ingested} file(s), indexed ${res.chunks_indexed} chunks, redacted ${res.pii_redactions} PII item(s).`;
  input.value = "";
  await refreshStatus();
}

async function sendQuery() {
  const qEl = document.getElementById("questionInput");
  const question = qEl.value.trim();
  if (!question) return;
  appendMsg("user", escapeHtml(question));
  qEl.value = "";

  const payload = {
    question,
    track: document.getElementById("trackSelect").value,
    tenant_id: document.getElementById("tenantInput").value.trim(),
    user_role: document.getElementById("roleSelect").value,
    mode: document.getElementById("modeSelect").value,
    rerank: document.getElementById("rerankSelect").value === "true",
    use_cache: document.getElementById("cacheSelect").value === "true",
    model_tier: document.getElementById("tierSelect").value
  };
  const res = await fetch("/query", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  }).then(r => r.json());

  const trace = await fetch(`/traces/${res.trace_id}`).then(r => r.json());
  let badges = `<span class="badge">${escapeHtml(res.model_name)}</span> ` +
    `<span class="badge">${res.latency_ms} ms</span> ` +
    `<span class="badge">$${Number(res.cost_usd).toFixed(6)}</span> ` +
    (res.cache_hit ? `<span class="badge ok">CACHE HIT</span> ` : "") +
    (res.abstained ? `<span class="badge warn">ABSTAINED</span> ` : "") +
    (res.blocked ? `<span class="badge danger">BLOCKED (${escapeHtml(res.blocked_reason || "")})</span> ` : "");

  let cites = (res.citations || []).map(c =>
    `<div class="cite"><strong>[${escapeHtml(c.doc_id)}]</strong> ${escapeHtml(c.title)} (score ${c.score})<br/>${escapeHtml(c.excerpt)}</div>`
  ).join("");

  const spanList = trace.ordered_spans || trace.spans || [];
  let wf = spanList.map(s =>
    `${escapeHtml(s.span || s.name || "span")}: ${s.duration_ms}ms [${escapeHtml(s.status)}]`
  ).join(" | ");

  appendMsg("bot",
    `<div>${escapeHtml(res.answer)}</div>` +
    `<div class="badges">${badges}</div>` +
    cites +
    `<details style="margin-top:6px;"><summary style="font-size:12px;cursor:pointer;color:#9db0d4;">Trace Waterfall (${escapeHtml(res.trace_id)} • slowest: ${escapeHtml(trace.slowest_span || "-")})</summary><div class="waterfall">${wf}</div></details>`
  );
}

async function clearCache() {
  const res = await fetch("/cache/clear", { method: "POST" }).then(r => r.json());
  appendMsg("bot", `Cleared ${res.cleared_entries} cached response(s).`);
}

async function runEvalGate() {
  const track = document.getElementById("trackSelect").value;
  const res = await fetch(`/evaluate/${track}`, { method: "POST" }).then(r => r.json());
  document.getElementById("evalOut").textContent = JSON.stringify(res, null, 2);
}

(async () => {
  await loadTrack();
})();
</script>
</body>
</html>
"""
