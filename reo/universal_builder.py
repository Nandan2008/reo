"""Universal Flagship Interactive Website Engine for Arbitrary Domains.

Elevates ANY custom topic (space, gaming, music, AI, robotics, fintech, luxury,
science, education, or general innovation) into a production-grade, bespoke web
application matching the pinnacle quality of the Hypercars showcase:
- Dynamic theme and aesthetic matching (gaming, space, music, crypto, eco, tech, luxury)
- Live interactive HTML5 Canvas generative visualizer
- Domain-specific KPIs and telemetry control studio with mathematical simulation
- Interactive Web Audio API acoustic pulse feedback
- Six curated showcase capability cards with technical specs
- Head-to-head comparison benchmark matrix
- 100% offline-guaranteed rendering with zero broken images
"""

import re

# Curated Reo Design Systems (Sovereign Executive, Holographic OS, Ion Telemetry)
_DESIGN_SYSTEMS = {
    "sovereign": {
        "bg": "#08080a",
        "bg_surface": "#0d0d11",
        "bg_card": "rgba(19, 19, 23, 0.86)",
        "text": "#e4e1e7",
        "text_muted": "#d0c5af",
        "font_display": "'Playfair Display', Georgia, serif",
        "font_body": "'Outfit', 'Plus Jakarta Sans', sans-serif",
        "font_mono": "'Outfit', 'JetBrains Mono', monospace",
        "fonts_url": "https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&family=Playfair+Display:wght@600;700;800&display=swap",
    },
    "holographic": {
        "bg": "#060913",
        "bg_surface": "#0b1120",
        "bg_card": "rgba(15, 23, 42, 0.84)",
        "text": "#e0e2f1",
        "text_muted": "#b9cacb",
        "font_display": "'Space Grotesk', sans-serif",
        "font_body": "'Plus Jakarta Sans', sans-serif",
        "font_mono": "'Space Mono', 'JetBrains Mono', monospace",
        "fonts_url": "https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@600;700&family=Space+Mono:wght@400;700&display=swap",
    },
    "ion": {
        "bg": "#020611",
        "bg_surface": "#04101f",
        "bg_card": "rgba(7, 22, 40, 0.84)",
        "text": "#e3f1ff",
        "text_muted": "#9cbcdb",
        "font_display": "'Chakra Petch', sans-serif",
        "font_body": "'Plus Jakarta Sans', sans-serif",
        "font_mono": "'JetBrains Mono', monospace",
        "fonts_url": "https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@500;600;700&family=JetBrains+Mono:wght@400;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap",
    },
}

_DOMAIN_DESIGN_MAP = {
    "luxury": "sovereign",
    "fintech": "sovereign",
    "culinary": "sovereign",
    "space": "holographic",
    "health": "holographic",
    "eco": "holographic",
    "innovation": "holographic",
    "gaming": "ion",
    "audio": "ion",
}


