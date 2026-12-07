"""Exotic Supercars & Hypercars Showcase Engine.

Provides an ultra-high-performance bespoke web architecture for exotic cars,
hypercars, and supercars (Bugatti, Koenigsegg, Pagani, Ferrari, Lamborghini, McLaren).
Includes:
- Dynamic dark aerodynamic carbon-fiber styling
- Verified inline vector silhouettes and zero-broken-image guarantees
- Live interactive Web Audio API engine rev synthesizer (V8/V10/V12/W16)
- Apex cornering & dynamic 'side turns' telemetry simulator with real-time lateral G-meter
- Head-to-head engineering performance benchmark matrix
"""

import re


def build_hypercars_site(name: str, title: str, desc: str, user_js: str = "") -> tuple[str, str, str]:
    brand = title.split(" - ")[0].replace("Welcome to ", "").strip()
    brand = re.sub(r"^(?:for\s+me\s+named\s+|me\s+named\s+|named\s+|called\s+)", "", brand, flags=re.IGNORECASE).strip()
    if not any(k in brand.lower() for k in ("hypercar", "supercar", "motors", "apex", "vault", "atelier", "cars", "racing")):
        brand = f"{brand} Hypercars"

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} | Apex Hypercar Vault & Telemetry</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Chakra+Petch:ital,wght@0,400;0,600;0,700;1,700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <!-- Top Performance Telemetry Bar -->
  <div class="top-bar">
    <div class="container top-bar-flex">
      <div class="top-status">
        <span class="pulse-dot"></span>
        <span>AERODYNAMIC TELEMETRY ACTIVE &bull; MONOCOQUE CHASSIS SPEC &bull; ZERO DRAG COEFFICIENT</span>
      </div>
      <div class="audio-engine-status">
        <span class="engine-icon">🔊</span>
        <span>WEB AUDIO V8/V10/V12 SOUND SYNTHESIZER READY</span>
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
          <span class="brand-sub">EXOTIC APEX ATELIER</span>
        </div>
      </a>
      <nav class="nav-links">
        <a href="#fleet">Hypercar Fleet</a>
        <a href="#cornering">Side Turns &amp; Telemetry</a>
        <a href="#bench">Performance Matrix</a>
      </nav>
      <button class="btn btn-apex" onclick="openTrackModal('General Allocation')">Book Track Session &rarr;</button>
    </div>
  </header>

  <!-- Hero Stage -->
  <section class="hero">
    <div class="container hero-grid">
      <div class="hero-info">
        <div class="hero-badge">
          <span class="badge-icon">&block;</span>
          <span>THE PINNACLE OF LATERAL DYNAMICS &amp; RAW HORSEPOWER</span>
        </div>
        <h1 class="hero-title">THE APEX HYPERCAR VAULT.</h1>
        <p class="hero-desc">{desc or 'Engineered for extreme downforce, active torque-vectoring side turns, and uncompromised terminal velocity. Explore iconic engineering masterpieces from Bugatti, Koenigsegg, Pagani, Ferrari, Lamborghini, and McLaren.'}</p>
        <div class="hero-ctas">
          <a href="#fleet" class="btn btn-primary">Explore Hypercars &darr;</a>
          <a href="#cornering" class="btn btn-outline">&Delta; Cornering Dynamics Lab</a>
        </div>
        <div class="hero-metrics-strip">
          <div class="metric-chip">
            <span class="chip-val">1,600 <small>HP</small></span>
            <span class="chip-lbl">Peak Powertrain</span>
          </div>
          <div class="metric-chip">
            <span class="chip-val">330+ <small>MPH</small></span>
            <span class="chip-lbl">Terminal Velocity</span>
          </div>
          <div class="metric-chip">
            <span class="chip-val">2.0 <small>SEC</small></span>
            <span class="chip-lbl">0-60 Acceleration</span>
          </div>
          <div class="metric-chip">
            <span class="chip-val">1.85 <small>G</small></span>
            <span class="chip-lbl">Max Lateral Apex Grip</span>
          </div>
        </div>
      </div>

      <!-- Hero Visual Vector HUD -->
      <div class="hero-hud-card">
        <div class="hud-card-header">
          <span class="hud-title">AERO APEX VISUALIZER</span>
          <span class="hud-live-tag">LIVE 60 FPS</span>
        </div>
        <div class="silhouette-frame">
          <svg class="hypercar-vector-hero" viewBox="0 0 600 240" fill="none" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <linearGradient id="carGrad" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" stop-color="#ff3b30" />
                <stop offset="50%" stop-color="#ff9500" />
                <stop offset="100%" stop-color="#00e5ff" />
              </linearGradient>
              <linearGradient id="glowGrad" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" stop-color="rgba(255,59,48,0.4)" />
                <stop offset="100%" stop-color="transparent" />
              </linearGradient>
            </defs>
            <ellipse cx="300" cy="205" rx="260" ry="16" fill="url(#glowGrad)" />
            <path d="M20 180 Q 140 170 240 150 T 480 140 T 580 145" stroke="rgba(0,229,255,0.4)" stroke-width="2" stroke-dasharray="6 4" />
            <path d="M10 195 Q 160 185 280 170 T 500 160 T 590 170" stroke="rgba(255,59,48,0.5)" stroke-width="1.5" />
            <path d="M60 185 L 120 185 Q 160 185 180 165 L 220 140 Q 280 110 380 115 L 450 145 Q 490 165 520 180 L 550 185 L 560 165 Q 550 145 520 135 L 480 128 L 515 95 L 460 98 L 435 120 Q 350 100 250 120 L 150 150 Q 90 160 60 185 Z" fill="#161922" stroke="url(#carGrad)" stroke-width="3" />
            <path d="M230 135 Q 280 112 360 116 L 420 140 Q 360 132 280 135 Z" fill="rgba(0, 229, 255, 0.25)" stroke="#00e5ff" stroke-width="1.5" />
            <path d="M480 92 L 545 88 L 540 98 L 475 102 Z" fill="#ff3b30" />
            <line x1="495" y1="102" x2="495" y2="130" stroke="#ff3b30" stroke-width="2" />
            <line x1="530" y1="98" x2="530" y2="132" stroke="#ff3b30" stroke-width="2" />
            <circle cx="145" cy="185" r="34" fill="#0c0d12" stroke="#333" stroke-width="4" />
            <circle cx="145" cy="185" r="22" fill="#1a1d26" stroke="#ff3b30" stroke-width="2" />
            <circle cx="475" cy="185" r="34" fill="#0c0d12" stroke="#333" stroke-width="4" />
            <circle cx="475" cy="185" r="22" fill="#1a1d26" stroke="#ff9500" stroke-width="2" />
            <polygon points="60,182 10,170 10,195" fill="rgba(0,229,255,0.35)" />
          </svg>
        </div>
        <div class="hud-card-footer">
          <div class="hud-stat-col">
            <span class="lbl">AERO DOWNFORCE</span>
            <span class="val">1,000 KG @ 250 KM/H</span>
          </div>
          <div class="hud-stat-col">
            <span class="lbl">DRAG COEFFICIENT</span>
            <span class="val">0.278 Cd ULTRA-SLIP</span>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- Hypercar Fleet Section -->
  <section class="section" id="fleet">
    <div class="container">
      <div class="section-header">
        <span class="sec-tag">&block; CURATED EXOTIC FLEET</span>
        <h2 class="sec-title">THE SIX TITANS OF HYPERCAR MOTORING</h2>
        <p class="sec-desc">Engineered without compromise. Each vehicle in the vault represents the absolute zenith of internal combustion, forced induction, and hybrid propulsion.</p>
        
        <div class="filter-bar">
          <button class="filter-pill active" onclick="filterFleet('all', this)">All Hypercars</button>
          <button class="filter-pill" onclick="filterFleet('w16', this)">W16 Quad-Turbo</button>
          <button class="filter-pill" onclick="filterFleet('v8', this)">Twin-Turbo V8</button>
          <button class="filter-pill" onclick="filterFleet('v12', this)">V12 Masterpieces</button>
          <button class="filter-pill" onclick="filterFleet('hybrid', this)">High-Output Hybrid</button>
        </div>
      </div>

      <div class="fleet-grid">
        <!-- 1. Bugatti Chiron Super Sport 300+ -->
        <div class="car-card" data-category="w16" data-sound="w16">
          <div class="card-media">
            <div class="car-silhouette-bg bugatti-bg">
              <span class="marque-watermark">BUGATTI</span>
              <div class="car-badge-pill">QUAD-TURBO W16</div>
            </div>
          </div>
          <div class="card-content">
            <div class="car-meta-top">
              <span class="car-marque">BUGATTI &bull; MOLSHEIM</span>
              <span class="car-year">2024 SPEC</span>
            </div>
            <h3 class="car-name">Chiron Super Sport 300+</h3>
            <p class="car-bio">The legendary French speed record breaker. 8.0-liter W16 engine with four enlarged turbochargers and lengthened aerodynamic carbon longtail bodywork.</p>
            
            <div class="specs-grid">
              <div class="spec-cell">
                <span class="spec-label">OUTPUT</span>
                <span class="spec-value">1,577 HP</span>
              </div>
              <div class="spec-cell">
                <span class="spec-label">0-60 MPH</span>
                <span class="spec-value">2.3 SEC</span>
              </div>
              <div class="spec-cell">
                <span class="spec-label">TOP SPEED</span>
                <span class="spec-value">304.7 MPH</span>
              </div>
              <div class="spec-cell">
                <span class="spec-label">LATERAL G</span>
                <span class="spec-value">1.55 G</span>
              </div>
            </div>

            <div class="card-actions">
              <button class="btn-rev" onclick="playEngineSound('w16', this)">
                <span class="rev-icon">🔊</span> Rev W16 Engine
              </button>
              <button class="btn-details" onclick="openTrackModal('Bugatti Chiron Super Sport 300+')">Reserve Track</button>
            </div>
          </div>
        </div>

        <!-- 2. Koenigsegg Jesko Absolut -->
        <div class="car-card" data-category="v8" data-sound="v8">
          <div class="card-media">
            <div class="car-silhouette-bg koenigsegg-bg">
              <span class="marque-watermark">KOENIGSEGG</span>
              <div class="car-badge-pill">TWIN-TURBO FLAT-PLANE V8</div>
            </div>
          </div>
          <div class="card-content">
            <div class="car-meta-top">
              <span class="car-marque">KOENIGSEGG &bull; &Auml;NGELHOLM</span>
              <span class="car-year">2025 SPEC</span>
            </div>
            <h3 class="car-name">Jesko Absolut</h3>
            <p class="car-bio">The fastest Koenigsegg that will ever be made. Equipped with the revolutionary Light Speed Transmission (LST) and 180-degree flat-plane crankshaft.</p>
            
            <div class="specs-grid">
              <div class="spec-cell">
                <span class="spec-label">OUTPUT (E85)</span>
                <span class="spec-value">1,600 HP</span>
              </div>
              <div class="spec-cell">
                <span class="spec-label">0-60 MPH</span>
                <span class="spec-value">2.1 SEC</span>
              </div>
              <div class="spec-cell">
                <span class="spec-label">TOP SPEED</span>
                <span class="spec-value">330+ MPH</span>
              </div>
              <div class="spec-cell">
                <span class="spec-label">LATERAL G</span>
                <span class="spec-value">1.60 G</span>
              </div>
            </div>

            <div class="card-actions">
              <button class="btn-rev" onclick="playEngineSound('v8', this)">
                <span class="rev-icon">🔊</span> Rev V8 Engine
              </button>
              <button class="btn-details" onclick="openTrackModal('Koenigsegg Jesko Absolut')">Reserve Track</button>
            </div>
          </div>
        </div>

        <!-- 3. Pagani Utopia -->
        <div class="car-card" data-category="v12" data-sound="v12">
          <div class="card-media">
            <div class="car-silhouette-bg pagani-bg">
              <span class="marque-watermark">PAGANI</span>
              <div class="car-badge-pill">TWIN-TURBO AMG V12</div>
            </div>
          </div>
          <div class="card-content">
            <div class="car-meta-top">
              <span class="car-marque">PAGANI &bull; SAN CESARIO</span>
              <span class="car-year">PURE MANUAL</span>
            </div>
            <h3 class="car-name">Pagani Utopia</h3>
            <p class="car-bio">Art on wheels. Powered by a bespoke 6.0L Mercedes-AMG 60-degree V12, mated to an open-gate 7-speed manual gearbox with Carbo-Titanium monocoque.</p>
            
            <div class="specs-grid">
              <div class="spec-cell">
                <span class="spec-label">OUTPUT</span>
                <span class="spec-value">864 HP</span>
              </div>
              <div class="spec-cell">
                <span class="spec-label">TORQUE</span>
                <span class="spec-value">1,100 NM</span>
              </div>
              <div class="spec-cell">
                <span class="spec-label">WEIGHT</span>
                <span class="spec-value">1,280 KG</span>
              </div>
              <div class="spec-cell">
                <span class="spec-label">TRANSMISSION</span>
                <span class="spec-value">7-SPD MANUAL</span>
              </div>
            </div>

            <div class="card-actions">
              <button class="btn-rev" onclick="playEngineSound('v12', this)">
                <span class="rev-icon">🔊</span> Rev V12 Engine
              </button>
              <button class="btn-details" onclick="openTrackModal('Pagani Utopia')">Reserve Track</button>
            </div>
          </div>
        </div>

        <!-- 4. Ferrari SF90 XX Stradale -->
        <div class="car-card" data-category="hybrid" data-sound="v8_hybrid">
          <div class="card-media">
            <div class="car-silhouette-bg ferrari-bg">
              <span class="marque-watermark">FERRARI</span>
              <div class="car-badge-pill">PHEV TWIN-TURBO V8</div>
            </div>
          </div>
          <div class="card-content">
            <div class="car-meta-top">
              <span class="car-marque">FERRARI &bull; MARANELLO</span>
              <span class="car-year">XX PROGRAM</span>
            </div>
            <h3 class="car-name">SF90 XX Stradale</h3>
            <p class="car-bio">Ferrari's road-legal XX homologation special. Fixed carbon rear wing, shut-off Gurney active flap, and 3 electric motors providing blistering torque-fill.</p>
            
            <div class="specs-grid">
              <div class="spec-cell">
                <span class="spec-label">OUTPUT</span>
                <span class="spec-value">1,016 HP</span>
              </div>
              <div class="spec-cell">
                <span class="spec-label">0-60 MPH</span>
                <span class="spec-value">2.0 SEC</span>
              </div>
              <div class="spec-cell">
                <span class="spec-label">DOWNFORCE</span>
                <span class="spec-value">530 KG</span>
              </div>
              <div class="spec-cell">
                <span class="spec-label">LATERAL G</span>
                <span class="spec-value">1.65 G</span>
              </div>
            </div>

            <div class="card-actions">
              <button class="btn-rev" onclick="playEngineSound('v8_hybrid', this)">
                <span class="rev-icon">🔊</span> Rev Hybrid V8
              </button>
              <button class="btn-details" onclick="openTrackModal('Ferrari SF90 XX Stradale')">Reserve Track</button>
            </div>
          </div>
        </div>

        <!-- 5. Lamborghini Revuelto -->
        <div class="car-card" data-category="hybrid" data-sound="v12_na">
          <div class="card-media">
            <div class="car-silhouette-bg lambo-bg">
              <span class="marque-watermark">LAMBORGHINI</span>
              <div class="car-badge-pill">NATURALLY ASPIRATED V12 HPEV</div>
            </div>
          </div>
          <div class="card-content">
            <div class="car-meta-top">
              <span class="car-marque">LAMBORGHINI &bull; SANT'AGATA</span>
              <span class="car-year">9,500 RPM REDLINE</span>
            </div>
            <h3 class="car-name">Revuelto</h3>
            <p class="car-bio">The High Performance Electrified Vehicle (HPEV). A naturally aspirated 6.5L V12 spinning to 9,500 RPM paired with 3 axial-flux motors and e-AWD torque vectoring.</p>
            
            <div class="specs-grid">
              <div class="spec-cell">
                <span class="spec-label">OUTPUT</span>
                <span class="spec-value">1,001 HP</span>
              </div>
              <div class="spec-cell">
                <span class="spec-label">0-60 MPH</span>
                <span class="spec-value">2.4 SEC</span>
              </div>
              <div class="spec-cell">
                <span class="spec-label">REDLINE</span>
                <span class="spec-value">9,500 RPM</span>
              </div>
              <div class="spec-cell">
                <span class="spec-label">DRIVETRAIN</span>
                <span class="spec-value">e-AWD VECTOR</span>
              </div>
            </div>

            <div class="card-actions">
              <button class="btn-rev" onclick="playEngineSound('v12_na', this)">
                <span class="rev-icon">🔊</span> Rev NA V12 Engine
              </button>
              <button class="btn-details" onclick="openTrackModal('Lamborghini Revuelto')">Reserve Track</button>
            </div>
          </div>
        </div>

        <!-- 6. McLaren Senna GTR -->
        <div class="car-card" data-category="v8" data-sound="v8">
          <div class="card-media">
            <div class="car-silhouette-bg mclaren-bg">
              <span class="marque-watermark">MCLAREN</span>
              <div class="car-badge-pill">M840TR TWIN-TURBO V8</div>
            </div>
          </div>
          <div class="card-content">
            <div class="car-meta-top">
              <span class="car-marque">MCLAREN &bull; WOKING</span>
              <span class="car-year">TRACK WEAPON</span>
            </div>
            <h3 class="car-name">Senna GTR</h3>
            <p class="car-bio">Unshackled from all road and racing regulations. Generating an astounding 1,000 kg of downforce with pure lateral cornering G-loads that defy physics.</p>
            
            <div class="specs-grid">
              <div class="spec-cell">
                <span class="spec-label">OUTPUT</span>
                <span class="spec-value">814 HP</span>
              </div>
              <div class="spec-cell">
                <span class="spec-label">DOWNFORCE</span>
                <span class="spec-value">1,000 KG</span>
              </div>
              <div class="spec-cell">
                <span class="spec-label">WEIGHT</span>
                <span class="spec-value">1,188 KG</span>
              </div>
              <div class="spec-cell">
                <span class="spec-label">APEX CORNERING</span>
                <span class="spec-value">1.80 G</span>
              </div>
            </div>

            <div class="card-actions">
              <button class="btn-rev" onclick="playEngineSound('v8', this)">
                <span class="rev-icon">🔊</span> Rev Twin-Turbo V8
              </button>
              <button class="btn-details" onclick="openTrackModal('McLaren Senna GTR')">Reserve Track</button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- Interactive Apex Handling & Side Turns Studio -->
  <section class="section cornering-section" id="cornering">
    <div class="container">
      <div class="section-header">
        <span class="sec-tag">&Delta; DYNAMICS &amp; LATERAL HANDLING</span>
        <h2 class="sec-title">DYNAMIC APEX CORNERING &amp; &ldquo;SIDE TURNS&rdquo; LAB</h2>
        <p class="sec-desc">Fine-tune steering lock, entry speed, and aerodynamic flap angles. Observe real-time torque vectoring differentials, apex lateral Gs, and drift slip dynamics through sharp chicanes and sweepers.</p>
      </div>

      <div class="cornering-grid">
        <!-- Left: Interactive Controls -->
        <div class="cornering-controls-card">
          <h3 class="card-h3">Apex Telemetry Configuration</h3>
          
          <div class="control-row">
            <div class="control-header">
              <label for="steer-slider">Steering Angle / Turn Direction</label>
              <span class="val-display" id="steer-val">0&deg; Neutral</span>
            </div>
            <input type="range" id="steer-slider" min="-45" max="45" value="0" class="hyper-slider" oninput="updateCorneringSim()">
            <div class="slider-endpoints">
              <span>&larr; Left Hairpin (-45&deg;)</span>
              <span>Center</span>
              <span>Right Sweeper (+45&deg;) &rarr;</span>
            </div>
          </div>

          <div class="control-row">
            <div class="control-header">
              <label for="speed-slider">Corner Entry Speed</label>
              <span class="val-display" id="speed-val">120 MPH</span>
            </div>
            <input type="range" id="speed-slider" min="50" max="210" value="120" class="hyper-slider" oninput="updateCorneringSim()">
            <div class="slider-endpoints">
              <span>50 MPH (Slow In)</span>
              <span>130 MPH (Apex)</span>
              <span>210 MPH (High-Speed Kink)</span>
            </div>
          </div>

          <div class="control-row">
            <div class="control-header">
              <label for="aero-mode">Active Aero Wing Strategy</label>
              <span class="val-display" id="aero-val">Dynamic Auto-Flap</span>
            </div>
            <select id="aero-mode" class="hyper-select" onchange="updateCorneringSim()">
              <option value="auto">Dynamic High-Downforce Auto-Flap</option>
              <option value="drs">DRS Low-Drag (Max Speed Straight)</option>
              <option value="airbrake">Maximum Lateral Airbrake 45&deg;</option>
            </select>
          </div>

          <div class="telemetry-pill-matrix">
            <div class="tel-pill">
              <span class="tel-lbl">LATERAL G-FORCE</span>
              <span class="tel-val" id="tel-g">0.00 G</span>
            </div>
            <div class="tel-pill">
              <span class="tel-lbl">TORQUE VECTORING BIAS</span>
              <span class="tel-val" id="tel-diff">50/50 Neutral</span>
            </div>
            <div class="tel-pill">
              <span class="tel-lbl">WING FLAP ANGLE</span>
              <span class="tel-val" id="tel-wing">14&deg; Cruise</span>
            </div>
            <div class="tel-pill">
              <span class="tel-lbl">SLIP &amp; DRIFT ANGLE</span>
              <span class="tel-val" id="tel-slip">0.0&deg; Full Grip</span>
            </div>
          </div>
        </div>

        <!-- Right: Real-Time Apex Track Canvas -->
        <div class="cornering-canvas-card">
          <div class="canvas-header">
            <span>REAL-TIME APEX CORNERING VECTOR VISUALIZER</span>
            <span class="telemetry-status-blink">&bull; DUAL-AXIS ACCELEROMETER</span>
          </div>
          <div class="canvas-wrap">
            <canvas id="corneringCanvas" width="540" height="360"></canvas>
          </div>
          <div class="canvas-footer">
            <div class="foot-indicator">
              <span class="indicator-dot dot-cyan"></span>
              <span>Apex Racing Line</span>
            </div>
            <div class="foot-indicator">
              <span class="indicator-dot dot-orange"></span>
              <span>Chassis Yaw Angle</span>
            </div>
            <div class="foot-indicator">
              <span class="indicator-dot dot-red"></span>
              <span>Lateral G Vector</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- Performance Comparison Matrix -->
  <section class="section" id="bench">
    <div class="container">
      <div class="section-header">
        <span class="sec-tag">&block; ENGINEERING BENCHMARK</span>
        <h2 class="sec-title">HEAD-TO-HEAD HYPERCAR TELEMETRY MATRIX</h2>
        <p class="sec-desc">Direct comparison across power outputs, power-to-weight ratios, braking distances, and track records.</p>
      </div>

      <div class="table-responsive">
        <table class="telemetry-table">
          <thead>
            <tr>
              <th>Marque &amp; Model</th>
              <th>Powertrain</th>
              <th>Output</th>
              <th>0-60 MPH</th>
              <th>Top Speed</th>
              <th>Downforce</th>
              <th>Apex Lateral G</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Bugatti Chiron Super Sport 300+</strong></td>
              <td>8.0L Quad-Turbo W16</td>
              <td class="highlight-val">1,577 HP</td>
              <td>2.3 s</td>
              <td class="highlight-val">304.7 MPH</td>
              <td>450 kg</td>
              <td>1.55 G</td>
            </tr>
            <tr>
              <td><strong>Koenigsegg Jesko Absolut</strong></td>
              <td>5.0L Twin-Turbo Flat-V8</td>
              <td class="highlight-val">1,600 HP</td>
              <td>2.1 s</td>
              <td class="highlight-val">330+ MPH</td>
              <td>150 kg (Low Drag)</td>
              <td>1.60 G</td>
            </tr>
            <tr>
              <td><strong>Pagani Utopia</strong></td>
              <td>6.0L Twin-Turbo AMG V12</td>
              <td>864 HP</td>
              <td>2.6 s</td>
              <td>220 MPH</td>
              <td>Active Wing Flaps</td>
              <td>1.50 G</td>
            </tr>
            <tr>
              <td><strong>Ferrari SF90 XX Stradale</strong></td>
              <td>4.0L V8 Twin-Turbo PHEV</td>
              <td>1,016 HP</td>
              <td class="highlight-val">2.0 s</td>
              <td>200 MPH</td>
              <td>530 kg @ 250 km/h</td>
              <td>1.65 G</td>
            </tr>
            <tr>
              <td><strong>Lamborghini Revuelto</strong></td>
              <td>6.5L NA V12 + 3 E-Motors</td>
              <td>1,001 HP</td>
              <td>2.4 s</td>
              <td>217 MPH</td>
              <td>e-Torque AWD</td>
              <td>1.58 G</td>
            </tr>
            <tr>
              <td><strong>McLaren Senna GTR</strong></td>
              <td>4.0L Twin-Turbo V8</td>
              <td>814 HP</td>
              <td>2.5 s</td>
              <td>208 MPH</td>
              <td class="highlight-val">1,000 kg</td>
              <td class="highlight-val">1.80 G</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- Track Allocation & Inquiry Modal -->
  <div class="modal-overlay" id="trackModal" onclick="closeTrackModal(event)">
    <div class="modal-window">
      <div class="modal-head">
        <h3 id="modalCarTitle">Reserve Track Test Session</h3>
        <button class="modal-close" onclick="closeTrackModal()">&times;</button>
      </div>
      <form class="booking-form" onsubmit="submitTrackBooking(event)">
        <label>Pilot Full Name
          <input type="text" placeholder="Nandan Sai" required>
        </label>
        <label>Contact Phone
          <input type="tel" placeholder="+1 (555) 839-2041" required>
        </label>
        <label>Selected Hypercar Model
          <input type="text" id="modalCarInput" readonly>
        </label>
        <label>FIA Circuit Location
          <select required>
            <option>Circuit de Spa-Francorchamps (Belgium)</option>
            <option>N&uuml;rburgring Nordschleife (Germany)</option>
            <option>Laguna Seca WeatherTech Raceway (USA)</option>
            <option>Silverstone Circuit (UK)</option>
          </select>
        </label>
        <button type="submit" class="btn btn-primary btn-block">Confirm Track Allocation &rarr;</button>
      </form>
    </div>
  </div>

  <!-- Footer -->
  <footer class="footer">
    <div class="container footer-content">
      <div class="footer-brand">
        <span class="brand-title">{brand.upper()}</span>
        <p>Apex Autonomous Motoring &bull; Engineered by Reo &bull; FIA Telemetry Standard &bull; All Rights Reserved &copy; 2026</p>
      </div>
      <div class="footer-badges">
        <span class="f-badge">CARBON FIBER MONOCOQUE</span>
        <span class="f-badge">TITANIUM APEX EXHAUST</span>
        <span class="f-badge">ACTIVE DOWNFORCE</span>
      </div>
    </div>
  </footer>

  <script src="script.js"></script>
