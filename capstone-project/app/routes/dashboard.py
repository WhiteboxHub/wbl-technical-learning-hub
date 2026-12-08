"""
Live Visual Dashboard UI for Opening Night Demo.
Provides a clean, card-based web view of telemetry, menu, health probes, and orders.
"""
from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter(tags=["Dashboard UI"])

DASHBOARD_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Bistro Opening Night — Live Dashboard</title>
  <style>
    :root {
      --bg: #0f172a;
      --card: #1e293b;
      --border: #334155;
      --text: #f8fafc;
      --muted: #94a3b8;
      --accent: #38bdf8;
      --green: #22c55e;
      --amber: #f59e0b;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      padding: 24px;
      line-height: 1.5;
    }
    .container { max-width: 1120px; margin: 0 auto; }
    header {
      display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center;
      gap: 16px; margin-bottom: 24px; padding-bottom: 16px; border-bottom: 1px solid var(--border);
    }
    h1 { font-size: 1.5rem; font-weight: 700; }
    .subtitle { color: var(--muted); font-size: 0.9rem; }
    .badges { display: flex; gap: 10px; flex-wrap: wrap; align-items: center; }
    .badge {
      padding: 6px 12px; border-radius: 999px; font-size: 0.8rem; font-weight: 600;
      background: rgba(34, 197, 94, 0.15); color: var(--green); border: 1px solid rgba(34, 197, 94, 0.4);
    }
    .badge.warn { background: rgba(245, 158, 11, 0.15); color: var(--amber); border-color: rgba(245, 158, 11, 0.4); }
    .btn {
      background: var(--accent); color: #0f172a; border: none; padding: 8px 14px;
      border-radius: 8px; font-weight: 600; cursor: pointer; font-size: 0.85rem;
    }
    .btn:hover { opacity: 0.9; }
    .btn-sm { padding: 4px 10px; font-size: 0.75rem; border-radius: 6px; }
    .btn-outline { background: transparent; color: var(--accent); border: 1px solid var(--accent); }
    .grid {
      display: grid; grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
      gap: 14px; margin-bottom: 24px;
    }
    .stat-card {
      background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 16px;
    }
    .stat-label { color: var(--muted); font-size: 0.78rem; text-transform: uppercase; letter-spacing: 0.04em; }
    .stat-value { font-size: 1.6rem; font-weight: 700; margin-top: 6px; color: var(--text); }
    .panels { display: grid; grid-template-columns: 1fr 1.5fr; gap: 20px; }
    @media (max-width: 860px) { .panels { grid-template-columns: 1fr; } }
    .panel {
      background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 20px;
    }
    .panel h2 { font-size: 1.05rem; margin-bottom: 14px; color: var(--accent); }
    label { display: block; font-size: 0.82rem; color: var(--muted); margin-bottom: 4px; margin-top: 10px; }
    input, select {
      width: 100%; padding: 8px 10px; border-radius: 8px; border: 1px solid var(--border);
      background: var(--bg); color: var(--text); font-size: 0.9rem;
    }
    table { width: 100%; border-collapse: collapse; font-size: 0.86rem; }
    th, td { text-align: left; padding: 10px 8px; border-bottom: 1px solid var(--border); }
    th { color: var(--muted); font-weight: 600; font-size: 0.78rem; text-transform: uppercase; }
    .status-pill {
      display: inline-block; padding: 2px 8px; border-radius: 999px; font-size: 0.74rem; font-weight: 600;
      background: rgba(56, 189, 248, 0.15); color: var(--accent);
    }
    .status-SERVED { background: rgba(34, 197, 94, 0.15); color: var(--green); }
    .status-PREPARING { background: rgba(245, 158, 11, 0.15); color: var(--amber); }
    .links { margin-top: 18px; font-size: 0.82rem; color: var(--muted); }
    .links a { color: var(--accent); text-decoration: none; margin-right: 14px; }
    .msg { margin-top: 10px; font-size: 0.84rem; color: var(--green); }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <div>
        <h1>Bistro Opening Night — Live Dashboard</h1>
        <div class="subtitle" id="envInfo">Loading environment...</div>
      </div>
      <div class="badges">
        <span class="badge" id="liveBadge">Liveness: Checking...</span>
        <span class="badge" id="readyBadge">Readiness: Checking...</span>
        <button class="btn" onclick="refreshAll()">Refresh</button>
      </div>
    </header>

    <div class="grid">
      <div class="stat-card"><div class="stat-label">Total Orders</div><div class="stat-value" id="totalOrders">0</div></div>
      <div class="stat-card"><div class="stat-label">Pending / Active</div><div class="stat-value" id="pendingOrders">0</div></div>
      <div class="stat-card"><div class="stat-label">Orders Served</div><div class="stat-value" id="servedOrders">0</div></div>
      <div class="stat-card"><div class="stat-label">Total Revenue</div><div class="stat-value" id="totalRevenue">$0.00</div></div>
      <div class="stat-card"><div class="stat-label">Active Tables</div><div class="stat-value" id="activeTables">0</div></div>
      <div class="stat-card"><div class="stat-label">Story Anchor</div><div class="stat-value" style="font-size:1.1rem" id="storyAnchor">-</div></div>
    </div>

    <div class="panels">
      <div class="panel">
        <h2>Place Live Guest Order</h2>
        <form onsubmit="submitOrder(event)">
          <label>Guest Name</label>
          <input type="text" id="guestName" value="Guest in Room" required minlength="2" />
          <label>Table Number (1-100)</label>
          <input type="number" id="tableNum" value="1" min="1" max="100" required />
          <label>Menu Item</label>
          <select id="menuSelect"></select>
          <label>Quantity</label>
          <input type="number" id="qty" value="1" min="1" max="50" required />
          <label>Special Instructions (Optional)</label>
          <input type="text" id="notes" placeholder="e.g. No onions" />
          <button class="btn" type="submit" style="margin-top:14px;width:100%;">Place Order</button>
          <div class="msg" id="orderMsg"></div>
        </form>
        <div class="links">
          API Endpoints:
          <a href="/docs" target="_blank">/docs</a>
          <a href="/api/v1/stats" target="_blank">/api/v1/stats</a>
          <a href="/api/v1/orders" target="_blank">/api/v1/orders</a>
          <a href="/healthz" target="_blank">/healthz</a>
        </div>
      </div>

      <div class="panel">
        <h2>Live Kitchen Order Queue</h2>
        <div style="overflow-x:auto;">
          <table>
            <thead>
              <tr>
                <th>Order ID</th>
                <th>Table</th>
                <th>Guest</th>
                <th>Total</th>
                <th>Status</th>
                <th>Action</th>
              </tr>
            </thead>
            <tbody id="ordersBody">
              <tr><td colspan="6" style="color:var(--muted);">No orders placed yet.</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>

  <script>
    async function loadHealth() {
      const [live, ready] = await Promise.all([
        fetch('/healthz/live').then(r => r.json()).catch(() => ({status: 'down'})),
        fetch('/healthz/ready').then(r => r.json()).catch(() => ({status: 'not_ready'}))
      ]);
      const lb = document.getElementById('liveBadge');
      const rb = document.getElementById('readyBadge');
      lb.textContent = 'Liveness: ' + (live.status || 'unknown');
      lb.className = 'badge' + (live.status === 'alive' ? '' : ' warn');
      rb.textContent = 'Readiness: ' + (ready.status || 'unknown');
      rb.className = 'badge' + (ready.status === 'ready' ? '' : ' warn');
    }

    async function loadMenu() {
      const items = await fetch('/api/v1/menu').then(r => r.json());
      const sel = document.getElementById('menuSelect');
      if (!sel.options.length) {
        items.forEach(i => {
          const opt = document.createElement('option');
          opt.value = i.id;
          opt.textContent = `${i.name} ($${i.price.toFixed(2)})`;
          sel.appendChild(opt);
        });
      }
    }

    async function loadStatsAndOrders() {
      const [stats, orders] = await Promise.all([
        fetch('/api/v1/stats').then(r => r.json()),
        fetch('/api/v1/orders').then(r => r.json())
      ]);
      document.getElementById('totalOrders').textContent = stats.total_orders_received;
      document.getElementById('pendingOrders').textContent = stats.pending_orders;
      document.getElementById('servedOrders').textContent = stats.orders_served;
      document.getElementById('totalRevenue').textContent = '$' + stats.total_revenue.toFixed(2);
      document.getElementById('activeTables').textContent = stats.active_tables;
      document.getElementById('storyAnchor').textContent = stats.story_anchor;
      document.getElementById('envInfo').textContent = `Environment: ${stats.environment} | Auto-refreshing every 5s`;

      const tbody = document.getElementById('ordersBody');
      if (!orders.length) {
        tbody.innerHTML = '<tr><td colspan="6" style="color:var(--muted);">No orders placed yet.</td></tr>';
        return;
      }
      tbody.innerHTML = orders.slice().reverse().map(o => `
        <tr>
          <td><code>${o.order_id}</code></td>
          <td>#${o.table_number}</td>
          <td>${o.customer_name}</td>
          <td>$${o.total_amount.toFixed(2)}</td>
          <td><span class="status-pill status-${o.status}">${o.status}</span></td>
          <td>
            ${o.status !== 'SERVED' ? `<button class="btn btn-sm btn-outline" onclick="markServed('${o.order_id}')">Mark Served</button>` : 'Done'}
          </td>
        </tr>
      `).join('');
    }

    async function submitOrder(e) {
      e.preventDefault();
      const payload = {
        customer_name: document.getElementById('guestName').value,
        table_number: parseInt(document.getElementById('tableNum').value, 10),
        items: [{
          item_id: document.getElementById('menuSelect').value,
          quantity: parseInt(document.getElementById('qty').value, 10),
          special_instructions: document.getElementById('notes').value || null
        }]
      };
      const res = await fetch('/api/v1/orders', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(payload)
      });
      const data = await res.json();
      document.getElementById('orderMsg').textContent = res.ok
        ? `Order ${data.order_id} placed ($${data.total_amount.toFixed(2)})`
        : `Error: ${data.detail || 'Could not place order'}`;
      await loadStatsAndOrders();
    }

    async function markServed(orderId) {
      await fetch(`/api/v1/orders/${orderId}/status`, {
        method: 'PATCH',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({status: 'SERVED'})
      });
      await loadStatsAndOrders();
    }

    async function refreshAll() {
      await Promise.all([loadHealth(), loadMenu(), loadStatsAndOrders()]);
    }

    refreshAll();
    setInterval(refreshAll, 5000);
  </script>
</body>
</html>
"""


@router.get("/dashboard", response_class=HTMLResponse)
def get_dashboard():
    """Serves a clean, visual live dashboard for Opening Night."""
    return HTMLResponse(content=DASHBOARD_HTML)