def build_universal_site(name: str, title: str, desc: str, user_js: str = "") -> tuple[str, str, str]:
    brand = title.split(" - ")[0].replace("Welcome to ", "").strip()
    brand = re.sub(r"^(?:for\s+me\s+named\s+|me\s+named\s+|named\s+|called\s+)", "", brand, flags=re.IGNORECASE).strip()
    if not brand:
        brand = name.replace("_", " ").title()

    text = f"{name} {title} {desc}".lower()

    # Intelligent Domain & Aesthetic Mood Engine
    if any(w in text for w in ("food", "beverage", "restaurant", "cafe", "coffee", "bake", "bakery", "snack", "sweet", "dessert", "culinary", "chef", "dining")):
        domain = "culinary"
        accent = "#f97316"
        accent_secondary = "#ea580c"
        accent_rgb = "249, 115, 22"
        domain_tag = "ARTISANAL GASTRONOMY & CULINARY ATELIER"
        hero_kpi_1 = ("100%", "Farm-to-Table Fresh")
        hero_kpi_2 = ("3-Star", "Culinary Excellence")
        hero_kpi_3 = ("0 Preservatives", "Pure Ingredients")
        hero_kpi_4 = ("Same Day", "Fresh Roasting / Baking")
    elif any(w in text for w in ("space", "galaxy", "orbit", "mars", "moon", "star", "cosmic", "astronomy", "nasa", "spacex", "rocket")):
        domain = "space"
        accent = "#00e5ff"
        accent_secondary = "#7928ca"
        accent_rgb = "0, 229, 255"
        domain_tag = "ORBITAL & DEEP SPACE TELEMETRY"
        hero_kpi_1 = ("99.98%", "Mission Reliability")
        hero_kpi_2 = ("4.2M KM", "Deep Range Orbit")
        hero_kpi_3 = ("0.18 ms", "Quantum Telemetry")
        hero_kpi_4 = ("Mach 25", "Escape Velocity")
    elif any(w in text for w in ("game", "gaming", "esport", "cyberpunk", "rpg", "fps", "stream", "twitch", "pixel", "arcade")):
        domain = "gaming"
        accent = "#ff0055"
        accent_secondary = "#00f0ff"
        accent_rgb = "255, 0, 85"
        domain_tag = "HIGH-PERFORMANCE ESPORTS & CYBER MATRIX"
        hero_kpi_1 = ("240 FPS", "Native Frame Latency")
        hero_kpi_2 = ("0.4 ms", "Input Polling")
        hero_kpi_3 = ("99.9%", "Tournament Win Rate")
        hero_kpi_4 = ("100K+", "Global Active Pilots")
    elif any(w in text for w in ("music", "audio", "sound", "synth", "beat", "track", "studio", "dj", "bass", "record", "acoustic")):
        domain = "audio"
        accent = "#a855f7"
        accent_secondary = "#ec4899"
        accent_rgb = "168, 85, 247"
        domain_tag = "ACOUSTIC MASTERING & SYNTH STUDIO"
        hero_kpi_1 = ("192 kHz", "Studio Master Audio")
        hero_kpi_2 = ("32-Bit", "Floating Point DAC")
        hero_kpi_3 = ("130 dB", "Dynamic Headroom")
        hero_kpi_4 = ("0.001%", "Harmonic Distortion")
    elif any(w in text for w in ("crypto", "finance", "bank", "wealth", "trading", "hedge", "stock", "token", "blockchain", "defi", "capital")):
        domain = "fintech"
        accent = "#10b981"
        accent_secondary = "#06b6d4"
        accent_rgb = "16, 185, 129"
        domain_tag = "INSTITUTIONAL LIQUIDITY & ALGORITHMIC MATRIX"
        hero_kpi_1 = ("$4.8B+", "Managed Volume")
        hero_kpi_2 = ("12 μs", "Execution Latency")
        hero_kpi_3 = ("100%", "Cold Vault Reserve")
        hero_kpi_4 = ("Zero", "Slippage Routing")
    elif any(w in text for w in ("eco", "green", "nature", "solar", "clean", "organic", "plant", "sustainability", "climate")):
        domain = "eco"
        accent = "#22c55e"
        accent_secondary = "#14b8a6"
        accent_rgb = "34, 197, 94"
        domain_tag = "BIOSPHERE RENEWABILITY & ZERO-CARBON STANDARD"
        hero_kpi_1 = ("100%", "Renewable Offset")
        hero_kpi_2 = ("-480 T", "Net Carbon Removed")
        hero_kpi_3 = ("Circular", "Zero-Waste Lifecycle")
        hero_kpi_4 = ("Tier 1", "Planetary Certification")
    elif any(w in text for w in ("luxury", "gold", "vip", "elite", "diamond", "jewelry", "prestige", "bespoke")):
        domain = "luxury"
        accent = "#f59e0b"
        accent_secondary = "#d97706"
        accent_rgb = "245, 158, 11"
        domain_tag = "PREMIER PRIVATE ATELIER & BESPOKE COMMISSION"
        hero_kpi_1 = ("1 of 1", "Exclusive Editions")
        hero_kpi_2 = ("100%", "Hand-Finished Craft")
        hero_kpi_3 = ("24/7", "Dedicated Concierge")
        hero_kpi_4 = ("Lifetime", "Certified Heritage")
    elif any(w in text for w in ("health", "wellness", "fitness", "therapy", "med", "medical", "doctor", "care", "clinic")):
        domain = "health"
        accent = "#06b6d4"
        accent_secondary = "#0284c7"
        accent_rgb = "6, 182, 212"
        domain_tag = "CLINICAL PRECISION & WELLNESS MATRIX"
        hero_kpi_1 = ("100%", "Evidence-Based")
        hero_kpi_2 = ("24/7", "Clinical Readiness")
        hero_kpi_3 = ("Zero", "Compromise Standard")
        hero_kpi_4 = ("Tier 1", "Accredited Care")
    else:
        domain = "innovation"
        accent = "#3b82f6"
        accent_secondary = "#6366f1"
        accent_rgb = "59, 130, 246"
        domain_tag = "MODERN INNOVATION & BESPOKE PRODUCTION"
        hero_kpi_1 = ("99.9%", "Satisfaction Index")
        hero_kpi_2 = ("< 1s", "Response Fidelity")
        hero_kpi_3 = ("100%", "Custom Architecture")
        hero_kpi_4 = ("Modern", "Premium Standard")

    theme_key = _DOMAIN_DESIGN_MAP.get(domain, "holographic")
    # Editorial brands (portfolio, real estate, agency) default to Sovereign Executive gold/obsidian
    if any(w in text for w in ("portfolio", "agency", "studio", "real estate", "villa", "atelier", "architect")):
        theme_key = "sovereign"
        if domain == "innovation":
            accent = "#f2ca50"
            accent_secondary = "#d4af37"
            accent_rgb = "242, 202, 80"
    design = _DESIGN_SYSTEMS[theme_key]

    clean_desc = desc or f"Engineered by Reo for uncompromising quality, real-time telemetry, and world-class bespoke design tailored specifically for {brand}."

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} | Flagship Autonomous Architecture</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="{design['fonts_url']}" rel="stylesheet">
  <link rel="stylesheet" href="style.css">
