#!/usr/bin/env python3
"""
OpenRouter Free Models Browser - Premium Edition
Tema: Pink / Cyan / Dark Premium
"""

import http.server
import json
import urllib.request
import urllib.error
import os
import ssl

OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY", "")
PORT = 8080

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>OpenRouter Free Models</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600&display=swap');

  :root {
    --bg-primary: #0a0a0f;
    --bg-secondary: #0f0f1a;
    --bg-card: #12121f;
    --bg-card-hover: #1a1a2e;
    --border: #1e1e35;
    --border-glow: #ff2d78;
    --pink: #ff2d78;
    --pink-light: #ff5ca0;
    --pink-dim: #ff2d7820;
    --cyan: #00e5ff;
    --cyan-light: #33ffff;
    --cyan-dim: #00e5ff20;
    --purple: #b44dff;
    --purple-dim: #b44dff20;
    --text-primary: #f0f0ff;
    --text-secondary: #8888aa;
    --text-muted: #555577;
    --gradient-pink: linear-gradient(135deg, #ff2d78, #ff5ca0);
    --gradient-cyan: linear-gradient(135deg, #00e5ff, #33ffff);
    --gradient-mix: linear-gradient(135deg, #ff2d78, #b44dff, #00e5ff);
    --gradient-card: linear-gradient(145deg, #12121f 0%, #0f0f1a 100%);
    --shadow-pink: 0 0 30px #ff2d7830;
    --shadow-cyan: 0 0 30px #00e5ff30;
    --shadow-card: 0 4px 24px #00000060;
    --radius: 16px;
    --radius-sm: 10px;
    --radius-xs: 6px;
  }

  * { margin: 0; padding: 0; box-sizing: border-box; }

  body {
    font-family: 'Inter', -apple-system, sans-serif;
    background: var(--bg-primary);
    color: var(--text-primary);
    min-height: 100vh;
    overflow-x: hidden;
  }

  /* Animated background */
  body::before {
    content: '';
    position: fixed;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background:
      radial-gradient(ellipse at 20% 50%, #ff2d7808 0%, transparent 50%),
      radial-gradient(ellipse at 80% 20%, #00e5ff06 0%, transparent 50%),
      radial-gradient(ellipse at 50% 80%, #b44dff05 0%, transparent 50%);
    animation: bgFloat 20s ease-in-out infinite;
    z-index: 0;
    pointer-events: none;
  }

  @keyframes bgFloat {
    0%, 100% { transform: translate(0, 0) rotate(0deg); }
    33% { transform: translate(2%, -2%) rotate(1deg); }
    66% { transform: translate(-1%, 1%) rotate(-0.5deg); }
  }

  /* ===== BANNER ===== */
  .banner {
    position: relative;
    z-index: 1;
    text-align: center;
    padding: 60px 20px 40px;
    overflow: hidden;
  }

  .banner::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    background:
      radial-gradient(ellipse at 30% 50%, #ff2d7815 0%, transparent 60%),
      radial-gradient(ellipse at 70% 50%, #00e5ff10 0%, transparent 60%);
    z-index: -1;
  }

  .banner-inner {
    max-width: 900px;
    margin: 0 auto;
    position: relative;
  }

  .banner-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 6px 18px;
    border-radius: 100px;
    background: linear-gradient(135deg, #ff2d7818, #00e5ff12);
    border: 1px solid #ff2d7830;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: var(--pink-light);
    margin-bottom: 24px;
    backdrop-filter: blur(10px);
  }

  .banner-badge .dot {
    width: 6px; height: 6px;
    border-radius: 50%;
    background: var(--cyan);
    box-shadow: 0 0 8px var(--cyan);
    animation: pulse 2s ease-in-out infinite;
  }

  @keyframes pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.5; transform: scale(1.5); }
  }

  .banner-logo {
    font-size: 72px;
    font-weight: 900;
    letter-spacing: -3px;
    line-height: 1;
    margin-bottom: 8px;
    background: var(--gradient-mix);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    position: relative;
    display: inline-block;
  }

  .banner-logo::after {
    content: 'OPENROUTER';
    position: absolute;
    top: 0; left: 0;
    background: var(--gradient-mix);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    filter: blur(30px);
    opacity: 0.4;
    z-index: -1;
  }

  .banner-sub {
    font-size: 15px;
    color: var(--text-secondary);
    font-weight: 400;
    letter-spacing: 1px;
    margin-bottom: 32px;
  }

  .banner-stats {
    display: flex;
    justify-content: center;
    gap: 40px;
    flex-wrap: wrap;
  }

  .stat-item {
    text-align: center;
  }

  .stat-value {
    font-size: 28px;
    font-weight: 800;
    background: var(--gradient-pink);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
  }

  .stat-label {
    font-size: 11px;
    color: var(--text-muted);
    text-transform: uppercase;
    letter-spacing: 1.5px;
    margin-top: 4px;
  }

  /* ===== CONTROLS ===== */
  .controls {
    position: relative;
    z-index: 1;
    max-width: 1200px;
    margin: 0 auto 30px;
    padding: 0 24px;
    display: flex;
    gap: 12px;
    flex-wrap: wrap;
    align-items: center;
  }

  .search-box {
    flex: 1;
    min-width: 250px;
    position: relative;
  }

  .search-box input {
    width: 100%;
    padding: 14px 20px 14px 48px;
    border-radius: var(--radius-sm);
    border: 1px solid var(--border);
    background: var(--bg-card);
    color: var(--text-primary);
    font-size: 14px;
    font-family: inherit;
    outline: none;
    transition: all 0.3s;
  }

  .search-box input:focus {
    border-color: var(--pink);
    box-shadow: 0 0 0 3px var(--pink-dim), var(--shadow-pink);
  }

  .search-box input::placeholder { color: var(--text-muted); }

  .search-icon {
    position: absolute;
    left: 16px;
    top: 50%;
    transform: translateY(-50%);
    color: var(--text-muted);
    font-size: 16px;
  }

  .filter-group {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
  }

  .filter-btn {
    padding: 10px 20px;
    border-radius: var(--radius-sm);
    border: 1px solid var(--border);
    background: var(--bg-card);
    color: var(--text-secondary);
    font-size: 13px;
    font-weight: 500;
    font-family: inherit;
    cursor: pointer;
    transition: all 0.3s;
    white-space: nowrap;
  }

  .filter-btn:hover {
    border-color: var(--pink);
    color: var(--pink-light);
    background: var(--pink-dim);
  }

  .filter-btn.active {
    border-color: var(--pink);
    background: linear-gradient(135deg, #ff2d7820, #ff2d7810);
    color: var(--pink-light);
    box-shadow: 0 0 15px #ff2d7820;
  }

  .filter-btn.cyan.active {
    border-color: var(--cyan);
    background: linear-gradient(135deg, #00e5ff20, #00e5ff10);
    color: var(--cyan);
    box-shadow: 0 0 15px #00e5ff20;
  }

  /* ===== GRID ===== */
  .models-grid {
    position: relative;
    z-index: 1;
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 24px 60px;
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
    gap: 20px;
  }

  .model-card {
    background: var(--gradient-card);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 24px;
    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    position: relative;
    overflow: hidden;
    cursor: default;
  }

  .model-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: var(--gradient-mix);
    opacity: 0;
    transition: opacity 0.4s;
  }

  .model-card:hover {
    border-color: #ff2d7840;
    transform: translateY(-4px);
    box-shadow: var(--shadow-pink), var(--shadow-card);
  }

  .model-card:hover::before { opacity: 1; }

  .model-card.cyan-accent:hover {
    border-color: #00e5ff40;
    box-shadow: var(--shadow-cyan), var(--shadow-card);
  }

  .model-card.cyan-accent::before {
    background: var(--gradient-cyan);
  }

  .card-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 14px;
  }

  .model-name {
    font-size: 16px;
    font-weight: 700;
    color: var(--text-primary);
    line-height: 1.3;
    word-break: break-word;
    flex: 1;
    margin-right: 12px;
  }

  .model-name .provider {
    color: var(--cyan);
    font-weight: 600;
  }

  .model-name .model-id {
    color: var(--text-secondary);
    font-weight: 500;
  }

  .free-badge {
    flex-shrink: 0;
    padding: 4px 12px;
    border-radius: 100px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    background: linear-gradient(135deg, #ff2d7825, #ff2d7815);
    color: var(--pink-light);
    border: 1px solid #ff2d7830;
  }

  .free-badge.cyan {
    background: linear-gradient(135deg, #00e5ff25, #00e5ff15);
    color: var(--cyan);
    border-color: #00e5ff30;
  }

  .card-meta {
    display: flex;
    gap: 16px;
    margin-bottom: 14px;
    flex-wrap: wrap;
  }

  .meta-item {
    display: flex;
    align-items: center;
    gap: 6px;
    font-size: 12px;
    color: var(--text-muted);
  }

  .meta-item .icon { font-size: 13px; }

  .meta-item.context {
    color: var(--cyan);
    font-weight: 500;
  }

  .card-desc {
    font-size: 13px;
    color: var(--text-secondary);
    line-height: 1.6;
    margin-bottom: 18px;
    display: -webkit-box;
    -webkit-line-clamp: 3;
    -webkit-box-orient: vertical;
    overflow: hidden;
  }

  .card-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-top: 14px;
    border-top: 1px solid var(--border);
  }

  .pricing {
    display: flex;
    gap: 12px;
  }

  .price-tag {
    font-size: 11px;
    font-weight: 600;
    padding: 3px 10px;
    border-radius: 100px;
    background: #ffffff08;
    color: var(--text-muted);
  }

  .price-tag.free {
    background: #00e5ff12;
    color: var(--cyan);
  }

  .copy-btn {
    padding: 8px 16px;
    border-radius: var(--radius-xs);
    border: 1px solid var(--border);
    background: transparent;
    color: var(--text-secondary);
    font-size: 12px;
    font-weight: 500;
    font-family: inherit;
    cursor: pointer;
    transition: all 0.3s;
  }

  .copy-btn:hover {
    border-color: var(--cyan);
    color: var(--cyan);
    background: var(--cyan-dim);
  }

  .copy-btn.copied {
    border-color: #00ff88;
    color: #00ff88;
    background: #00ff8812;
  }

  /* ===== LOADING ===== */
  .loading {
    text-align: center;
    padding: 80px 20px;
    position: relative;
    z-index: 1;
  }

  .loading-spinner {
    width: 48px; height: 48px;
    border: 3px solid var(--border);
    border-top-color: var(--pink);
    border-right-color: var(--cyan);
    border-radius: 50%;
    animation: spin 1s linear infinite;
    margin: 0 auto 20px;
  }

  @keyframes spin { to { transform: rotate(360deg); } }

  .loading-text {
    color: var(--text-secondary);
    font-size: 14px;
    letter-spacing: 1px;
  }

  /* ===== EMPTY ===== */
  .empty-state {
    text-align: center;
    padding: 60px 20px;
    position: relative;
    z-index: 1;
    color: var(--text-muted);
  }

  .empty-state .icon { font-size: 48px; margin-bottom: 16px; }

  /* ===== FOOTER ===== */
  .footer {
    position: relative;
    z-index: 1;
    text-align: center;
    padding: 30px 20px;
    border-top: 1px solid var(--border);
    color: var(--text-muted);
    font-size: 12px;
  }

  .footer a {
    color: var(--pink-light);
    text-decoration: none;
  }

  .footer a:hover { text-decoration: underline; }

  /* ===== TOAST ===== */
  .toast {
    position: fixed;
    bottom: 30px;
    right: 30px;
    padding: 14px 24px;
    border-radius: var(--radius-sm);
    background: var(--bg-card);
    border: 1px solid var(--cyan);
    color: var(--cyan);
    font-size: 13px;
    font-weight: 500;
    z-index: 1000;
    transform: translateY(100px);
    opacity: 0;
    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    box-shadow: var(--shadow-cyan);
  }

  .toast.show {
    transform: translateY(0);
    opacity: 1;
  }

  /* ===== RESPONSIVE ===== */
  @media (max-width: 768px) {
    .banner-logo { font-size: 48px; }
    .banner-stats { gap: 24px; }
    .stat-value { font-size: 22px; }
    .models-grid {
      grid-template-columns: 1fr;
      padding: 0 16px 40px;
    }
    .controls { padding: 0 16px; }
  }

  /* Scrollbar */
  ::-webkit-scrollbar { width: 8px; }
  ::-webkit-scrollbar-track { background: var(--bg-primary); }
  ::-webkit-scrollbar-thumb { background: var(--border); border-radius: 4px; }
  ::-webkit-scrollbar-thumb:hover { background: var(--pink); }
</style>
</head>
<body>

<!-- BANNER -->
<div class="banner">
  <div class="banner-inner">
    <div class="banner-badge">
      <span class="dot"></span>
      Free Models Directory
    </div>
    <div class="banner-logo">OPENROUTER</div>
    <div class="banner-sub">Premium Free AI Models Browser — Jelajahi semua model AI gratis dari OpenRouter</div>
    <div class="banner-stats">
      <div class="stat-item">
        <div class="stat-value" id="totalModels">—</div>
        <div class="stat-label">Free Models</div>
      </div>
      <div class="stat-item">
        <div class="stat-value" id="totalProviders">—</div>
        <div class="stat-label">Providers</div>
      </div>
      <div class="stat-item">
        <div class="stat-value" style="background: var(--gradient-cyan); -webkit-background-clip: text;">∞</div>
        <div class="stat-label">Possibilities</div>
      </div>
    </div>
  </div>
</div>

<!-- CONTROLS -->
<div class="controls">
  <div class="search-box">
    <span class="search-icon">🔍</span>
    <input type="text" id="searchInput" placeholder="Cari model AI gratis..." oninput="filterModels()">
  </div>
  <div class="filter-group">
    <button class="filter-btn active" data-filter="all" onclick="setFilter('all', this)">✨ Semua</button>
    <button class="filter-btn cyan" data-filter="chat" onclick="setFilter('chat', this)">💬 Chat</button>
    <button class="filter-btn" data-filter="code" onclick="setFilter('code', this)">💻 Code</button>
    <button class="filter-btn cyan" data-filter="reasoning" onclick="setFilter('reasoning', this)">🧠 Reasoning</button>
    <button class="filter-btn" data-filter="vision" onclick="setFilter('vision', this)">👁 Vision</button>
  </div>
</div>

<!-- GRID -->
<div class="models-grid" id="modelsGrid">
  <div class="loading">
    <div class="loading-spinner"></div>
    <div class="loading-text">Memuat model gratis dari OpenRouter...</div>
  </div>
</div>

<!-- FOOTER -->
<div class="footer">
  Dibuat dengan 💖 menggunakan OpenRouter API — <a href="https://openrouter.ai" target="_blank">openrouter.ai</a>
</div>

<!-- TOAST -->
<div class="toast" id="toast">Model ID berhasil disalin!</div>

<script>
let allModels = [];
let currentFilter = 'all';

async function fetchModels() {
  const grid = document.getElementById('modelsGrid');
  try {
    const res = await fetch('/api/models');
    const data = await res.json();
    allModels = data.models || [];
    renderModels(allModels);
    updateStats(allModels);
  } catch (e) {
    grid.innerHTML = `<div class="empty-state">
      <div class="icon">⚠️</div>
      <div>Gagal memuat model. Pastikan API key OpenRouter sudah dikonfigurasi.</div>
      <div style="margin-top:8px;font-size:12px;color:#555">${e.message}</div>
    </div>`;
  }
}

function updateStats(models) {
  document.getElementById('totalModels').textContent = models.length;
  const providers = new Set(models.map(m => m.id.split('/')[0]));
  document.getElementById('totalProviders').textContent = providers.size;
}

function getModelCategory(model) {
  const id = model.id.toLowerCase();
  const desc = (model.description || '').toLowerCase();
  if (id.includes('vision') || desc.includes('vision') || desc.includes('multimodal')) return 'vision';
  if (id.includes('code') || id.includes('coder') || desc.includes('code') || desc.includes('coding')) return 'code';
  if (id.includes('reason') || id.includes('r1') || id.includes('thinking') || desc.includes('reasoning')) return 'reasoning';
  return 'chat';
}

function formatContext(ctx) {
  if (!ctx) return '—';
  if (ctx >= 1000000) return (ctx / 1000000).toFixed(1) + 'M';
  if (ctx >= 1000) return (ctx / 1000).toFixed(0) + 'K';
  return ctx.toString();
}

function renderModels(models) {
  const grid = document.getElementById('modelsGrid');
  if (!models.length) {
    grid.innerHTML = `<div class="empty-state">
      <div class="icon">🔍</div>
      <div>Tidak ada model yang cocok dengan filter.</div>
    </div>`;
    return;
  }

  grid.innerHTML = models.map((m, i) => {
    const category = getModelCategory(m);
    const isCyan = i % 3 === 0;
    const nameParts = m.id.split('/');
    const provider = nameParts[0] || '';
    const modelName = nameParts.slice(1).join('/') || m.id;
    const ctx = m.context_length || m.contextLength || 0;
    const desc = m.description || 'Model AI gratis dari OpenRouter.';
    const promptPrice = m.pricing?.prompt || '0';
    const completionPrice = m.pricing?.completion || '0';
    const isFree = promptPrice === '0' && completionPrice === '0';

    return `
    <div class="model-card ${isCyan ? 'cyan-accent' : ''}" data-category="${category}" data-name="${m.id.toLowerCase()}">
      <div class="card-header">
        <div class="model-name">
          <span class="provider">${provider}</span><br>
          <span class="model-id">${modelName}</span>
        </div>
        <span class="free-badge ${isCyan ? 'cyan' : ''}">${isFree ? 'FREE' : 'FREEMIUM'}</span>
      </div>
      <div class="card-meta">
        <div class="meta-item context">
          <span class="icon">📏</span>
          <span>${formatContext(ctx)} ctx</span>
        </div>
        <div class="meta-item">
          <span class="icon">🏷️</span>
          <span>${category}</span>
        </div>
      </div>
      <div class="card-desc">${desc}</div>
      <div class="card-footer">
        <div class="pricing">
          <span class="price-tag free">Prompt: ${isFree ? 'Free' : promptPrice}</span>
          <span class="price-tag free">Completion: ${isFree ? 'Free' : completionPrice}</span>
        </div>
        <button class="copy-btn" onclick="copyModelId('${m.id}', this)">Copy ID</button>
      </div>
    </div>`;
  }).join('');
}

function filterModels() {
  const query = document.getElementById('searchInput').value.toLowerCase();
  let filtered = allModels;

  if (currentFilter !== 'all') {
    filtered = filtered.filter(m => getModelCategory(m) === currentFilter);
  }

  if (query) {
    filtered = filtered.filter(m =>
      m.id.toLowerCase().includes(query) ||
      (m.description || '').toLowerCase().includes(query)
    );
  }

  renderModels(filtered);
}

function setFilter(filter, btn) {
  currentFilter = filter;
  document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  filterModels();
}

function copyModelId(id, btn) {
  navigator.clipboard.writeText(id).then(() => {
    btn.textContent = 'Copied! ✓';
    btn.classList.add('copied');
    showToast(`Model "${id}" disalin!`);
    setTimeout(() => {
      btn.textContent = 'Copy ID';
      btn.classList.remove('copied');
    }, 2000);
  });
}

function showToast(msg) {
  const t = document.getElementById('toast');
  t.textContent = msg;
  t.classList.add('show');
  setTimeout(() => t.classList.remove('show'), 3000);
}

fetchModels();
</script>
</body>
</html>"""


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/' or self.path == '/index.html':
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(HTML_TEMPLATE.encode('utf-8'))

        elif self.path == '/api/models':
            models = self.fetch_free_models()
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(models).encode('utf-8'))

        else:
            self.send_response(404)
            self.end_headers()

    def fetch_free_models(self):
        """Fetch all models from OpenRouter and filter free ones."""
        try:
            ctx = ssl.create_default_context()
            url = "https://openrouter.ai/api/v1/models"
            req = urllib.request.Request(url, headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json",
            })
            with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
                data = json.loads(resp.read().decode())

            all_models = data.get("data", [])

            # Filter free models (pricing.prompt == "0" AND pricing.completion == "0")
            free_models = []
            for m in all_models:
                pricing = m.get("pricing", {})
                prompt_price = pricing.get("prompt", "1")
                completion_price = pricing.get("completion", "1")
                # Consider free if both are "0" or very close to 0
                try:
                    p_price = float(prompt_price)
                    c_price = float(completion_price)
                except (ValueError, TypeError):
                    continue
                if p_price == 0 and c_price == 0:
                    free_models.append(m)

            return {"models": free_models, "total": len(free_models)}

        except Exception as e:
            return {"models": [], "total": 0, "error": str(e)}

    def log_message(self, format, *args):
        pass  # Suppress logs


def main():
    server = http.server.HTTPServer(('0.0.0.0', PORT), Handler)
    print(f"\n  ╔══════════════════════════════════════════════╗")
    print(f"  ║   🌸 OpenRouter Free Models Browser 🌸      ║")
    print(f"  ║   Premium Edition — Pink & Cyan Theme       ║")
    print(f"  ╠══════════════════════════════════════════════╣")
    print(f"  ║   Server running at:                         ║")
    print(f"  ║   http://localhost:{PORT}                      ║")
    print(f"  ║   http://0.0.0.0:{PORT}                        ║")
    print(f"  ╚══════════════════════════════════════════════╝\n")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n  👋 Server stopped.")
        server.server_close()


if __name__ == '__main__':
    main()