</body>
</html>"""

    css = """/* Hypercars & Supercars Apex Architecture */
:root {
  --bg: #07080b;
  --bg-surface: #0e1017;
  --bg-card: #131722;
  --accent-red: #ff3b30;
  --accent-orange: #ff9500;
  --accent-cyan: #00e5ff;
  --accent-glow: rgba(255, 59, 48, 0.4);
  --text: #f8fafc;
  --text-muted: #8e99a8;
  --border: rgba(255, 59, 48, 0.25);
  --border-subtle: rgba(255, 255, 255, 0.08);
}

* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  background: var(--bg);
  color: var(--text);
  font-family: 'Plus Jakarta Sans', -apple-system, sans-serif;
  line-height: 1.6;
  overflow-x: hidden;
}

.container { max-width: 1240px; margin: 0 auto; padding: 0 24px; }

/* Top Telemetry Banner */
.top-bar {
  background: #090a0f;
  border-bottom: 1px solid var(--border-subtle);
  padding: 8px 0;
  font-family: 'Chakra Petch', monospace;
  font-size: 11px;
  letter-spacing: 0.12em;
}
.top-bar-flex { display: flex; justify-content: space-between; align-items: center; }
.top-status { display: flex; align-items: center; gap: 8px; color: var(--text-muted); }
.pulse-dot {
  width: 6px; height: 6px; border-radius: 50%;
  background: var(--accent-red);
  box-shadow: 0 0 8px var(--accent-red);
  animation: pulse 1.6s infinite;
}
@keyframes pulse {
  0%, 100% { transform: scale(1); opacity: 1; }
  50% { transform: scale(1.4); opacity: 0.4; }
}
.audio-engine-status { color: var(--accent-cyan); font-weight: 700; display: flex; align-items: center; gap: 6px; }