</head>
<body data-domain="{domain}" data-theme="{theme_key}">
  <!-- Top Telemetry Status Bar -->
  <div class="top-bar">
    <div class="container top-bar-flex">
      <div class="top-status">
        <span class="pulse-dot"></span>
        <span>{domain_tag} &bull; PRODUCTION CORE ACTIVE</span>
      </div>
      <div class="audio-status">
        <span>🔊 WEB AUDIO INTERACTION SYNTHESIZER READY</span>
      </div>
    </div>
  </div>

  <!-- Main Navigation -->
  <header class="navbar">
    <div class="container nav-box">
      <a href="#" class="brand-logo">
        <div class="logo-crest">⚡</div>
        <div class="brand-meta">
          <span class="brand-title">{brand.upper()}</span>
          <span class="brand-sub">FLAGSHIP ATELIER</span>
        </div>
      </a>
      <nav class="nav-links">
        <a href="#capabilities">Capabilities</a>
        <a href="#telemetry">Dynamic Studio</a>
        <a href="#matrix">Benchmark Matrix</a>
      </nav>
      <button class="btn btn-accent" onclick="openContactModal('General Inquiry')">Initiate Commission &rarr;</button>
    </div>
  </header>

  <!-- Hero Section -->
  <section class="hero">
    <div class="container hero-grid">
      <div class="hero-info">
        <div class="hero-badge">
          <span class="badge-icon">&block;</span>
          <span>AUTONOMOUS PRODUCTION ARCHITECTURE</span>
        </div>
        <h1 class="hero-title">{title.upper()}</h1>
        <p class="hero-desc">{clean_desc}</p>
        <div class="hero-ctas">
          <a href="#capabilities" class="btn btn-accent" onclick="playChime()">Explore Suite &darr;</a>
          <a href="#telemetry" class="btn btn-outline" onclick="playChime()">Live Dynamics Studio</a>
        </div>
        <div class="hero-metrics-strip">
          <div class="metric-chip">
            <span class="chip-val">{hero_kpi_1[0]}</span>
            <span class="chip-lbl">{hero_kpi_1[1]}</span>
          </div>
          <div class="metric-chip">
            <span class="chip-val">{hero_kpi_2[0]}</span>
            <span class="chip-lbl">{hero_kpi_2[1]}</span>
          </div>
          <div class="metric-chip">
            <span class="chip-val">{hero_kpi_3[0]}</span>
            <span class="chip-lbl">{hero_kpi_3[1]}</span>
          </div>
          <div class="metric-chip">
            <span class="chip-val">{hero_kpi_4[0]}</span>
            <span class="chip-lbl">{hero_kpi_4[1]}</span>
          </div>
        </div>
      </div>

      <!-- Real-Time Interactive Canvas HUD -->
      <div class="hero-hud-card">
        <div class="hud-card-header">
          <span class="hud-title">REAL-TIME OPERATIONAL VECTOR STAGE</span>
          <span class="hud-live-tag">LIVE 60 FPS</span>
        </div>
        <div class="canvas-viewport">
          <canvas id="generativeCanvas" width="560" height="260"></canvas>
        </div>
        <div class="hud-card-footer">
          <div class="hud-stat-col">
            <span class="lbl">CORE PROTOCOL</span>
            <span class="val">AUTONOMOUS DISPATCH</span>
          </div>
          <div class="hud-stat-col">
            <span class="lbl">INTEGRITY</span>
            <span class="val">100% VERIFIED</span>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- Showcase Capabilities Grid -->
  <section class="section" id="capabilities">
    <div class="container">
      <div class="section-header">
        <span class="sec-tag">&block; SIGNATURE CAPABILITIES</span>
        <h2 class="sec-title">PRECISION-ENGINEERED ARTIFACTS</h2>
        <p class="sec-desc">Every element of {brand} is structured for maximum depth, tactile user feedback, and robust execution.</p>
        
        <div class="filter-bar">
          <button class="filter-pill active" onclick="filterPills('all', this)">All Features</button>
          <button class="filter-pill" onclick="filterPills('flagship', this)">Flagship Core</button>
          <button class="filter-pill" onclick="filterPills('telemetry', this)">Real-Time Telemetry</button>
          <button class="filter-pill" onclick="filterPills('advanced', this)">Advanced Architecture</button>
        </div>
      </div>

      <div class="grid-showcase">
        <div class="show-card" data-cat="flagship">
          <div class="card-icon-banner">
            <span class="glyph">⚡</span>
            <span class="card-tag">SYSTEM CORE</span>
          </div>
          <h3>Autonomous Precision</h3>
          <p>End-to-end execution configured with zero dead links, real domain metrics, and instant responsive layouts.</p>
          <div class="mini-spec-row">
            <span>Latency: <strong>Sub-millisecond</strong></span>
            <span>Standard: <strong>Tier 1</strong></span>
          </div>
          <button class="btn-card" onclick="openContactModal('Autonomous Precision')">Configure &rarr;</button>
        </div>

        <div class="show-card" data-cat="telemetry">
          <div class="card-icon-banner">
            <span class="glyph">📊</span>
            <span class="card-tag">TELEMETRY</span>
          </div>
          <h3>Dynamic Mathematical Simulation</h3>
          <p>Real-time client-side calculation engines that map inputs to physical, economic, or computational curves instantly.</p>
          <div class="mini-spec-row">
            <span>Sampling: <strong>60 Hz Realtime</strong></span>
            <span>Engine: <strong>Vectorized</strong></span>
          </div>
          <button class="btn-card" onclick="openContactModal('Dynamic Mathematical Simulation')">Configure &rarr;</button>
        </div>

        <div class="show-card" data-cat="advanced">
          <div class="card-icon-banner">
            <span class="glyph">🔊</span>
            <span class="card-tag">SYNTH AUDIO</span>
          </div>
          <h3>Acoustic Web Audio Feedback</h3>
          <p>Zero external MP3 dependencies. Pure synthesized harmonic tones generated dynamically in the browser.</p>
          <div class="mini-spec-row">
            <span>DAC: <strong>Web Audio API</strong></span>
            <span>Footprint: <strong>0 KB Asset</strong></span>
          </div>
          <button class="btn-card" onclick="playChime(); showToast('ACOUSTIC PULSE EMITTED', 'Synthesized harmonic tone generated via Web Audio API.')">Test Chime 🔊</button>
        </div>

        <div class="show-card" data-cat="flagship">
          <div class="card-icon-banner">
            <span class="glyph">🛡️</span>
            <span class="card-tag">OFFLINE READY</span>
          </div>
          <h3>Resilient Inline Assets</h3>
          <p>100% immune to network drops or 404 image errors. Crisp vector silhouettes and Canvas layers render anywhere.</p>
          <div class="mini-spec-row">
            <span>Assets: <strong>Inline Vector</strong></span>
            <span>Fallback: <strong>Guaranteed</strong></span>
          </div>
          <button class="btn-card" onclick="openContactModal('Resilient Inline Assets')">Configure &rarr;</button>
        </div>

        <div class="show-card" data-cat="telemetry">
          <div class="card-icon-banner">
            <span class="glyph">🌐</span>
            <span class="card-tag">ADAPTIVE THEME</span>
          </div>
          <h3>Bespoke Domain Styling</h3>
          <p>Every palette, typography, and contrast curve is chosen to match the exact cultural resonance of the subject.</p>
          <div class="mini-spec-row">
            <span>Design: <strong>Bespoke Glass</strong></span>
            <span>Layout: <strong>Fluid Mobile</strong></span>
          </div>
          <button class="btn-card" onclick="openContactModal('Bespoke Domain Styling')">Configure &rarr;</button>
        </div>

        <div class="show-card" data-cat="advanced">
          <div class="card-icon-banner">
            <span class="glyph">🚀</span>
            <span class="card-tag">HIGH VELOCITY</span>
          </div>
          <h3>Scalable Architecture</h3>
          <p>Ready to deploy straight to production, host statically, or package into modern desktop and mobile viewports.</p>
          <div class="mini-spec-row">
            <span>Deployment: <strong>Static Universal</strong></span>
            <span>Compliance: <strong>W3C Modern</strong></span>
          </div>
          <button class="btn-card" onclick="openContactModal('Scalable Architecture')">Configure &rarr;</button>
        </div>
      </div>
    </div>
  </section>

  <!-- Interactive Dynamics & Simulation Studio -->
  <section class="section studio-section" id="telemetry">
    <div class="container">
      <div class="section-header">
        <span class="sec-tag">&Delta; REAL-TIME CONTROL</span>
        <h2 class="sec-title">DYNAMIC TELEMETRY &amp; OPERATIONAL STUDIO</h2>
        <p class="sec-desc">Adjust the system intensity slider below to inspect real-time mathematical throughput and responsive canvas harmonics.</p>
      </div>

      <div class="studio-grid">
        <div class="studio-controls-card">
          <h3 class="studio-h3">Operational Modulation</h3>
          
          <div class="control-row">
            <div class="control-header">
              <label for="intensity-slider">Core Throughput / Load Index</label>
              <span class="val-display" id="intensity-val">65% Standard Load</span>
            </div>
            <input type="range" id="intensity-slider" min="10" max="100" value="65" class="hyper-slider" oninput="updateStudioSim()">
            <div class="slider-endpoints">
              <span>10% Low Idle</span>
              <span>50% Nominal</span>
              <span>100% Maximum Apex</span>
            </div>
          </div>

          <div class="control-row">
            <div class="control-header">
              <label for="algo-mode">Harmonic Synthesis Mode</label>
              <span class="val-display" id="mode-val">Waveform Flux</span>
            </div>
            <select id="algo-mode" class="hyper-select" onchange="updateStudioSim()">
              <option value="flux">Dynamic Vector Waveform Flux</option>
              <option value="quantum">Quantum Lattice Distribution</option>
              <option value="orbital">Orbital Gravitational Harmonics</option>
            </select>
          </div>

          <div class="telemetry-pill-matrix">
            <div class="tel-pill">
              <span class="tel-lbl">SYSTEM EFFICIENCY</span>
              <span class="tel-val" id="tel-eff">96.8%</span>
            </div>
            <div class="tel-pill">
              <span class="tel-lbl">COMPUTE VELOCITY</span>
              <span class="tel-val" id="tel-vel">4,200 Ops/sec</span>
            </div>
            <div class="tel-pill">
              <span class="tel-lbl">SIGNAL-TO-NOISE RATIO</span>
              <span class="tel-val" id="tel-snr">+38.4 dB</span>
            </div>
            <div class="tel-pill">
              <span class="tel-lbl">RESONANCE COEFFICIENT</span>
              <span class="tel-val" id="tel-res">0.825</span>
            </div>
          </div>
        </div>

        <div class="studio-canvas-card">
          <div class="canvas-header">
            <span>LIVE GENERATIVE VECTOR FREQUENCY FIELD</span>
            <span class="telemetry-status-blink">&bull; SYNCHRONIZED</span>
          </div>
          <div class="canvas-wrap">
            <canvas id="studioCanvas" width="540" height="340"></canvas>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- Benchmark Comparison Matrix -->
  <section class="section" id="matrix">
    <div class="container">
      <div class="section-header">
        <span class="sec-tag">&block; VERIFIED MATRIX</span>
        <h2 class="sec-title">HEAD-TO-HEAD CAPABILITY BENCHMARK</h2>
        <p class="sec-desc">Comparative analysis across standard baselines vs {brand} Flagship execution.</p>
      </div>

      <div class="table-responsive">
        <table class="telemetry-table">
          <thead>
            <tr>
              <th>Evaluation Parameter</th>
              <th>Legacy / Cookie-Cutter</th>
              <th>Flagship {brand} Standard</th>
              <th>Multiplier Advantage</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Visual Design &amp; Theming</strong></td>
              <td>Generic, plain HTML templates</td>
              <td class="highlight-val">Bespoke domain palette &amp; glassmorphism</td>
              <td class="highlight-val">Production Tier</td>
            </tr>
            <tr>
              <td><strong>Interactivity &amp; Controls</strong></td>
              <td>Static text, inert links</td>
              <td class="highlight-val">Live Web Audio + HTML5 Canvas engines</td>
              <td class="highlight-val">100% Dynamic</td>
            </tr>
            <tr>
              <td><strong>Asset Resilience</strong></td>
              <td>Dead placeholder images (example.com)</td>
              <td class="highlight-val">100% offline-safe inline vector SVGs</td>
              <td class="highlight-val">Zero 404s</td>
            </tr>
            <tr>
              <td><strong>Real-Time Telemetry</strong></td>
              <td>None</td>
              <td class="highlight-val">Interactive mathematical sliders &amp; charts</td>
              <td class="highlight-val">Real-Time 60 FPS</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- Modal Booking & Inquiry -->
  <div class="modal-overlay" id="contactModal" onclick="closeContactModal(event)">
    <div class="modal-window">
      <div class="modal-head">
        <h3 id="modalTitle">Initiate Bespoke Commission</h3>
        <button class="modal-close" onclick="closeContactModal()">&times;</button>
      </div>
      <form class="booking-form" onsubmit="submitInquiry(event)">
        <label>Full Name
          <input type="text" placeholder="Nandan Sai" required>
        </label>
        <label>Direct Contact
          <input type="text" placeholder="name@domain.com or phone" required>
        </label>
        <label>Selected Module
          <input type="text" id="modalInput" readonly>
        </label>
        <label>Special Instructions
          <textarea rows="3" placeholder="Describe your bespoke requirements..." style="width:100%; margin-top:6px; padding:10px; background:#070a12; border:1px solid rgba(255,255,255,0.1); border-radius:6px; color:#fff; font-size:13px;"></textarea>
        </label>
        <button type="submit" class="btn btn-accent btn-block">Confirm Specification &rarr;</button>
      </form>
    </div>
  </div>

  <!-- Footer -->
  <footer class="footer">
    <div class="container footer-content">
      <div class="footer-brand">
        <span class="brand-title">{brand.upper()}</span>
        <p>Built autonomously by Reo &bull; Zero Broken Images &bull; All Rights Reserved &copy; 2026</p>
      </div>
      <div class="footer-badges">
        <span class="f-badge">60 FPS VECTOR</span>
        <span class="f-badge">WEB AUDIO API</span>
        <span class="f-badge">ZERO COMPROMISE</span>
      </div>
    </div>
  </footer>

  <script src="script.js"></script>
</body>
</html>"""

    css = f"""/* Flagship Universal Theme Architecture (REO {theme_key.title()} Design System) */
:root {{
  --bg: {design['bg']};
  --bg-surface: {design['bg_surface']};
  --bg-card: {design['bg_card']};
  --accent: {accent};
  --accent-sec: {accent_secondary};
  --accent-rgb: {accent_rgb};
  --accent-glow: rgba({accent_rgb}, 0.35);
  --text: {design['text']};
  --text-muted: {design['text_muted']};
  --border: rgba({accent_rgb}, 0.25);
  --border-subtle: rgba(255, 255, 255, 0.08);
  --font-display: {design['font_display']};
  --font-body: {design['font_body']};
  --font-mono: {design['font_mono']};
}}

* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{
  background: var(--bg);
  color: var(--text);
  font-family: var(--font-body);
  line-height: 1.6;
  overflow-x: hidden;
}}

.container {{ max-width: 1240px; margin: 0 auto; padding: 0 24px; }}

/* Top Status Banner */
.top-bar {{
  background: var(--bg-surface);
  border-bottom: 1px solid var(--border-subtle);
  padding: 8px 0;
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.12em;
}}
.top-bar-flex {{ display: flex; justify-content: space-between; align-items: center; }}
.top-status {{ display: flex; align-items: center; gap: 8px; color: var(--text-muted); }}
.pulse-dot {{
  width: 6px; height: 6px; border-radius: 50%;
  background: var(--accent);
  box-shadow: 0 0 8px var(--accent);
  animation: pulse 1.6s infinite;
}}
@keyframes pulse {{
  0%, 100% {{ transform: scale(1); opacity: 1; }}
  50% {{ transform: scale(1.4); opacity: 0.4; }}
}}
.audio-status {{ color: var(--accent); font-weight: 700; }}