/* Navigation */
.navbar {
  position: sticky; top: 0;
  background: rgba(7, 8, 11, 0.94);
  backdrop-filter: blur(16px);
  border-bottom: 1px solid var(--border);
  padding: 16px 0;
  z-index: 100;
}
.nav-box { display: flex; justify-content: space-between; align-items: center; }
.brand-logo { display: flex; align-items: center; gap: 12px; text-decoration: none; }
.logo-crest {
  background: linear-gradient(135deg, var(--accent-red), var(--accent-orange));
  color: #000; font-size: 20px; font-weight: 800;
  width: 38px; height: 38px; border-radius: 8px;
  display: flex; align-items: center; justify-content: center;
  box-shadow: 0 0 16px var(--accent-glow);
}
.brand-title {
  font-family: 'Chakra Petch', sans-serif;
  font-size: 20px; font-weight: 700; color: #fff;
  letter-spacing: 0.08em; display: block;
}
.brand-sub { font-size: 9px; color: var(--accent-cyan); letter-spacing: 0.2em; font-weight: 700; }
.nav-links { display: flex; gap: 26px; }
.nav-links a {
  color: var(--text-muted); text-decoration: none; font-size: 13px; font-weight: 600;
  font-family: 'Chakra Petch', sans-serif; letter-spacing: 0.06em;
  transition: color 0.2s;
}
.nav-links a:hover { color: var(--accent-red); }