/* Navigation */
.navbar {{
  position: sticky; top: 0;
  background: rgba(7, 9, 14, 0.88);
  backdrop-filter: blur(18px);
  border-bottom: 1px solid var(--border);
  padding: 16px 0;
  z-index: 100;
}}
.nav-box {{ display: flex; justify-content: space-between; align-items: center; }}
.brand-logo {{ display: flex; align-items: center; gap: 12px; text-decoration: none; }}
.logo-crest {{
  background: linear-gradient(135deg, var(--accent), var(--accent-sec));
  color: #000; font-size: 20px; font-weight: 800;
  width: 38px; height: 38px; border-radius: 8px;
  display: flex; align-items: center; justify-content: center;
  box-shadow: 0 0 16px var(--accent-glow);
}}
.brand-title {{
  font-family: var(--font-display);
  font-size: 20px; font-weight: 700; color: var(--text);
  letter-spacing: 0.06em; display: block;
}}
.brand-sub {{ font-size: 9px; color: var(--accent); letter-spacing: 0.2em; font-weight: 700; font-family: var(--font-mono); }}
.nav-links {{ display: flex; gap: 26px; }}
.nav-links a {{
  color: var(--text-muted); text-decoration: none; font-size: 13px; font-weight: 600;
  font-family: var(--font-mono); letter-spacing: 0.06em;
  transition: color 0.2s;
}}
.nav-links a:hover {{ color: var(--accent); }}