/* Buttons */
.btn {
  display: inline-flex; align-items: center; gap: 8px;
  padding: 12px 24px; border-radius: 6px;
  font-family: 'Chakra Petch', sans-serif; font-size: 13px; font-weight: 700;
  letter-spacing: 0.06em; text-decoration: none; cursor: pointer; border: none;
  transition: all 0.2s;
}
.btn-primary { background: linear-gradient(135deg, var(--accent-red), #d62b21); color: #fff; box-shadow: 0 4px 18px var(--accent-glow); }
.btn-primary:hover { transform: translateY(-2px); box-shadow: 0 6px 24px rgba(255,59,48,0.6); }
.btn-apex { background: var(--accent-cyan); color: #07080b; }
.btn-apex:hover { background: #fff; transform: translateY(-2px); }
.btn-outline { background: transparent; border: 1px solid var(--border); color: #fff; }
.btn-outline:hover { background: rgba(255,59,48,0.1); border-color: var(--accent-red); }
.btn-block { width: 100%; justify-content: center; }

/* Hero Section */
.hero {
  padding: 80px 0 60px;
  background: radial-gradient(circle at 10% 20%, rgba(255, 59, 48, 0.08) 0%, transparent 50%),
              radial-gradient(circle at 80% 80%, rgba(0, 229, 255, 0.05) 0%, transparent 50%);
}
.hero-grid { display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 48px; align-items: center; }
.hero-badge {
  display: inline-flex; align-items: center; gap: 8px;
  background: rgba(255, 59, 48, 0.12);
  border: 1px solid var(--border);
  color: var(--accent-red);
  padding: 5px 14px; border-radius: 4px;
  font-family: 'Chakra Petch', monospace; font-size: 11px; font-weight: 700; letter-spacing: 0.12em;
  margin-bottom: 20px;
}
.hero-title {
  font-family: 'Chakra Petch', sans-serif;
  font-size: clamp(38px, 4.5vw, 60px); font-weight: 800; line-height: 1.1;
  color: #fff; margin-bottom: 20px; letter-spacing: 0.02em;
}
.hero-desc { font-size: 16px; color: var(--text-muted); line-height: 1.7; margin-bottom: 32px; max-width: 580px; }
.hero-ctas { display: flex; gap: 16px; margin-bottom: 40px; }
.hero-metrics-strip {
  display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px;
  border-top: 1px solid var(--border-subtle); padding-top: 24px;
}
.metric-chip { display: flex; flex-direction: column; }
.chip-val {
  font-family: 'Chakra Petch', sans-serif; font-size: 26px; font-weight: 700; color: #fff; line-height: 1;
}
.chip-val small { font-size: 13px; color: var(--accent-orange); }
.chip-lbl { font-size: 11px; color: var(--text-muted); font-weight: 600; text-transform: uppercase; margin-top: 4px; }

/* Hero HUD Card */
.hero-hud-card {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: 12px; padding: 24px;
  box-shadow: 0 12px 40px rgba(0,0,0,0.6);
  position: relative; overflow: hidden;
}
.hud-card-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; }
.hud-title { font-family: 'Chakra Petch', monospace; font-size: 12px; font-weight: 700; color: var(--text-muted); letter-spacing: 0.1em; }
.hud-live-tag {
  background: rgba(0,229,255,0.12); color: var(--accent-cyan);
  font-family: 'Chakra Petch', monospace; font-size: 10px; font-weight: 700; padding: 2px 8px; border-radius: 3px;
}
.silhouette-frame {
  background: #090b10;
  border: 1px solid rgba(255,255,255,0.06);
  border-radius: 8px; padding: 16px; text-align: center;
}
.hypercar-vector-hero { width: 100%; height: auto; max-height: 220px; }
.hud-card-footer {
  display: flex; justify-content: space-between; margin-top: 18px;
  border-top: 1px solid var(--border-subtle); padding-top: 14px;
}
.hud-stat-col .lbl { display: block; font-size: 10px; color: var(--text-muted); font-family: 'Chakra Petch', monospace; }
.hud-stat-col .val { display: block; font-size: 13px; font-weight: 700; color: #fff; font-family: 'Chakra Petch', sans-serif; }

/* Fleet Section */
.section { padding: 90px 0; border-top: 1px solid var(--border-subtle); }
.section-header { text-align: center; max-width: 760px; margin: 0 auto 50px; }
.sec-tag {
  font-family: 'Chakra Petch', monospace; font-size: 12px; font-weight: 700;
  color: var(--accent-red); letter-spacing: 0.16em; display: block; margin-bottom: 8px;
}
.sec-title { font-family: 'Chakra Petch', sans-serif; font-size: 34px; font-weight: 800; color: #fff; margin-bottom: 14px; }
.sec-desc { font-size: 15px; color: var(--text-muted); line-height: 1.6; }

.filter-bar { display: flex; justify-content: center; gap: 10px; margin-top: 30px; flex-wrap: wrap; }
.filter-pill {
  background: rgba(255,255,255,0.04);
  border: 1px solid var(--border-subtle);
  color: var(--text-muted);
  font-family: 'Chakra Petch', sans-serif; font-size: 12px; font-weight: 600;
  padding: 8px 16px; border-radius: 20px; cursor: pointer; transition: all 0.2s;
}
.filter-pill:hover, .filter-pill.active {
  background: var(--accent-red); color: #fff; border-color: var(--accent-red);
  box-shadow: 0 0 14px var(--accent-glow);
}

.fleet-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(350px, 1fr)); gap: 28px; }
.car-card {
  background: var(--bg-surface);
  border: 1px solid var(--border-subtle);
  border-radius: 12px; overflow: hidden;
  transition: transform 0.2s, border-color 0.2s;
  display: flex; flex-direction: column;
}
.car-card:hover { transform: translateY(-5px); border-color: var(--border); box-shadow: 0 12px 30px rgba(0,0,0,0.5); }

.card-media { position: relative; height: 160px; overflow: hidden; }
.car-silhouette-bg {
  width: 100%; height: 100%;
  display: flex; align-items: center; justify-content: center;
  position: relative;
}
.bugatti-bg { background: linear-gradient(135deg, #10192e, #060b14); }
.koenigsegg-bg { background: linear-gradient(135deg, #221415, #0f090a); }
.pagani-bg { background: linear-gradient(135deg, #1f1b13, #0a0907); }
.ferrari-bg { background: linear-gradient(135deg, #2b1112, #0d0607); }
.lambo-bg { background: linear-gradient(135deg, #1f1e10, #0a0a05); }
.mclaren-bg { background: linear-gradient(135deg, #1a1622, #09070d); }

.marque-watermark {
  font-family: 'Chakra Petch', sans-serif; font-size: 38px; font-weight: 800;
  color: rgba(255, 255, 255, 0.08); letter-spacing: 0.15em;
  user-select: none;
}
.car-badge-pill {
  position: absolute; bottom: 12px; left: 16px;
  background: rgba(0,0,0,0.7); backdrop-filter: blur(8px);
  border: 1px solid rgba(255,255,255,0.12);
  color: var(--accent-orange); font-family: 'Chakra Petch', monospace; font-size: 10px; font-weight: 700;
  padding: 3px 8px; border-radius: 4px;
}

.card-content { padding: 24px; flex: 1; display: flex; flex-direction: column; }
.car-meta-top { display: flex; justify-content: space-between; font-size: 11px; margin-bottom: 6px; }
.car-marque { color: var(--accent-red); font-family: 'Chakra Petch', monospace; font-weight: 700; }
.car-year { color: var(--text-muted); font-family: 'Chakra Petch', monospace; }
.car-name { font-family: 'Chakra Petch', sans-serif; font-size: 22px; font-weight: 700; color: #fff; margin-bottom: 8px; }
.car-bio { font-size: 13px; color: var(--text-muted); line-height: 1.5; margin-bottom: 20px; flex: 1; }

.specs-grid {
  display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px;
  background: #090b10; border: 1px solid var(--border-subtle);
  border-radius: 8px; padding: 12px; margin-bottom: 20px;
}
.spec-cell .spec-label { display: block; font-size: 9px; color: var(--text-muted); font-family: 'Chakra Petch', monospace; }
.spec-cell .spec-value { display: block; font-size: 15px; font-weight: 700; color: #fff; font-family: 'Chakra Petch', sans-serif; }

.card-actions { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.btn-rev {
  background: rgba(255, 59, 48, 0.12);
  border: 1px solid var(--border);
  color: #fff; border-radius: 6px;
  font-family: 'Chakra Petch', sans-serif; font-size: 12px; font-weight: 700;
  padding: 10px; cursor: pointer; transition: all 0.2s;
  display: flex; align-items: center; justify-content: center; gap: 6px;
}
.btn-rev:hover { background: var(--accent-red); color: #fff; box-shadow: 0 0 14px var(--accent-glow); }
.btn-details {
  background: transparent;
  border: 1px solid var(--border-subtle);
  color: var(--text-muted); border-radius: 6px;
  font-family: 'Chakra Petch', sans-serif; font-size: 12px; font-weight: 600;
  padding: 10px; cursor: pointer; transition: all 0.2s;
}
.btn-details:hover { border-color: #fff; color: #fff; }

/* Cornering & Side Turns Section */
.cornering-section { background: #08090d; }
.cornering-grid { display: grid; grid-template-columns: 1fr 1.15fr; gap: 32px; align-items: center; }
.cornering-controls-card {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: 12px; padding: 28px;
}
.card-h3 { font-family: 'Chakra Petch', sans-serif; font-size: 18px; color: #fff; margin-bottom: 20px; }
.control-row { margin-bottom: 22px; }
.control-header { display: flex; justify-content: space-between; font-size: 13px; font-weight: 600; margin-bottom: 8px; }
.control-header label { color: var(--text-muted); }
.val-display { font-family: 'Chakra Petch', monospace; color: var(--accent-cyan); font-weight: 700; }

.hyper-slider {
  width: 100%; height: 6px; border-radius: 3px;
  background: #1c2130; outline: none; accent-color: var(--accent-red);
  cursor: pointer;
}
.slider-endpoints { display: flex; justify-content: space-between; font-size: 10px; color: var(--text-muted); font-family: 'Chakra Petch', monospace; margin-top: 4px; }
.hyper-select {
  width: 100%; padding: 10px 14px; background: #090b10;
  border: 1px solid var(--border-subtle); border-radius: 6px;
  color: #fff; font-family: 'Plus Jakarta Sans', sans-serif; font-size: 13px;
  outline: none;
}

.telemetry-pill-matrix { display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; margin-top: 24px; }
.tel-pill {
  background: #090b10; border: 1px solid var(--border-subtle);
  border-radius: 8px; padding: 12px;
}
.tel-lbl { display: block; font-size: 9px; color: var(--text-muted); font-family: 'Chakra Petch', monospace; }
.tel-val { display: block; font-size: 15px; font-weight: 700; color: #fff; font-family: 'Chakra Petch', sans-serif; margin-top: 3px; }

.cornering-canvas-card {
  background: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: 12px; padding: 24px;
}
.canvas-header {
  display: flex; justify-content: space-between; align-items: center;
  font-family: 'Chakra Petch', monospace; font-size: 11px; font-weight: 700;
  color: var(--text-muted); margin-bottom: 14px;
}
.telemetry-status-blink { color: var(--accent-red); animation: pulse 1s infinite; }
.canvas-wrap {
  background: #06070a; border: 1px solid rgba(255,255,255,0.06);
  border-radius: 8px; overflow: hidden;
}
#corneringCanvas { width: 100%; height: auto; display: block; }
.canvas-footer { display: flex; justify-content: center; gap: 20px; margin-top: 14px; }
.foot-indicator { display: flex; align-items: center; gap: 6px; font-size: 11px; color: var(--text-muted); }
.indicator-dot { width: 8px; height: 8px; border-radius: 50%; }
.dot-cyan { background: var(--accent-cyan); box-shadow: 0 0 6px var(--accent-cyan); }
.dot-orange { background: var(--accent-orange); box-shadow: 0 0 6px var(--accent-orange); }
.dot-red { background: var(--accent-red); box-shadow: 0 0 6px var(--accent-red); }

/* Table Matrix */
.table-responsive { overflow-x: auto; }
.telemetry-table {
  width: 100%; border-collapse: collapse; text-align: left;
  font-size: 13px; background: var(--bg-card);
  border: 1px solid var(--border-subtle); border-radius: 8px; overflow: hidden;
}
.telemetry-table th {
  background: #090b10; padding: 14px 18px;
  font-family: 'Chakra Petch', sans-serif; font-size: 12px; font-weight: 700;
  color: var(--text-muted); letter-spacing: 0.08em;
  border-bottom: 1px solid var(--border-subtle);
}
.telemetry-table td {
  padding: 14px 18px; border-bottom: 1px solid rgba(255,255,255,0.04);
  color: var(--text); font-family: 'Plus Jakarta Sans', sans-serif;
}
.telemetry-table tr:hover { background: rgba(255, 59, 48, 0.03); }
.highlight-val { color: var(--accent-orange); font-family: 'Chakra Petch', sans-serif; font-weight: 700; }

/* Modal */
.modal-overlay {
  display: none; position: fixed; inset: 0;
  background: rgba(0,0,0,0.85); backdrop-filter: blur(10px);
  z-index: 1000; align-items: center; justify-content: center;
}
.modal-window {
  background: var(--bg-card); border: 1px solid var(--border);
  border-radius: 12px; padding: 32px; width: 90%; max-width: 480px;
  box-shadow: 0 16px 40px rgba(0,0,0,0.8);
}
.modal-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.modal-head h3 { font-family: 'Chakra Petch', sans-serif; font-size: 20px; color: #fff; }
.modal-close { background: none; border: none; font-size: 24px; color: var(--text-muted); cursor: pointer; }
.booking-form { display: flex; flex-direction: column; gap: 16px; }
.booking-form label { font-size: 12px; font-weight: 600; color: var(--text-muted); font-family: 'Chakra Petch', monospace; }
.booking-form input, .booking-form select {
  width: 100%; margin-top: 6px; padding: 12px;
  background: #090b10; border: 1px solid var(--border-subtle);
  border-radius: 6px; color: #fff; font-size: 13px; outline: none;
}
.booking-form input:focus, .booking-form select:focus { border-color: var(--accent-red); }

/* Footer */
.footer { border-top: 1px solid var(--border-subtle); padding: 40px 0; background: #050608; }
.footer-content { display: flex; justify-content: space-between; align-items: center; }
.footer-brand .brand-title { font-family: 'Chakra Petch', sans-serif; font-size: 18px; color: #fff; }
.footer-brand p { font-size: 12px; color: var(--text-muted); margin-top: 4px; }
.footer-badges { display: flex; gap: 10px; }
.f-badge {
  font-family: 'Chakra Petch', monospace; font-size: 10px; font-weight: 700;
  background: rgba(255,255,255,0.04); border: 1px solid var(--border-subtle);
  padding: 4px 10px; border-radius: 4px; color: var(--text-muted);
}

@media (max-width: 900px) {
  .hero-grid, .cornering-grid { grid-template-columns: 1fr; }
  .nav-links { display: none; }
  .hero-metrics-strip { grid-template-columns: repeat(2, 1fr); gap: 18px; }
}
"""

    js = """// ============================================================================
// HYPERCAR TELEMETRY, SIDE-TURNS SIMULATOR & WEB AUDIO ENGINE REV SYNTHESIZER
// ============================================================================

let audioCtx = null;

function playEngineSound(engineType, btnElement) {
  try {
    const AudioContext = window.AudioContext || window.webkitAudioContext;
    if (!AudioContext) return;
    if (!audioCtx) audioCtx = new AudioContext();
    if (audioCtx.state === 'suspended') audioCtx.resume();

    if (btnElement) {
      btnElement.style.background = 'var(--accent-red)';
      btnElement.style.color = '#fff';
      setTimeout(() => {
        btnElement.style.background = '';
        btnElement.style.color = '';
      }, 1600);
    }

    const t = audioCtx.currentTime;
    const osc1 = audioCtx.createOscillator();
    const osc2 = audioCtx.createOscillator();
    const filter = audioCtx.createBiquadFilter();
    const gainNode = audioCtx.createGain();

    filter.type = 'lowpass';
    filter.Q.setValueAtTime(4.0, t);

    let baseFreq = 65;
    let peakFreq = 220;
    if (engineType === 'w16') {
      baseFreq = 50; peakFreq = 190;
      osc1.type = 'sawtooth'; osc2.type = 'triangle';
    } else if (engineType === 'v12' || engineType === 'v12_na') {
      baseFreq = 85; peakFreq = 340;
      osc1.type = 'sawtooth'; osc2.type = 'sawtooth';
    } else if (engineType === 'v8_hybrid') {
      baseFreq = 75; peakFreq = 260;
      osc1.type = 'sawtooth'; osc2.type = 'square';
    } else {
      osc1.type = 'sawtooth'; osc2.type = 'sawtooth';
    }

    osc1.frequency.setValueAtTime(baseFreq, t);
    osc1.frequency.exponentialRampToValueAtTime(peakFreq, t + 0.5);
    osc1.frequency.exponentialRampToValueAtTime(peakFreq * 1.15, t + 0.8);
    osc1.frequency.exponentialRampToValueAtTime(baseFreq * 0.9, t + 1.4);

    osc2.frequency.setValueAtTime(baseFreq * 1.5, t);
    osc2.frequency.exponentialRampToValueAtTime(peakFreq * 1.5, t + 0.5);
    osc2.frequency.exponentialRampToValueAtTime(baseFreq * 1.35, t + 1.4);

    filter.frequency.setValueAtTime(400, t);
    filter.frequency.exponentialRampToValueAtTime(3200, t + 0.6);
    filter.frequency.exponentialRampToValueAtTime(300, t + 1.5);

    gainNode.gain.setValueAtTime(0.01, t);
    gainNode.gain.linearRampToValueAtTime(0.28, t + 0.15);
    gainNode.gain.linearRampToValueAtTime(0.25, t + 0.8);
    gainNode.gain.exponentialRampToValueAtTime(0.001, t + 1.5);

    osc1.connect(filter);
    osc2.connect(filter);
    filter.connect(gainNode);
    gainNode.connect(audioCtx.destination);

    osc1.start(t);
    osc2.start(t);
    osc1.stop(t + 1.55);
    osc2.stop(t + 1.55);
  } catch (err) {
    console.warn('Audio rev synthesis failed:', err);
  }
}

function filterFleet(category, pillElement) {
  document.querySelectorAll('.filter-pill').forEach(p => p.classList.remove('active'));
  if (pillElement) pillElement.classList.add('active');

  const cards = document.querySelectorAll('.car-card');
  cards.forEach(card => {
    if (category === 'all' || card.dataset.category === category) {
      card.style.display = 'flex';
    } else {
      card.style.display = 'none';
    }
  });
}

function updateCorneringSim() {
  const steerSlider = document.getElementById('steer-slider');
  const speedSlider = document.getElementById('speed-slider');
  const aeroMode = document.getElementById('aero-mode');

  if (!steerSlider || !speedSlider) return;

  const steer = parseInt(steerSlider.value, 10);
  const speed = parseInt(speedSlider.value, 10);
  const aero = aeroMode ? aeroMode.value : 'auto';

  const steerDisplay = document.getElementById('steer-val');
  if (steer === 0) steerDisplay.innerText = '0° Neutral Apex';
  else if (steer < 0) steerDisplay.innerText = `${Math.abs(steer)}° Left Hairpin Turn`;
  else steerDisplay.innerText = `${steer}° Right Sweeper Turn`;

  document.getElementById('speed-val').innerText = `${speed} MPH`;

  const rad = Math.abs(steer);
  let lateralG = 0;
  if (rad > 0) {
    lateralG = (rad / 45) * (speed / 130) * 1.55;
    if (aero === 'airbrake') lateralG += 0.22;
    if (aero === 'drs') lateralG -= 0.18;
    lateralG = Math.min(1.85, Math.max(0.12, lateralG));
  }

  document.getElementById('tel-g').innerText = `${lateralG.toFixed(2)} G`;

  const telDiff = document.getElementById('tel-diff');
  if (rad === 0) {
    telDiff.innerText = '50 / 50 Neutral Differential';
  } else {
    const outerBias = 50 + Math.round((rad / 45) * 28);
    const innerBias = 100 - outerBias;
    telDiff.innerText = `Outer ${outerBias}% / Inner ${innerBias}%`;
  }

  const telWing = document.getElementById('tel-wing');
  if (aero === 'drs') telWing.innerText = '0° Low-Drag Flat';
  else if (aero === 'airbrake') telWing.innerText = '45° Full Airbrake';
  else telWing.innerText = `${Math.round(12 + (rad / 45) * 24)}° Dynamic Downforce`;

  const telSlip = document.getElementById('tel-slip');
  const slipAngle = (lateralG > 1.35) ? ((lateralG - 1.35) * 12).toFixed(1) : '0.0';
  telSlip.innerText = `${slipAngle}° ${parseFloat(slipAngle) > 0 ? 'Controlled Drift' : 'Full Apex Grip'}`;

  drawCorneringCanvas(steer, speed, lateralG);
}

function drawCorneringCanvas(steer, speed, lateralG) {
  const canvas = document.getElementById('corneringCanvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  const w = canvas.width, h = canvas.height;

  ctx.clearRect(0, 0, w, h);

  ctx.strokeStyle = 'rgba(255,255,255,0.05)';
  ctx.lineWidth = 1;
  for (let x = 0; x < w; x += 30) {
    ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke();
  }
  for (let y = 0; y < h; y += 30) {
    ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke();
  }

  ctx.save();
  ctx.strokeStyle = 'rgba(0, 229, 255, 0.35)';
  ctx.lineWidth = 28;
  ctx.beginPath();
  if (steer < 0) {
    ctx.arc(w * 0.8, h * 0.2, 220, Math.PI * 0.5, Math.PI * 1.1);
  } else if (steer > 0) {
    ctx.arc(w * 0.2, h * 0.2, 220, Math.PI * -0.1, Math.PI * 0.5);
  } else {
    ctx.moveTo(w * 0.5, h);
    ctx.lineTo(w * 0.5, 0);
  }
  ctx.stroke();

  ctx.strokeStyle = 'rgba(255, 59, 48, 0.7)';
  ctx.lineWidth = 4;
  ctx.stroke();
  ctx.restore();

  ctx.save();
  const carX = w / 2;
  const carY = h / 2 + 30;
  ctx.translate(carX, carY);
  ctx.rotate((steer * Math.PI) / 180);

  ctx.fillStyle = '#ff3b30';
  ctx.shadowColor = 'rgba(255,59,48,0.6)';
  ctx.shadowBlur = 14;
  ctx.fillRect(-22, -45, 44, 90);

  ctx.fillStyle = '#07080b';
  ctx.shadowBlur = 0;
  ctx.fillRect(-14, -20, 28, 40);

  ctx.fillStyle = '#00e5ff';
  ctx.fillRect(-24, -48, 48, 5);

  ctx.fillStyle = '#ff9500';
  ctx.fillRect(-28, 43, 56, 6);

  const wheelAngle = (steer * 0.6 * Math.PI) / 180;
  ctx.save();
  ctx.translate(-26, -32);
  ctx.rotate(wheelAngle);
  ctx.fillStyle = '#fff';
  ctx.fillRect(-4, -10, 8, 20);
  ctx.restore();

  ctx.save();
  ctx.translate(26, -32);
  ctx.rotate(wheelAngle);
  ctx.fillStyle = '#fff';
  ctx.fillRect(-4, -10, 8, 20);
  ctx.restore();

  ctx.fillStyle = '#888';
  ctx.fillRect(-30, 22, 8, 22);
  ctx.fillRect(22, 22, 8, 22);

  if (Math.abs(steer) > 2) {
    ctx.strokeStyle = '#00e5ff';
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(0, 0);
    const arrowLen = lateralG * 50;
    const dir = steer < 0 ? -1 : 1;
    ctx.lineTo(dir * arrowLen, 0);
    ctx.stroke();

    ctx.fillStyle = '#00e5ff';
    ctx.beginPath();
    ctx.arc(dir * arrowLen, 0, 5, 0, Math.PI * 2);
    ctx.fill();
  }

  ctx.restore();
}

function openTrackModal(carModel) {
  const modal = document.getElementById('trackModal');
  const title = document.getElementById('modalCarTitle');
  const input = document.getElementById('modalCarInput');
  if (modal) modal.style.display = 'flex';
  if (title) title.innerText = `Reserve Track Session: ${carModel}`;
  if (input) input.value = carModel;
}

function closeTrackModal(e) {
  if (e && e.target && e.target.classList && !e.target.classList.contains('modal-overlay') && !e.target.classList.contains('modal-close')) {
    return;
  }
  const modal = document.getElementById('trackModal');
  if (modal) modal.style.display = 'none';
}

function showToast(title, msg) {
  let toast = document.getElementById('hyper-toast');
  if (!toast) {
    toast = document.createElement('div');
    toast.id = 'hyper-toast';
    toast.style.cssText = 'position:fixed;bottom:24px;right:24px;background:rgba(12,12,18,0.96);border:1px solid #ffaa00;box-shadow:0 8px 32px rgba(255,170,0,0.3);color:#fff;padding:14px 22px;border-radius:8px;font-family:sans-serif;font-size:13px;z-index:999999;backdrop-filter:blur(14px);transition:all 0.3s cubic-bezier(0.16,1,0.3,1);transform:translateY(20px);opacity:0;';
    document.body.appendChild(toast);
  }
  toast.innerHTML = `<div style="font-weight:700;letter-spacing:0.06em;color:#ffaa00">${title}</div><div style="font-size:12px;opacity:0.85;margin-top:3px;">${msg}</div>`;
  toast.style.opacity = '1';
  toast.style.transform = 'translateY(0)';
  clearTimeout(window._toastTimer);
  window._toastTimer = setTimeout(() => {
    toast.style.opacity = '0';
    toast.style.transform = 'translateY(20px)';
  }, 3400);
}

function submitTrackBooking(e) {
  e.preventDefault();
  closeTrackModal();
  showToast('CIRCUIT ALLOCATION RESERVED', 'Telemetry specialist will contact you with circuit pit assignments.');
}

window.addEventListener('DOMContentLoaded', () => {
  updateCorneringSim();
});
"""

    if user_js:
        js += f"\n\n// User Injected Script\n{user_js}"

    return html, css, js