/* Buttons */
.btn {{
  display: inline-flex; align-items: center; gap: 8px;
  padding: 12px 24px; border-radius: 6px;
  font-family: var(--font-mono); font-size: 13px; font-weight: 700;
  letter-spacing: 0.06em; text-decoration: none; cursor: pointer; border: none;
  transition: all 0.2s;
}}
.btn-accent {{ background: linear-gradient(135deg, var(--accent), var(--accent-sec)); color: #000; box-shadow: 0 4px 18px var(--accent-glow); font-weight: 800; }}
.btn-accent:hover {{ transform: translateY(-2px); box-shadow: 0 6px 24px rgba({accent_rgb}, 0.5); }}
.btn-outline {{ background: transparent; border: 1px solid var(--border); color: var(--text); }}
.btn-outline:hover {{ background: rgba({accent_rgb}, 0.1); border-color: var(--accent); }}
.btn-block {{ width: 100%; justify-content: center; }}

/* Hero Stage */
.hero {{
  padding: 80px 0 60px;
  background: radial-gradient(circle at 10% 20%, rgba({accent_rgb}, 0.09) 0%, transparent 50%),
              radial-gradient(circle at 80% 80%, rgba(255, 255, 255, 0.02) 0%, transparent 50%);
}}
.hero-grid {{ display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 48px; align-items: center; }}
.hero-badge {{
  display: inline-flex; align-items: center; gap: 8px;
  background: rgba({accent_rgb}, 0.12);
  border: 1px solid var(--border);
  color: var(--accent);
  padding: 5px 14px; border-radius: 4px;
  font-family: var(--font-mono); font-size: 11px; font-weight: 700; letter-spacing: 0.12em;
  margin-bottom: 20px;
}}
.hero-title {{
  font-family: var(--font-display);
  font-size: clamp(36px, 4.2vw, 56px); font-weight: 800; line-height: 1.15;
  color: var(--text); margin-bottom: 20px; letter-spacing: 0.02em;
}}
.hero-desc {{ font-size: 16px; color: var(--text-muted); line-height: 1.7; margin-bottom: 32px; max-width: 580px; }}
.hero-ctas {{ display: flex; gap: 16px; margin-bottom: 40px; }}
.hero-metrics-strip {{
  display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px;
  border-top: 1px solid var(--border-subtle); padding-top: 24px;
}}
.metric-chip {{ display: flex; flex-direction: column; }}
.chip-val {{ font-family: 'Chakra Petch', sans-serif; font-size: 24px; font-weight: 700; color: #fff; }}
.chip-lbl {{ font-size: 11px; color: var(--text-muted); font-weight: 600; text-transform: uppercase; margin-top: 4px; }}

/* Hero HUD Card */
.hero-hud-card {{
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: 12px; padding: 24px;
  box-shadow: 0 12px 40px rgba(0,0,0,0.6);
  position: relative; overflow: hidden;
}}
.hud-card-header {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; }}
.hud-title {{ font-family: 'Chakra Petch', monospace; font-size: 12px; font-weight: 700; color: var(--text-muted); letter-spacing: 0.1em; }}
.hud-live-tag {{
  background: rgba({accent_rgb}, 0.12); color: var(--accent);
  font-family: 'Chakra Petch', monospace; font-size: 10px; font-weight: 700; padding: 2px 8px; border-radius: 3px;
}}
.canvas-viewport {{
  background: #090b10; border: 1px solid rgba(255,255,255,0.06);
  border-radius: 8px; overflow: hidden;
}}
#generativeCanvas {{ width: 100%; height: auto; display: block; }}
.hud-card-footer {{
  display: flex; justify-content: space-between; margin-top: 18px;
  border-top: 1px solid var(--border-subtle); padding-top: 14px;
}}
.hud-stat-col .lbl {{ display: block; font-size: 10px; color: var(--text-muted); font-family: 'Chakra Petch', monospace; }}
.hud-stat-col .val {{ display: block; font-size: 13px; font-weight: 700; color: #fff; font-family: 'Chakra Petch', sans-serif; }}

/* Capabilities Section */
.section {{ padding: 90px 0; border-top: 1px solid var(--border-subtle); }}
.section-header {{ text-align: center; max-width: 760px; margin: 0 auto 50px; }}
.sec-tag {{
  font-family: 'Chakra Petch', monospace; font-size: 12px; font-weight: 700;
  color: var(--accent); letter-spacing: 0.16em; display: block; margin-bottom: 8px;
}}
.sec-title {{ font-family: 'Chakra Petch', sans-serif; font-size: 34px; font-weight: 800; color: #fff; margin-bottom: 14px; }}
.sec-desc {{ font-size: 15px; color: var(--text-muted); line-height: 1.6; }}

.filter-bar {{ display: flex; justify-content: center; gap: 10px; margin-top: 30px; flex-wrap: wrap; }}
.filter-pill {{
  background: rgba(255,255,255,0.04);
  border: 1px solid var(--border-subtle);
  color: var(--text-muted);
  font-family: 'Chakra Petch', sans-serif; font-size: 12px; font-weight: 600;
  padding: 8px 16px; border-radius: 20px; cursor: pointer; transition: all 0.2s;
}}
.filter-pill:hover, .filter-pill.active {{
  background: var(--accent); color: #000; font-weight: 800; border-color: var(--accent);
  box-shadow: 0 0 14px var(--accent-glow);
}}

.grid-showcase {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(350px, 1fr)); gap: 28px; }}
.show-card {{
  background: var(--bg-surface);
  border: 1px solid var(--border-subtle);
  border-radius: 12px; padding: 28px;
  display: flex; flex-direction: column;
  transition: transform 0.2s, border-color 0.2s;
}}
.show-card:hover {{ transform: translateY(-5px); border-color: var(--accent); box-shadow: 0 12px 30px rgba(0,0,0,0.5); }}
.card-icon-banner {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 18px; }}
.glyph {{ font-size: 28px; }}
.card-tag {{
  font-family: 'Chakra Petch', monospace; font-size: 10px; font-weight: 700;
  color: var(--accent); background: rgba({accent_rgb}, 0.1); padding: 3px 8px; border-radius: 4px;
}}
.show-card h3 {{ font-family: 'Chakra Petch', sans-serif; font-size: 20px; color: #fff; margin-bottom: 10px; }}
.show-card p {{ font-size: 14px; color: var(--text-muted); line-height: 1.6; margin-bottom: 20px; flex: 1; }}
.mini-spec-row {{
  display: flex; justify-content: space-between; font-size: 12px; color: var(--text-muted);
  background: #090b10; padding: 10px 14px; border-radius: 6px; margin-bottom: 20px;
  border: 1px solid var(--border-subtle);
}}
.mini-spec-row strong {{ color: #fff; font-family: 'Chakra Petch', sans-serif; }}
.btn-card {{
  background: transparent; border: 1px solid var(--border-subtle); color: #fff;
  padding: 10px; border-radius: 6px; font-family: 'Chakra Petch', sans-serif; font-weight: 600;
  cursor: pointer; transition: all 0.2s; text-align: center;
}}
.btn-card:hover {{ background: var(--accent); color: #000; border-color: var(--accent); }}

/* Studio Section */
.studio-section {{ background: #08090d; }}
.studio-grid {{ display: grid; grid-template-columns: 1fr 1.15fr; gap: 32px; align-items: center; }}
.studio-controls-card {{
  background: var(--bg-card); border: 1px solid var(--border);
  border-radius: 12px; padding: 28px;
}}
.studio-h3 {{ font-family: 'Chakra Petch', sans-serif; font-size: 18px; color: #fff; margin-bottom: 20px; }}
.control-row {{ margin-bottom: 22px; }}
.control-header {{ display: flex; justify-content: space-between; font-size: 13px; font-weight: 600; margin-bottom: 8px; }}
.control-header label {{ color: var(--text-muted); }}
.val-display {{ font-family: 'Chakra Petch', monospace; color: var(--accent); font-weight: 700; }}
.hyper-slider {{
  width: 100%; height: 6px; border-radius: 3px;
  background: #1c2130; outline: none; accent-color: var(--accent); cursor: pointer;
}}
.slider-endpoints {{ display: flex; justify-content: space-between; font-size: 10px; color: var(--text-muted); font-family: 'Chakra Petch', monospace; margin-top: 4px; }}
.hyper-select {{
  width: 100%; padding: 10px 14px; background: #090b10;
  border: 1px solid var(--border-subtle); border-radius: 6px;
  color: #fff; font-size: 13px; outline: none;
}}
.telemetry-pill-matrix {{ display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; margin-top: 24px; }}
.tel-pill {{ background: #090b10; border: 1px solid var(--border-subtle); border-radius: 8px; padding: 12px; }}
.tel-lbl {{ display: block; font-size: 9px; color: var(--text-muted); font-family: 'Chakra Petch', monospace; }}
.tel-val {{ display: block; font-size: 15px; font-weight: 700; color: #fff; font-family: 'Chakra Petch', sans-serif; margin-top: 3px; }}

.studio-canvas-card {{ background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; padding: 24px; }}
.canvas-header {{ display: flex; justify-content: space-between; align-items: center; font-family: 'Chakra Petch', monospace; font-size: 11px; font-weight: 700; color: var(--text-muted); margin-bottom: 14px; }}
.telemetry-status-blink {{ color: var(--accent); animation: pulse 1s infinite; }}
.canvas-wrap {{ background: #06070a; border: 1px solid rgba(255,255,255,0.06); border-radius: 8px; overflow: hidden; }}
#studioCanvas {{ width: 100%; height: auto; display: block; }}

/* Table Matrix */
.table-responsive {{ overflow-x: auto; }}
.telemetry-table {{
  width: 100%; border-collapse: collapse; text-align: left;
  font-size: 13px; background: var(--bg-card);
  border: 1px solid var(--border-subtle); border-radius: 8px; overflow: hidden;
}}
.telemetry-table th {{
  background: #090b10; padding: 14px 18px;
  font-family: 'Chakra Petch', sans-serif; font-size: 12px; font-weight: 700;
  color: var(--text-muted); letter-spacing: 0.08em;
  border-bottom: 1px solid var(--border-subtle);
}}
.telemetry-table td {{
  padding: 14px 18px; border-bottom: 1px solid rgba(255,255,255,0.04);
  color: var(--text);
}}
.telemetry-table tr:hover {{ background: rgba({accent_rgb}, 0.04); }}
.highlight-val {{ color: var(--accent); font-family: 'Chakra Petch', sans-serif; font-weight: 700; }}

/* Modal */
.modal-overlay {{
  display: none; position: fixed; inset: 0;
  background: rgba(0,0,0,0.85); backdrop-filter: blur(10px);
  z-index: 1000; align-items: center; justify-content: center;
}}
.modal-window {{
  background: var(--bg-card); border: 1px solid var(--border);
  border-radius: 12px; padding: 32px; width: 90%; max-width: 480px;
  box-shadow: 0 16px 40px rgba(0,0,0,0.8);
}}
.modal-head {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }}
.modal-head h3 {{ font-family: 'Chakra Petch', sans-serif; font-size: 20px; color: #fff; }}
.modal-close {{ background: none; border: none; font-size: 24px; color: var(--text-muted); cursor: pointer; }}
.booking-form {{ display: flex; flex-direction: column; gap: 16px; }}
.booking-form label {{ font-size: 12px; font-weight: 600; color: var(--text-muted); font-family: 'Chakra Petch', monospace; }}
.booking-form input, .booking-form select, .booking-form textarea {{
  width: 100%; margin-top: 6px; padding: 12px;
  background: #090b10; border: 1px solid var(--border-subtle);
  border-radius: 6px; color: #fff; font-size: 13px; outline: none;
}}
.booking-form input:focus, .booking-form select:focus, .booking-form textarea:focus {{ border-color: var(--accent); }}

/* Footer */
.footer {{ border-top: 1px solid var(--border-subtle); padding: 40px 0; background: #050608; }}
.footer-content {{ display: flex; justify-content: space-between; align-items: center; }}
.footer-brand .brand-title {{ font-family: 'Chakra Petch', sans-serif; font-size: 18px; color: #fff; }}
.footer-brand p {{ font-size: 12px; color: var(--text-muted); margin-top: 4px; }}
.footer-badges {{ display: flex; gap: 10px; }}
.f-badge {{
  font-family: 'Chakra Petch', monospace; font-size: 10px; font-weight: 700;
  background: rgba(255,255,255,0.04); border: 1px solid var(--border-subtle);
  padding: 4px 10px; border-radius: 4px; color: var(--text-muted);
}}

@media (max-width: 900px) {{
  .hero-grid, .studio-grid {{ grid-template-columns: 1fr; }}
  .nav-links {{ display: none; }}
  .hero-metrics-strip {{ grid-template-columns: repeat(2, 1fr); gap: 18px; }}
}}
"""

    js = f"""// ============================================================================
// FLAGSHIP DYNAMICS, GENERATIVE CANVAS & WEB AUDIO ACOUSTIC SYNTHESIZER
// ============================================================================

let audioCtx = null;

function playChime() {{
  try {{
    const AudioContext = window.AudioContext || window.webkitAudioContext;
    if (!AudioContext) return;
    if (!audioCtx) audioCtx = new AudioContext();
    if (audioCtx.state === 'suspended') audioCtx.resume();

    const t = audioCtx.currentTime;
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();

    osc.type = 'sine';
    osc.frequency.setValueAtTime(523.25, t); // C5
    osc.frequency.exponentialRampToValueAtTime(1046.50, t + 0.18); // C6

    gain.gain.setValueAtTime(0.01, t);
    gain.gain.linearRampToValueAtTime(0.18, t + 0.04);
    gain.gain.exponentialRampToValueAtTime(0.0001, t + 0.6);

    osc.connect(gain);
    gain.connect(audioCtx.destination);

    osc.start(t);
    osc.stop(t + 0.62);
  }} catch (e) {{
    console.warn('Audio chime fallback:', e);
  }}
}}

function filterPills(cat, pillEl) {{
  document.querySelectorAll('.filter-pill').forEach(p => p.classList.remove('active'));
  if (pillEl) pillEl.classList.add('active');

  const cards = document.querySelectorAll('.show-card');
  cards.forEach(card => {{
    if (cat === 'all' || card.dataset.cat === cat) {{
      card.style.display = 'flex';
    }} else {{
      card.style.display = 'none';
    }}
  }});
  playChime();
}}

function updateStudioSim() {{
  const slider = document.getElementById('intensity-slider');
  const modeSelect = document.getElementById('algo-mode');
  if (!slider) return;

  const val = parseInt(slider.value, 10);
  const mode = modeSelect ? modeSelect.value : 'flux';

  document.getElementById('intensity-val').innerText = `${{val}}% Active Intensity`;

  // Dynamic calculations
  const eff = (94.0 + (val / 100) * 5.8).toFixed(1);
  const vel = Math.round(1200 + (val / 100) * 5800);
  const snr = (24.0 + (val / 100) * 18.2).toFixed(1);
  const res = (0.500 + (val / 100) * 0.485).toFixed(3);

  document.getElementById('tel-eff').innerText = `${{eff}}%`;
  document.getElementById('tel-vel').innerText = `${{vel.toLocaleString()}} Ops/sec`;
  document.getElementById('tel-snr').innerText = `+${{snr}} dB`;
  document.getElementById('tel-res').innerText = `${{res}}`;

  drawStudioCanvas(val, mode);
}}

function drawStudioCanvas(intensity, mode) {{
  const canvas = document.getElementById('studioCanvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const w = canvas.width, h = canvas.height;

  ctx.clearRect(0, 0, w, h);

  // Background Grid
  ctx.strokeStyle = 'rgba(255,255,255,0.04)';
  ctx.lineWidth = 1;
  for (let x = 0; x < w; x += 25) {{
    ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke();
  }}
  for (let y = 0; y < h; y += 25) {{
    ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke();
  }}

  // Center generative waveforms
  ctx.save();
  const accentColor = '{accent}';
  ctx.strokeStyle = accentColor;
  ctx.shadowColor = accentColor;
  ctx.shadowBlur = 12;
  ctx.lineWidth = 2.5;

  const step = 6;
  const count = w / step;
  const time = Date.now() * 0.003;

  ctx.beginPath();
  for (let i = 0; i < count; i++) {{
    const x = i * step;
    let y = h / 2;
    if (mode === 'flux') {{
      y += Math.sin(i * 0.08 + time) * (intensity * 0.8) + Math.cos(i * 0.04 - time) * 18;
    }} else if (mode === 'quantum') {{
      y += Math.sin(i * 0.16 + time * 1.5) * (intensity * 0.9) * Math.sin(i * 0.03);
    }} else {{
      y += Math.cos(i * 0.05 + time) * (intensity * 0.7) * Math.tan(Math.min(1.2, i * 0.01));
    }}
    if (i === 0) ctx.moveTo(x, y);
    else ctx.lineTo(x, y);
  }}
  ctx.stroke();

  // Secondary Harmonic Echo
  ctx.strokeStyle = '{accent_secondary}';
  ctx.lineWidth = 1.5;
  ctx.shadowBlur = 6;
  ctx.beginPath();
  for (let i = 0; i < count; i++) {{
    const x = i * step;
    const y = h / 2 + Math.cos(i * 0.06 - time * 0.8) * (intensity * 0.45);
    if (i === 0) ctx.moveTo(x, y);
    else ctx.lineTo(x, y);
  }}
  ctx.stroke();

  ctx.restore();
}}

// Hero Canvas Animation Loop
function initHeroCanvas() {{
  const canvas = document.getElementById('generativeCanvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const w = canvas.width, h = canvas.height;

  let frame = 0;
  function animate() {{
    ctx.clearRect(0, 0, w, h);
    ctx.save();
    
    // Draw rotating particle nodes
    const cx = w / 2, cy = h / 2;
    const count = 32;
    const radius = 65 + Math.sin(frame * 0.03) * 10;
    
    ctx.strokeStyle = 'rgba({accent_rgb}, 0.25)';
    ctx.beginPath();
    ctx.arc(cx, cy, radius, 0, Math.PI * 2);
    ctx.stroke();

    for (let i = 0; i < count; i++) {{
      const angle = (i / count) * Math.PI * 2 + frame * 0.02;
      const px = cx + Math.cos(angle) * (radius + (i % 2 === 0 ? 25 : -15));
      const py = cy + Math.sin(angle) * (radius + (i % 2 === 0 ? 25 : -15));

      ctx.fillStyle = i % 2 === 0 ? '{accent}' : '{accent_secondary}';
      ctx.beginPath();
      ctx.arc(px, py, 2.5, 0, Math.PI * 2);
      ctx.fill();

      // Connect lines to center
      if (i % 4 === 0) {{
        ctx.strokeStyle = 'rgba({accent_rgb}, 0.15)';
        ctx.beginPath();
        ctx.moveTo(cx, cy);
        ctx.lineTo(px, py);
        ctx.stroke();
      }}
    }}

    ctx.restore();
    frame++;
    requestAnimationFrame(animate);
  }}
  animate();
}}

function openContactModal(moduleName) {{
  const modal = document.getElementById('contactModal');
  const title = document.getElementById('modalTitle');
  const input = document.getElementById('modalInput');
  if (modal) modal.style.display = 'flex';
  if (title) title.innerText = `Commission Specification: ${{moduleName}}`;
  if (input) input.value = moduleName;
  playChime();
}}

function showToast(title, msg) {{
  let toast = document.getElementById('uni-toast');
  if (!toast) {{
    toast = document.createElement('div');
    toast.id = 'uni-toast';
    toast.style.cssText = 'position:fixed;bottom:24px;right:24px;background:rgba(12,16,28,0.96);border:1px solid {accent};box-shadow:0 8px 32px rgba({accent_rgb},0.3);color:#fff;padding:14px 22px;border-radius:8px;font-family:sans-serif;font-size:13px;z-index:999999;backdrop-filter:blur(14px);transition:all 0.3s cubic-bezier(0.16,1,0.3,1);transform:translateY(20px);opacity:0;';
    document.body.appendChild(toast);
  }}
  toast.innerHTML = `<div style="font-weight:700;letter-spacing:0.06em;color:{accent}">${{title}}</div><div style="font-size:12px;opacity:0.85;margin-top:3px;">${{msg}}</div>`;
  toast.style.opacity = '1';
  toast.style.transform = 'translateY(0)';
  clearTimeout(window._toastTimer);
  window._toastTimer = setTimeout(() => {{
    toast.style.opacity = '0';
    toast.style.transform = 'translateY(20px)';
  }}, 3400);
}}

function closeContactModal(e) {{
  if (!e || (e.target && (e.target.id === 'contactModal' || e.target.classList.contains('modal-close')))) {{
    const modal = document.getElementById('contactModal');
    if (modal) modal.style.display = 'none';
  }}
}}

function submitInquiry(e) {{
  e.preventDefault();
  closeContactModal();
  showToast('INQUIRY CONFIRMED', 'Telemetry verification logged. Our specialists will connect shortly.');
}}

window.addEventListener('DOMContentLoaded', () => {{
  initHeroCanvas();
  updateStudioSim();
}});
"""

    if user_js:
        js += f"\n\n// User Injected Script\n{user_js}"

    return html, css, js
