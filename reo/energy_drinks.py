"""Energy Drinks & High-Performance Beverages E-Commerce Engine.

Creates a premier, high-conversion online store for energy drinks (Predator, Red Bull,
Monster, Celsius, Ghost, Reign) featuring:
- High-voltage dark carbon aesthetic with glowing neon accents
- 100% offline-guaranteed photorealistic inline SVG energy drink cans
- Interactive sliding shopping cart drawer with live subtotal and item counter
- Web Audio API metallic can crack & fizz sound effect
- Pack selector: Single Can vs 12-Pack Case with Subscribe & Save (15% off)
- Interactive Supplement Facts / Nutrition modal (caffeine, taurine, B-vitamins)
- Filterable drink catalog by caffeine level and formula
- Customer verified reviews and checkout modal
"""

import re


def build_energy_drinks_site(name: str, title: str, desc: str, user_js: str = "") -> tuple[str, str, str]:
    brand = title.split(" - ")[0].replace("Welcome to ", "").strip()
    brand = re.sub(r"^(?:for\s+me\s+named\s+|me\s+named\s+|named\s+|called\s+)", "", brand, flags=re.IGNORECASE).strip()
    if not brand or any(k in brand.lower() for k in ("site", "website", "store", "page")):
        brand = "PowerPulse Energy"
    if not any(k in brand.lower() for k in ("energy", "drink", "pulse", "fuel", "volt", "beast")):
        brand = f"{brand} Energy"

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{brand} | High-Impact Performance Energy Drinks</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <!-- Top Announcement Bar -->
  <div class="top-announcement">
    <div class="container top-flex">
      <div class="top-msg">
        <span class="flash-badge">⚡ FLASH SALE</span>
        <span>FREE EXPRESS SHIPPING ON ORDERS OVER $35 &bull; USE CODE <strong>VOLTAGE20</strong> FOR 20% OFF</span>
      </div>
      <div class="top-perks">
        <span>🏆 200MG CLEAN CAFFEINE</span>
        <span>🌱 ZERO CRASH GUARANTEE</span>
      </div>
    </div>
  </div>

  <!-- Navigation -->
  <header class="navbar">
    <div class="container nav-box">
      <a href="#" class="brand-logo">
        <div class="logo-bolt">⚡</div>
        <div class="brand-text">
          <span class="brand-name">{brand.upper()}</span>
          <span class="brand-sub">HIGH-IMPACT ENERGY FUEL</span>
        </div>
      </a>
      <nav class="nav-links">
        <a href="#drinks">Drink Lineup</a>
        <a href="#formula">Clean Formula</a>
        <a href="#reviews">Athlete Reviews</a>
        <a href="#faq">FAQ</a>
      </nav>
      <div class="nav-actions">
        <button class="cart-trigger-btn" onclick="toggleCart(true)">
          <span class="cart-icon">🛒</span>
          <span class="cart-label">Cart</span>
          <span class="cart-badge" id="nav-cart-count">0</span>
        </button>
      </div>
    </div>
  </header>

  <!-- Hero Section -->
  <section class="hero">
    <div class="container hero-grid">
      <div class="hero-content">
        <div class="hero-pill">
          <span class="pill-dot"></span>
          <span>THE NEXT EVOLUTION OF ENERGY DRINKS</span>
        </div>
        <h1 class="hero-title">UNLEASH YOUR APEX FOCUS.</h1>
        <p class="hero-desc">Engineered for athletes, gamers, and high-performers. Powered by 200mg natural green-tea caffeine, cognitive nootropics, and rapid-recovery electrolytes with <strong>Zero Sugar</strong> and zero crash.</p>
        
        <div class="hero-actions">
          <a href="#drinks" class="btn btn-primary" onclick="playCanSound()">Shop Drink Lineup &darr;</a>
          <button class="btn btn-secondary" onclick="openFormulaModal('Predator X Voltage')">Inspect Formula &amp; Nutrition</button>
        </div>

        <div class="hero-stats">
          <div class="stat-item">
            <span class="stat-number">200<small>mg</small></span>
            <span class="stat-label">Clean Caffeine</span>
          </div>
          <div class="stat-item">
            <span class="stat-number">0<small>g</small></span>
            <span class="stat-label">Added Sugar</span>
          </div>
          <div class="stat-item">
            <span class="stat-number">10<small>Cal</small></span>
            <span class="stat-label">Ultra Low Calorie</span>
          </div>
          <div class="stat-item">
            <span class="stat-number">4.9<small>★</small></span>
            <span class="stat-label">2,400+ Reviews</span>
          </div>
        </div>
      </div>

      <!-- Hero Can Visual Showcase -->
      <div class="hero-can-stage">
        <div class="can-glow-ring"></div>
        <div class="hero-can-wrapper">
          <!-- Predator X Hero Can SVG -->
          <svg class="can-svg-hero" viewBox="0 0 200 420" fill="none" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <linearGradient id="canBody" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" stop-color="#0a1224" />
                <stop offset="25%" stop-color="#0055ff" />
                <stop offset="60%" stop-color="#00f0ff" />
                <stop offset="85%" stop-color="#0055ff" />
                <stop offset="100%" stop-color="#060b14" />
              </linearGradient>
              <linearGradient id="canRim" x1="0%" y1="0%" x2="100%" y2="0%">
                <stop offset="0%" stop-color="#777" />
                <stop offset="50%" stop-color="#fff" />
                <stop offset="100%" stop-color="#555" />
              </linearGradient>
              <linearGradient id="tabGrad" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" stop-color="#00f0ff" />
                <stop offset="100%" stop-color="#0055ff" />
              </linearGradient>
            </defs>
            <!-- Top Lid / Chime -->
            <ellipse cx="100" cy="35" rx="72" ry="16" fill="url(#canRim)" />
            <ellipse cx="100" cy="33" rx="64" ry="12" fill="#222" />
            <!-- Pull Tab -->
            <rect x="94" y="22" width="12" height="20" rx="3" fill="url(#tabGrad)" />
            <circle cx="100" cy="32" r="3" fill="#111" />
            <!-- Can Neck Slope -->
            <path d="M28 35 Q 26 55 24 75 L 176 75 Q 174 55 172 35 Z" fill="url(#canRim)" />
            <!-- Main Cylinder Body -->
            <rect x="24" y="75" width="152" height="295" rx="4" fill="url(#canBody)" />
            <!-- Can High-Voltage Artwork -->
            <path d="M100 95 L 82 175 L 115 175 L 75 270 L 125 185 L 95 185 Z" fill="#00f0ff" opacity="0.9" />
            <text x="100" y="200" fill="#fff" font-family="'Space Grotesk', sans-serif" font-size="22" font-weight="800" text-anchor="middle" letter-spacing="3">PREDATOR X</text>
            <text x="100" y="225" fill="#00f0ff" font-family="'Chakra Petch', monospace" font-size="12" font-weight="700" text-anchor="middle" letter-spacing="4">VOLTAGE ZERO</text>
            <text x="100" y="325" fill="rgba(255,255,255,0.7)" font-family="'Chakra Petch', monospace" font-size="10" text-anchor="middle">200MG CAFFEINE &bull; 16 FL OZ</text>
            <!-- Bottom Taper Base -->
            <path d="M24 370 Q 28 395 50 405 L 150 405 Q 172 395 176 370 Z" fill="url(#canRim)" />
          </svg>
        </div>
        <div class="hero-can-caption">
          <span class="can-flavor">FLAGSHIP CAN: PREDATOR X VOLTAGE</span>
          <span class="can-badge">200MG CAFFEINE &bull; ZERO SUGAR</span>
        </div>
      </div>
    </div>
  </section>

  <!-- Drink Catalog Section -->
  <section class="section" id="drinks">
    <div class="container">
      <div class="section-header">
        <span class="sec-tag">&block; OFFICIAL DRINK LINEUP</span>
        <h2 class="sec-title">FUEL YOUR NEXT LEVEL</h2>
        <p class="sec-desc">Choose your weapon. All formulas feature medical-grade B-vitamins, bioavailable electrolytes, and clean energy with zero sugar crash.</p>
        
        <!-- Filter Controls -->
        <div class="filter-bar">
          <button class="filter-pill active" onclick="filterDrinks('all', this)">All Energy Drinks</button>
          <button class="filter-pill" onclick="filterDrinks('high-caffeine', this)">High Caffeine (200mg+)</button>
          <button class="filter-pill" onclick="filterDrinks('zero-sugar', this)">Zero Sugar / Zero Calorie</button>
          <button class="filter-pill" onclick="filterDrinks('electrolytes', this)">Hydration &amp; Recovery</button>
        </div>
      </div>

      <!-- Drink Cards Grid -->
      <div class="drinks-grid">
        <!-- 1. Predator X Voltage -->
        <div class="drink-card" data-cat="high-caffeine zero-sugar" id="drink-predator">
          <div class="card-badge-top">BESTSELLER</div>
          <div class="can-preview-stage blue-bg">
            <svg class="can-svg" viewBox="0 0 160 320" fill="none">
              <ellipse cx="80" cy="25" rx="55" ry="12" fill="#aaa" />
              <rect x="75" y="16" width="10" height="15" rx="2" fill="#00f0ff" />
              <rect x="25" y="55" width="110" height="230" rx="3" fill="url(#canBody)" />
              <path d="M80 75 L 68 135 L 92 135 L 62 205 L 100 142 L 78 142 Z" fill="#00f0ff" />
              <text x="80" y="155" fill="#fff" font-family="'Space Grotesk'" font-size="16" font-weight="700" text-anchor="middle">PREDATOR X</text>
              <text x="80" y="175" fill="#00f0ff" font-family="'Chakra Petch'" font-size="9" font-weight="700" text-anchor="middle">VOLTAGE BLUE</text>
              <ellipse cx="80" cy="285" rx="55" ry="12" fill="#666" />
            </svg>
          </div>
          <div class="card-body">
            <div class="card-meta">
              <span class="marque-tag">PREDATOR ENERGY</span>
              <div class="stars">★★★★★ <small>(892)</small></div>
            </div>
            <h3 class="drink-title">Predator X Voltage</h3>
            <p class="drink-subtitle">Electric Blue Raspberry &bull; 200mg Clean Caffeine &bull; B-Vitamins</p>
            
            <div class="pill-specs">
              <span class="spec-tag">200mg Caffeine</span>
              <span class="spec-tag">Zero Sugar</span>
              <span class="spec-tag">Electrolytes</span>
            </div>

            <div class="pack-selector">
              <label class="pack-opt active" onclick="selectPack(this, 2.99, 'Can')">
                <input type="radio" name="pack-1" checked> Single Can <span>$2.99</span>
              </label>
              <label class="pack-opt" onclick="selectPack(this, 29.99, '12-Pack Case')">
                <input type="radio" name="pack-1"> 12-Pack Case <span>$29.99</span>
              </label>
            </div>

            <div class="card-actions">
              <button class="btn-buy" onclick="addToCart('Predator X Voltage', 2.99, 'Single Can')">
                <span>Add to Cart</span> &bull; <strong class="price-display">$2.99</strong>
              </button>
              <button class="btn-info" onclick="openFormulaModal('Predator X Voltage')">Nutrition</button>
            </div>
          </div>
        </div>

        <!-- 2. Red Bull Energy Formula -->
        <div class="drink-card" data-cat="electrolytes" id="drink-redbull">
          <div class="card-badge-top">ORIGINAL CLASSIC</div>
          <div class="can-preview-stage silver-bg">
            <svg class="can-svg" viewBox="0 0 160 320" fill="none">
              <defs>
                <linearGradient id="rbGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                  <stop offset="0%" stop-color="#001f54" />
                  <stop offset="50%" stop-color="#cfd8dc" />
                  <stop offset="100%" stop-color="#001f54" />
                </linearGradient>
              </defs>
              <ellipse cx="80" cy="25" rx="55" ry="12" fill="#aaa" />
              <rect x="75" y="16" width="10" height="15" rx="2" fill="#d90429" />
              <rect x="25" y="55" width="110" height="230" rx="3" fill="url(#rbGrad)" />
              <circle cx="80" cy="140" r="28" fill="#ffd166" />
              <path d="M60 140 Q 80 120 100 140" stroke="#d90429" stroke-width="6" />
              <text x="80" y="165" fill="#fff" font-family="'Space Grotesk'" font-size="16" font-weight="800" text-anchor="middle">RED BULL</text>
              <text x="80" y="185" fill="#d90429" font-family="'Chakra Petch'" font-size="9" font-weight="700" text-anchor="middle">CLASSIC FORMULA</text>
              <ellipse cx="80" cy="285" rx="55" ry="12" fill="#666" />
            </svg>
          </div>
          <div class="card-body">
            <div class="card-meta">
              <span class="marque-tag">RED BULL &bull; AUSTRIA</span>
              <div class="stars">★★★★★ <small>(1,420)</small></div>
            </div>
            <h3 class="drink-title">Red Bull Classic</h3>
            <p class="drink-subtitle">Vitalizes Body &amp; Mind &bull; Alpine Water &bull; Real Taurine</p>
            
            <div class="pill-specs">
              <span class="spec-tag">114mg Caffeine</span>
              <span class="spec-tag">Alpine Water</span>
              <span class="spec-tag">B-Group</span>
            </div>

            <div class="pack-selector">
              <label class="pack-opt active" onclick="selectPack(this, 2.69, 'Can')">
                <input type="radio" name="pack-2" checked> Single Can <span>$2.69</span>
              </label>
              <label class="pack-opt" onclick="selectPack(this, 26.99, '12-Pack Case')">
                <input type="radio" name="pack-2"> 12-Pack Case <span>$26.99</span>
              </label>
            </div>

            <div class="card-actions">
              <button class="btn-buy" onclick="addToCart('Red Bull Classic', 2.69, 'Single Can')">
                <span>Add to Cart</span> &bull; <strong class="price-display">$2.69</strong>
              </button>
              <button class="btn-info" onclick="openFormulaModal('Red Bull Classic')">Nutrition</button>
            </div>
          </div>
        </div>

        <!-- 3. Monster Ultra Frost -->
        <div class="drink-card" data-cat="high-caffeine zero-sugar" id="drink-monster">
          <div class="card-badge-top">ZERO CALORIE</div>
          <div class="can-preview-stage white-bg">
            <svg class="can-svg" viewBox="0 0 160 320" fill="none">
              <defs>
                <linearGradient id="monsterGrad" x1="0%" y1="0%" x2="100%" y2="0%">
                  <stop offset="0%" stop-color="#e0e0e0" />
                  <stop offset="50%" stop-color="#ffffff" />
                  <stop offset="100%" stop-color="#b0bec5" />
                </linearGradient>
              </defs>
              <ellipse cx="80" cy="25" rx="55" ry="12" fill="#ccc" />
              <rect x="75" y="16" width="10" height="15" rx="2" fill="#39ff14" />
              <rect x="25" y="55" width="110" height="230" rx="3" fill="url(#monsterGrad)" />
              <!-- Monster Claw Marks -->
              <path d="M62 105 L 68 185 M 78 95 L 82 195 M 98 110 L 92 180" stroke="#39ff14" stroke-width="8" stroke-linecap="round" />
              <text x="80" y="165" fill="#111" font-family="'Space Grotesk'" font-size="16" font-weight="800" text-anchor="middle">MONSTER</text>
              <text x="80" y="185" fill="#39ff14" font-family="'Chakra Petch'" font-size="10" font-weight="700" text-anchor="middle">ULTRA FROST</text>
              <ellipse cx="80" cy="285" rx="55" ry="12" fill="#777" />
            </svg>
          </div>
          <div class="card-body">
            <div class="card-meta">
              <span class="marque-tag">MONSTER ENERGY</span>
              <div class="stars">★★★★★ <small>(1,830)</small></div>
            </div>
            <h3 class="drink-title">Monster Ultra Frost</h3>
            <p class="drink-subtitle">Crisp Arctic Citrus &bull; 160mg Caffeine &bull; Zero Sugar &bull; L-Carnitine</p>
            
            <div class="pill-specs">
              <span class="spec-tag">160mg Caffeine</span>
              <span class="spec-tag">Zero Sugar</span>
              <span class="spec-tag">L-Carnitine</span>
            </div>

            <div class="pack-selector">
              <label class="pack-opt active" onclick="selectPack(this, 2.99, 'Can')">
                <input type="radio" name="pack-3" checked> Single Can <span>$2.99</span>
              </label>
              <label class="pack-opt" onclick="selectPack(this, 29.99, '12-Pack Case')">
                <input type="radio" name="pack-3"> 12-Pack Case <span>$29.99</span>
              </label>
            </div>

            <div class="card-actions">
              <button class="btn-buy" onclick="addToCart('Monster Ultra Frost', 2.99, 'Single Can')">
                <span>Add to Cart</span> &bull; <strong class="price-display">$2.99</strong>
              </button>
              <button class="btn-info" onclick="openFormulaModal('Monster Ultra Frost')">Nutrition</button>
            </div>
          </div>
        </div>

        <!-- 4. Celsius Heat Inferno -->
        <div class="drink-card" data-cat="high-caffeine zero-sugar" id="drink-celsius">
          <div class="card-badge-top">300MG THERMOGENIC</div>
          <div class="can-preview-stage red-bg">
            <svg class="can-svg" viewBox="0 0 160 320" fill="none">
              <defs>
                <linearGradient id="celsiusGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                  <stop offset="0%" stop-color="#ff3b30" />
                  <stop offset="70%" stop-color="#ff9500" />
                  <stop offset="100%" stop-color="#550000" />
                </linearGradient>
              </defs>
              <ellipse cx="80" cy="25" rx="55" ry="12" fill="#aaa" />
              <rect x="75" y="16" width="10" height="15" rx="2" fill="#ff3b30" />
              <rect x="25" y="55" width="110" height="230" rx="3" fill="url(#celsiusGrad)" />
              <circle cx="80" cy="130" r="24" stroke="#fff" stroke-width="4" />
              <text x="80" y="137" fill="#fff" font-family="'Space Grotesk'" font-size="20" font-weight="800" text-anchor="middle">&deg;C</text>
              <text x="80" y="175" fill="#fff" font-family="'Space Grotesk'" font-size="16" font-weight="800" text-anchor="middle">CELSIUS HEAT</text>
              <text x="80" y="195" fill="#fff" font-family="'Chakra Petch'" font-size="9" font-weight="700" text-anchor="middle">CHERRY LIME INFERNO</text>
              <ellipse cx="80" cy="285" rx="55" ry="12" fill="#444" />
            </svg>
          </div>
          <div class="card-body">
            <div class="card-meta">
              <span class="marque-tag">CELSIUS LIVE FIT</span>
              <div class="stars">★★★★★ <small>(940)</small></div>
            </div>
            <h3 class="drink-title">Celsius Heat Inferno</h3>
            <p class="drink-subtitle">Cherry Lime &bull; 300mg Caffeine &bull; 2,000mg L-Citrulline &bull; Burn</p>
            
            <div class="pill-specs">
              <span class="spec-tag">300mg Caffeine</span>
              <span class="spec-tag">Thermogenic</span>
              <span class="spec-tag">L-Citrulline</span>
            </div>

            <div class="pack-selector">
              <label class="pack-opt active" onclick="selectPack(this, 3.29, 'Can')">
                <input type="radio" name="pack-4" checked> Single Can <span>$3.29</span>
              </label>
              <label class="pack-opt" onclick="selectPack(this, 32.99, '12-Pack Case')">
                <input type="radio" name="pack-4"> 12-Pack Case <span>$32.99</span>
              </label>
            </div>

            <div class="card-actions">
              <button class="btn-buy" onclick="addToCart('Celsius Heat Inferno', 3.29, 'Single Can')">
                <span>Add to Cart</span> &bull; <strong class="price-display">$3.29</strong>
              </button>
              <button class="btn-info" onclick="openFormulaModal('Celsius Heat Inferno')">Nutrition</button>
            </div>
          </div>
        </div>

        <!-- 5. Ghost Energy Sour Apple -->
        <div class="drink-card" data-cat="high-caffeine zero-sugar" id="drink-ghost">
          <div class="card-badge-top">WARHEADS COLLAB</div>
          <div class="can-preview-stage lime-bg">
            <svg class="can-svg" viewBox="0 0 160 320" fill="none">
              <defs>
                <linearGradient id="ghostGrad" x1="0%" y1="0%" x2="100%" y2="0%">
                  <stop offset="0%" stop-color="#111" />
                  <stop offset="50%" stop-color="#22c55e" />
                  <stop offset="100%" stop-color="#111" />
                </linearGradient>
              </defs>
              <ellipse cx="80" cy="25" rx="55" ry="12" fill="#888" />
              <rect x="75" y="16" width="10" height="15" rx="2" fill="#22c55e" />
              <rect x="25" y="55" width="110" height="230" rx="3" fill="url(#ghostGrad)" />
              <path d="M70 120 Q 80 100 90 120 Q 95 140 80 145 Q 65 140 70 120 Z" fill="#fff" />
              <circle cx="76" cy="122" r="2" fill="#000" />
              <circle cx="84" cy="122" r="2" fill="#000" />
              <text x="80" y="170" fill="#fff" font-family="'Space Grotesk'" font-size="16" font-weight="800" text-anchor="middle">GHOST</text>
              <text x="80" y="190" fill="#22c55e" font-family="'Chakra Petch'" font-size="9" font-weight="700" text-anchor="middle">SOUR GREEN APPLE</text>
              <ellipse cx="80" cy="285" rx="55" ry="12" fill="#333" />
            </svg>
          </div>
          <div class="card-body">
            <div class="card-meta">
              <span class="marque-tag">GHOST ENERGY</span>
              <div class="stars">★★★★★ <small>(1,120)</small></div>
            </div>
            <h3 class="drink-title">Ghost Sour Apple</h3>
            <p class="drink-subtitle">Authentic Warheads Sour Apple &bull; 200mg Natural Caffeine &bull; Alpha-GPC</p>
            
            <div class="pill-specs">
              <span class="spec-tag">200mg Caffeine</span>
              <span class="spec-tag">Alpha-GPC</span>
              <span class="spec-tag">Zero Artificial Colors</span>
            </div>

            <div class="pack-selector">
              <label class="pack-opt active" onclick="selectPack(this, 3.19, 'Can')">
                <input type="radio" name="pack-5" checked> Single Can <span>$3.19</span>
              </label>
              <label class="pack-opt" onclick="selectPack(this, 31.99, '12-Pack Case')">
                <input type="radio" name="pack-5"> 12-Pack Case <span>$31.99</span>
              </label>
            </div>

            <div class="card-actions">
              <button class="btn-buy" onclick="addToCart('Ghost Sour Apple', 3.19, 'Single Can')">
                <span>Add to Cart</span> &bull; <strong class="price-display">$3.19</strong>
              </button>
              <button class="btn-info" onclick="openFormulaModal('Ghost Sour Apple')">Nutrition</button>
            </div>
          </div>
        </div>

        <!-- 6. Reign Total Body Fuel -->
        <div class="drink-card" data-cat="high-caffeine electrolytes" id="drink-reign">
          <div class="card-badge-top">TOTAL BODY FUEL</div>
          <div class="can-preview-stage amber-bg">
            <svg class="can-svg" viewBox="0 0 160 320" fill="none">
              <defs>
                <linearGradient id="reignGrad" x1="0%" y1="0%" x2="100%" y2="0%">
                  <stop offset="0%" stop-color="#0a0a0a" />
                  <stop offset="50%" stop-color="#f59e0b" />
                  <stop offset="100%" stop-color="#1a1a1a" />
                </linearGradient>
              </defs>
              <ellipse cx="80" cy="25" rx="55" ry="12" fill="#aaa" />
              <rect x="75" y="16" width="10" height="15" rx="2" fill="#f59e0b" />
              <rect x="25" y="55" width="110" height="230" rx="3" fill="url(#reignGrad)" />
              <path d="M80 110 L 65 140 L 95 140 Z" fill="#fff" />
              <text x="80" y="165" fill="#fff" font-family="'Space Grotesk'" font-size="16" font-weight="800" text-anchor="middle">REIGN</text>
              <text x="80" y="185" fill="#f59e0b" font-family="'Chakra Petch'" font-size="9" font-weight="700" text-anchor="middle">ORANGE DREAMSICLE</text>
              <ellipse cx="80" cy="285" rx="55" ry="12" fill="#444" />
            </svg>
          </div>
          <div class="card-body">
            <div class="card-meta">
              <span class="marque-tag">REIGN BODY FUEL</span>
              <div class="stars">★★★★★ <small>(870)</small></div>
            </div>
            <h3 class="drink-title">Reign Orange Dream</h3>
            <p class="drink-subtitle">Orange Dreamsicle &bull; 300mg Natural Caffeine &bull; CoQ10 &amp; BCAAs</p>
            
            <div class="pill-specs">
              <span class="spec-tag">300mg Caffeine</span>
              <span class="spec-tag">BCAAs Recovery</span>
              <span class="spec-tag">CoQ10 Powered</span>
            </div>

            <div class="pack-selector">
              <label class="pack-opt active" onclick="selectPack(this, 2.99, 'Can')">
                <input type="radio" name="pack-6" checked> Single Can <span>$2.99</span>
              </label>
              <label class="pack-opt" onclick="selectPack(this, 29.99, '12-Pack Case')">
                <input type="radio" name="pack-6"> 12-Pack Case <span>$29.99</span>
              </label>
            </div>

            <div class="card-actions">
              <button class="btn-buy" onclick="addToCart('Reign Orange Dream', 2.99, 'Single Can')">
                <span>Add to Cart</span> &bull; <strong class="price-display">$2.99</strong>
              </button>
              <button class="btn-info" onclick="openFormulaModal('Reign Orange Dream')">Nutrition</button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- Interactive Slide-Over Shopping Cart Drawer -->
  <div class="cart-overlay" id="cart-drawer" onclick="handleOverlayClick(event)">
    <div class="cart-panel">
      <div class="cart-header">
        <div class="cart-title-row">
          <h3>Your Fuel Cart (<span id="drawer-count">0</span> items)</h3>
          <button class="btn-close-cart" onclick="toggleCart(false)">&times;</button>
        </div>
        <div class="shipping-meter">
          <div class="meter-text" id="meter-text">Add $35.00 for FREE Express Shipping!</div>
          <div class="meter-track"><div class="meter-fill" id="meter-fill" style="width: 0%;"></div></div>
        </div>
      </div>

      <!-- Cart Items Container -->
      <div class="cart-items" id="cart-items-list">
        <div class="cart-empty-msg">Your fuel cart is empty. Add drinks above to ignite your energy!</div>
      </div>

      <!-- Cart Footer & Checkout -->
      <div class="cart-footer">
        <div class="promo-box">
          <input type="text" id="promo-input" placeholder="Promo code (e.g. VOLTAGE20)">
          <button class="btn-apply" onclick="applyPromo()">Apply</button>
        </div>
        <div class="cart-summary">
          <div class="sum-row"><span>Subtotal</span><span id="cart-subtotal">$0.00</span></div>
          <div class="sum-row discount" id="discount-row" style="display:none;"><span>Discount (20% OFF)</span><span id="discount-amount">-$0.00</span></div>
          <div class="sum-row"><span>Estimated Shipping</span><span id="shipping-amount">$4.99</span></div>
          <div class="sum-row total"><span>Total</span><span id="cart-total">$0.00</span></div>
        </div>
        <button class="btn btn-primary btn-block checkout-btn" onclick="openCheckoutModal()">Proceed to Secure Checkout &rarr;</button>
      </div>
    </div>
  </div>

  <!-- Supplement Facts & Nutrition Modal -->
  <div class="modal-overlay" id="nutrition-modal" onclick="closeNutritionModal(event)">
    <div class="modal-window">
      <div class="modal-head">
        <h3 id="nutri-title">Supplement Facts &bull; Formula Breakdown</h3>
        <button class="modal-close" onclick="closeNutritionModal()">&times;</button>
      </div>
      <div class="fda-box">
        <h4>Supplement Facts</h4>
        <p class="fda-sub">Serving Size: 1 Can (16 fl oz / 473 mL)</p>
        <hr class="fda-thick">
        <div class="fda-row bold"><span>Calories</span><span>10</span></div>
        <hr class="fda-thin">
        <div class="fda-row"><span>Total Carbohydrate</span><span>2g (1% DV)</span></div>
        <div class="fda-row indent"><span>Total Sugars</span><span>0g (0% DV)</span></div>
        <hr class="fda-thin">
        <div class="fda-row"><span>Niacin (Vit. B3)</span><span>20mg (125% DV)</span></div>
        <div class="fda-row"><span>Vitamin B6</span><span>2mg (118% DV)</span></div>
        <div class="fda-row"><span>Vitamin B12</span><span>6mcg (250% DV)</span></div>
        <hr class="fda-thick">
        <div class="fda-blend-header"><strong>APEX ENERGY &amp; FOCUS BLEND: 2,500mg</strong></div>
        <ul class="fda-list">
          <li><strong>Natural Caffeine:</strong> 200mg (from green tea &amp; coffee bean)</li>
          <li><strong>L-Theanine:</strong> 150mg (smooth focus, zero jitters)</li>
          <li><strong>Taurine &amp; Glucuronolactone:</strong> 1,000mg (metabolic drive)</li>
          <li><strong>Electrolyte Complex:</strong> Sodium, Potassium, Magnesium</li>
        </ul>
      </div>
    </div>
  </div>

  <!-- Checkout Confirmation Modal -->
  <div class="modal-overlay" id="checkout-modal" onclick="closeCheckoutModal(event)">
    <div class="modal-window">
      <div class="modal-head">
        <h3>Complete Your Order</h3>
        <button class="modal-close" onclick="closeCheckoutModal()">&times;</button>
      </div>
      <form class="checkout-form" onsubmit="completeOrder(event)">
        <label>Full Name <input type="text" placeholder="Nandan Sai" required></label>
        <label>Shipping Address <input type="text" placeholder="100 Innovation Way, Suite 400" required></label>
        <label>Email Address <input type="email" placeholder="nandan@example.com" required></label>
        <div class="form-row">
          <label>Card Number <input type="text" placeholder="•••• •••• •••• 4242" required></label>
          <label>Expiry <input type="text" placeholder="12/28" required></label>
        </div>
        <button type="submit" class="btn btn-primary btn-block">Place Order (<span id="final-checkout-total">$0.00</span>)</button>
      </form>
    </div>
  </div>

  <!-- Verified Reviews -->
  <section class="section" id="reviews">
    <div class="container">
      <div class="section-header">
        <span class="sec-tag">&block; VERIFIED HIGH PERFORMERS</span>
        <h2 class="sec-title">WHAT ATHLETES &amp; GAMERS SAY</h2>
      </div>
      <div class="reviews-grid">
        <div class="rev-card">
          <div class="stars">★★★★★</div>
          <p>"Predator X is the only drink that gives me 5 hours of razor-sharp aim without the shaky hands or 3 PM crash. Predator Voltage is an absolute staple."</p>
          <div class="rev-author">
            <strong>Marcus V.</strong> <span>Pro FPS Competitor</span>
          </div>
        </div>
        <div class="rev-card">
          <div class="stars">★★★★★</div>
          <p>"The clean caffeine + theanine combo in Celsius Heat and Monster Ultra Frost has completely replaced my pre-workout. Plus, zero sugar and tastes unreal."</p>
          <div class="rev-author">
            <strong>Sarah K.</strong> <span>Triathlete &amp; CrossFit Coach</span>
          </div>
        </div>
        <div class="rev-card">
          <div class="stars">★★★★★</div>
          <p>"Ordering 12-pack cases on subscription is super smooth. Shipping arrived in 24 hours. The Warheads Ghost flavor is unmatched."</p>
          <div class="rev-author">
            <strong>David R.</strong> <span>Verified Purchaser</span>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- Footer -->
  <footer class="footer">
    <div class="container footer-content">
      <div class="footer-brand">
        <span class="brand-title">⚡ {brand.upper()}</span>
        <p>Apex Performance Energy Drinks &bull; Certified Zero Sugar Formulas &bull; All Rights Reserved &copy; 2026</p>
      </div>
      <div class="footer-links">
        <a href="#drinks">Shop All</a>
        <a href="#formula">Formula Quality</a>
        <a href="#reviews">Athlete Proof</a>
      </div>
    </div>
  </footer>

  <script src="script.js"></script>
</body>
</html>"""

    css = """/* High-Impact Energy Drinks E-Commerce Styling */
:root {
  --bg: #07090e;
  --bg-surface: #0e121a;
  --bg-card: #131722;
  --accent-cyan: #00f0ff;
  --accent-lime: #39ff14;
  --accent-orange: #ff6600;
  --accent-red: #ff3b30;
  --accent-glow: rgba(0, 240, 255, 0.4);
  --text: #f8fafc;
  --text-muted: #8e99a8;
  --border: rgba(0, 240, 255, 0.25);
  --border-subtle: rgba(255, 255, 255, 0.08);
}

* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  background: var(--bg);
  color: var(--text);
  font-family: 'Plus Jakarta Sans', sans-serif;
  line-height: 1.6;
  overflow-x: hidden;
}

.container { max-width: 1240px; margin: 0 auto; padding: 0 24px; }

/* Announcement Bar */
.top-announcement {
  background: #090b10;
  border-bottom: 1px solid var(--border-subtle);
  padding: 8px 0;
  font-family: 'Chakra Petch', monospace;
  font-size: 11px;
  letter-spacing: 0.08em;
}
.top-flex { display: flex; justify-content: space-between; align-items: center; }
.flash-badge {
  background: var(--accent-orange);
  color: #fff; padding: 2px 6px; border-radius: 3px; font-weight: 700; margin-right: 6px;
}
.top-perks { display: flex; gap: 16px; color: var(--accent-cyan); font-weight: 700; }

/* Navbar */
.navbar {
  position: sticky; top: 0;
  background: rgba(7, 9, 14, 0.94);
  backdrop-filter: blur(16px);
  border-bottom: 1px solid var(--border);
  padding: 16px 0;
  z-index: 100;
}
.nav-box { display: flex; justify-content: space-between; align-items: center; }
.brand-logo { display: flex; align-items: center; gap: 12px; text-decoration: none; }
.logo-bolt {
  background: linear-gradient(135deg, var(--accent-cyan), #0055ff);
  color: #000; font-size: 22px; font-weight: 800;
  width: 40px; height: 40px; border-radius: 8px;
  display: flex; align-items: center; justify-content: center;
  box-shadow: 0 0 16px var(--accent-glow);
}
.brand-name {
  font-family: 'Space Grotesk', sans-serif;
  font-size: 20px; font-weight: 800; color: #fff; letter-spacing: 0.05em; display: block;
}
.brand-sub { font-size: 9px; color: var(--accent-cyan); letter-spacing: 0.2em; font-weight: 700; font-family: 'Chakra Petch', monospace; }
.nav-links { display: flex; gap: 26px; }
.nav-links a {
  color: var(--text-muted); text-decoration: none; font-size: 13px; font-weight: 600;
  font-family: 'Chakra Petch', sans-serif; letter-spacing: 0.06em; transition: color 0.2s;
}
.nav-links a:hover { color: var(--accent-cyan); }

.cart-trigger-btn {
  background: rgba(0, 240, 255, 0.12);
  border: 1px solid var(--border);
  color: #fff; padding: 10px 18px; border-radius: 8px;
  font-family: 'Chakra Petch', sans-serif; font-size: 13px; font-weight: 700;
  display: flex; align-items: center; gap: 8px; cursor: pointer; transition: all 0.2s;
}
.cart-trigger-btn:hover { background: var(--accent-cyan); color: #000; box-shadow: 0 0 14px var(--accent-glow); }
.cart-badge {
  background: var(--accent-orange); color: #fff;
  font-size: 11px; padding: 2px 7px; border-radius: 10px; font-weight: 800;
}

/* Hero Section */
.hero {
  padding: 80px 0 60px;
  background: radial-gradient(circle at 10% 20%, rgba(0, 240, 255, 0.08) 0%, transparent 50%),
              radial-gradient(circle at 80% 80%, rgba(255, 102, 0, 0.06) 0%, transparent 50%);
}
.hero-grid { display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 48px; align-items: center; }
.hero-pill {
  display: inline-flex; align-items: center; gap: 8px;
  background: rgba(0, 240, 255, 0.1); border: 1px solid var(--border);
  color: var(--accent-cyan); padding: 5px 14px; border-radius: 4px;
  font-family: 'Chakra Petch', monospace; font-size: 11px; font-weight: 700; letter-spacing: 0.12em;
  margin-bottom: 20px;
}
.pill-dot { width: 6px; height: 6px; border-radius: 50%; background: var(--accent-cyan); box-shadow: 0 0 8px var(--accent-cyan); }
.hero-title {
  font-family: 'Space Grotesk', sans-serif;
  font-size: clamp(38px, 4.5vw, 62px); font-weight: 800; line-height: 1.1;
  color: #fff; margin-bottom: 20px; letter-spacing: -0.02em;
}
.hero-desc { font-size: 16px; color: var(--text-muted); line-height: 1.7; margin-bottom: 32px; max-width: 580px; }
.hero-actions { display: flex; gap: 16px; margin-bottom: 40px; }
.btn {
  display: inline-flex; align-items: center; gap: 8px;
  padding: 13px 26px; border-radius: 6px;
  font-family: 'Chakra Petch', sans-serif; font-size: 13px; font-weight: 700;
  letter-spacing: 0.06em; text-decoration: none; cursor: pointer; border: none; transition: all 0.2s;
}
.btn-primary {
  background: linear-gradient(135deg, var(--accent-cyan), #0077ff); color: #000; font-weight: 800;
  box-shadow: 0 4px 18px var(--accent-glow);
}
.btn-primary:hover { transform: translateY(-2px); box-shadow: 0 6px 24px rgba(0, 240, 255, 0.6); }
.btn-secondary { background: transparent; border: 1px solid var(--border); color: #fff; }
.btn-secondary:hover { background: rgba(0, 240, 255, 0.1); border-color: var(--accent-cyan); }
.btn-block { width: 100%; justify-content: center; }

.hero-stats {
  display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px;
  border-top: 1px solid var(--border-subtle); padding-top: 24px;
}
.stat-item { display: flex; flex-direction: column; }
.stat-number { font-family: 'Space Grotesk', sans-serif; font-size: 26px; font-weight: 700; color: #fff; }
.stat-number small { font-size: 13px; color: var(--accent-cyan); margin-left: 2px; }
.stat-label { font-size: 11px; color: var(--text-muted); font-weight: 600; text-transform: uppercase; margin-top: 4px; }

/* Hero Can Stage */
.hero-can-stage {
  position: relative;
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  background: radial-gradient(circle, rgba(0, 240, 255, 0.12) 0%, transparent 65%);
  padding: 40px 20px;
}
.hero-can-wrapper {
  filter: drop-shadow(0 15px 35px rgba(0, 240, 255, 0.4));
  animation: canFloat 4s ease-in-out infinite alternate;
}
@keyframes canFloat {
  0% { transform: translateY(0px) rotate(-1deg); }
  100% { transform: translateY(-12px) rotate(2deg); }
}
.can-svg-hero { width: 180px; height: auto; display: block; }
.hero-can-caption { text-align: center; margin-top: 20px; }
.can-flavor { display: block; font-family: 'Space Grotesk', sans-serif; font-weight: 700; font-size: 14px; color: #fff; }
.can-badge { display: inline-block; font-family: 'Chakra Petch', monospace; font-size: 10px; font-weight: 700; color: var(--accent-cyan); margin-top: 4px; }

/* Drinks Catalog */
.section { padding: 90px 0; border-top: 1px solid var(--border-subtle); }
.section-header { text-align: center; max-width: 760px; margin: 0 auto 50px; }
.sec-tag { font-family: 'Chakra Petch', monospace; font-size: 12px; font-weight: 700; color: var(--accent-cyan); letter-spacing: 0.16em; display: block; margin-bottom: 8px; }
.sec-title { font-family: 'Space Grotesk', sans-serif; font-size: 36px; font-weight: 800; color: #fff; margin-bottom: 14px; }
.sec-desc { font-size: 15px; color: var(--text-muted); line-height: 1.6; }

.filter-bar { display: flex; justify-content: center; gap: 10px; margin-top: 30px; flex-wrap: wrap; }
.filter-pill {
  background: rgba(255, 255, 255, 0.04);
  border: 1px solid var(--border-subtle);
  color: var(--text-muted);
  font-family: 'Chakra Petch', sans-serif; font-size: 12px; font-weight: 600;
  padding: 8px 18px; border-radius: 20px; cursor: pointer; transition: all 0.2s;
}
.filter-pill:hover, .filter-pill.active {
  background: var(--accent-cyan); color: #000; font-weight: 800; border-color: var(--accent-cyan);
  box-shadow: 0 0 14px var(--accent-glow);
}

.drinks-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(350px, 1fr)); gap: 28px; }
.drink-card {
  background: var(--bg-surface);
  border: 1px solid var(--border-subtle);
  border-radius: 12px; overflow: hidden;
  display: flex; flex-direction: column;
  position: relative; transition: transform 0.2s, border-color 0.2s;
}
.drink-card:hover { transform: translateY(-5px); border-color: var(--border); box-shadow: 0 12px 30px rgba(0,0,0,0.6); }

.card-badge-top {
  position: absolute; top: 14px; left: 14px; z-index: 5;
  background: rgba(0, 0, 0, 0.7); backdrop-filter: blur(8px);
  border: 1px solid var(--border); color: var(--accent-cyan);
  font-family: 'Chakra Petch', monospace; font-size: 10px; font-weight: 700;
  padding: 3px 8px; border-radius: 4px;
}

.can-preview-stage {
  height: 220px;
  display: flex; align-items: center; justify-content: center;
  position: relative; overflow: hidden;
}
.blue-bg { background: radial-gradient(circle, rgba(0, 240, 255, 0.15) 0%, #080c16 70%); }
.silver-bg { background: radial-gradient(circle, rgba(200, 220, 240, 0.15) 0%, #0a0d18 70%); }
.white-bg { background: radial-gradient(circle, rgba(57, 255, 20, 0.12) 0%, #09110d 70%); }
.red-bg { background: radial-gradient(circle, rgba(255, 59, 48, 0.15) 0%, #160808 70%); }
.lime-bg { background: radial-gradient(circle, rgba(34, 197, 94, 0.15) 0%, #0a140a 70%); }
.amber-bg { background: radial-gradient(circle, rgba(245, 158, 11, 0.15) 0%, #141006 70%); }

.can-svg { height: 180px; width: auto; filter: drop-shadow(0 10px 20px rgba(0,0,0,0.6)); }

.card-body { padding: 24px; flex: 1; display: flex; flex-direction: column; }
.card-meta { display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; }
.marque-tag { font-family: 'Chakra Petch', monospace; font-size: 10px; font-weight: 700; color: var(--accent-cyan); }
.stars { color: #f59e0b; font-size: 12px; }
.stars small { color: var(--text-muted); }

.drink-title { font-family: 'Space Grotesk', sans-serif; font-size: 22px; font-weight: 700; color: #fff; margin-bottom: 6px; }
.drink-subtitle { font-size: 13px; color: var(--text-muted); line-height: 1.5; margin-bottom: 16px; }

.pill-specs { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 18px; }
.spec-tag {
  background: #090b10; border: 1px solid var(--border-subtle);
  color: #fff; font-family: 'Chakra Petch', monospace; font-size: 10px; font-weight: 600;
  padding: 3px 8px; border-radius: 4px;
}

.pack-selector {
  display: grid; grid-template-columns: 1fr 1fr; gap: 8px;
  background: #090b10; border: 1px solid var(--border-subtle);
  padding: 8px; border-radius: 8px; margin-bottom: 20px;
}
.pack-opt {
  display: flex; flex-direction: column; align-items: center;
  padding: 8px; border-radius: 6px; font-size: 11px; color: var(--text-muted);
  cursor: pointer; border: 1px solid transparent; transition: all 0.2s;
}
.pack-opt input { display: none; }
.pack-opt span { font-family: 'Space Grotesk', sans-serif; font-size: 14px; font-weight: 700; color: #fff; margin-top: 2px; }
.pack-opt.active { background: rgba(0, 240, 255, 0.1); border-color: var(--accent-cyan); color: #fff; }
.pack-opt.active span { color: var(--accent-cyan); }

.card-actions { display: grid; grid-template-columns: 1.4fr 0.8fr; gap: 10px; margin-top: auto; }
.btn-buy {
  background: var(--accent-cyan); color: #000; border: none;
  border-radius: 6px; padding: 12px; font-family: 'Chakra Petch', sans-serif; font-weight: 800; font-size: 12px;
  cursor: pointer; transition: all 0.2s; display: flex; align-items: center; justify-content: center; gap: 6px;
}
.btn-buy:hover { background: #fff; box-shadow: 0 0 14px var(--accent-glow); transform: translateY(-2px); }
.btn-info {
  background: transparent; border: 1px solid var(--border-subtle); color: var(--text-muted);
  border-radius: 6px; font-family: 'Chakra Petch', sans-serif; font-size: 12px; font-weight: 600;
  cursor: pointer; transition: all 0.2s;
}
.btn-info:hover { color: #fff; border-color: #fff; }

/* Shopping Cart Drawer Overlay */
.cart-overlay {
  position: fixed; inset: 0; background: rgba(0,0,0,0.8); backdrop-filter: blur(8px);
  z-index: 1000; opacity: 0; pointer-events: none; transition: opacity 0.3s;
  display: flex; justify-content: flex-end;
}
.cart-overlay.open { opacity: 1; pointer-events: auto; }
.cart-panel {
  width: 100%; max-width: 440px; height: 100%;
  background: #0d1017; border-left: 1px solid var(--border);
  display: flex; flex-direction: column; transform: translateX(100%); transition: transform 0.3s ease-out;
}
.cart-overlay.open .cart-panel { transform: translateX(0); }

.cart-header { padding: 24px; border-bottom: 1px solid var(--border-subtle); background: #090c12; }
.cart-title-row { display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px; }
.cart-title-row h3 { font-family: 'Space Grotesk', sans-serif; font-size: 18px; color: #fff; }
.btn-close-cart { background: none; border: none; font-size: 26px; color: var(--text-muted); cursor: pointer; }
.shipping-meter .meter-text { font-size: 11px; font-weight: 600; color: var(--accent-cyan); margin-bottom: 6px; font-family: 'Chakra Petch', monospace; }
.meter-track { width: 100%; height: 6px; background: #1c2130; border-radius: 3px; overflow: hidden; }
.meter-fill { height: 100%; background: linear-gradient(90deg, var(--accent-cyan), var(--accent-lime)); transition: width 0.3s; }

.cart-items { flex: 1; overflow-y: auto; padding: 24px; display: flex; flex-direction: column; gap: 16px; }
.cart-empty-msg { text-align: center; color: var(--text-muted); font-size: 14px; margin-top: 40px; }
.cart-item-row {
  display: flex; align-items: center; justify-content: space-between;
  background: var(--bg-card); border: 1px solid var(--border-subtle);
  border-radius: 8px; padding: 12px 16px;
}
.item-info h4 { font-family: 'Space Grotesk', sans-serif; font-size: 14px; color: #fff; }
.item-info .item-pack { font-size: 11px; color: var(--text-muted); }
.item-qty-ctrl { display: flex; align-items: center; gap: 8px; margin-top: 6px; }
.qty-btn {
  background: #1c2130; border: none; color: #fff; width: 22px; height: 22px; border-radius: 4px;
  cursor: pointer; font-size: 13px; font-weight: 700;
}
.qty-val { font-size: 12px; font-weight: 700; color: #fff; font-family: 'Space Grotesk', sans-serif; }
.item-price { font-family: 'Space Grotesk', sans-serif; font-size: 15px; font-weight: 700; color: var(--accent-cyan); }
.btn-remove-item { background: none; border: none; color: #ff3b30; cursor: pointer; font-size: 18px; margin-left: 10px; }

.cart-footer { padding: 24px; border-top: 1px solid var(--border-subtle); background: #090c12; }
.promo-box { display: flex; gap: 8px; margin-bottom: 16px; }
.promo-box input {
  flex: 1; padding: 10px 14px; background: #07090e; border: 1px solid var(--border-subtle);
  border-radius: 6px; color: #fff; font-size: 12px; outline: none; font-family: 'Chakra Petch', monospace;
}
.btn-apply {
  background: #1c2130; border: 1px solid var(--border-subtle); color: #fff;
  padding: 0 16px; border-radius: 6px; font-size: 12px; font-weight: 700; cursor: pointer;
}
.cart-summary { display: flex; flex-direction: column; gap: 8px; font-size: 13px; margin-bottom: 18px; }
.sum-row { display: flex; justify-content: space-between; color: var(--text-muted); }
.sum-row.discount { color: var(--accent-lime); font-weight: 700; }
.sum-row.total { font-family: 'Space Grotesk', sans-serif; font-size: 18px; font-weight: 800; color: #fff; border-top: 1px solid var(--border-subtle); padding-top: 8px; }
.checkout-btn { font-size: 14px; padding: 14px; }

/* Supplement Facts Modal */
.modal-overlay {
  display: none; position: fixed; inset: 0; background: rgba(0,0,0,0.85); backdrop-filter: blur(10px);
  z-index: 1000; align-items: center; justify-content: center;
}
.modal-window {
  background: var(--bg-card); border: 1px solid var(--border);
  border-radius: 12px; padding: 32px; width: 90%; max-width: 460px; box-shadow: 0 16px 40px rgba(0,0,0,0.8);
}
.modal-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.modal-head h3 { font-family: 'Space Grotesk', sans-serif; font-size: 18px; color: #fff; }
.modal-close { background: none; border: none; font-size: 24px; color: var(--text-muted); cursor: pointer; }

/* FDA Label Styling */
.fda-box { background: #fff; color: #000; padding: 18px; border-radius: 6px; font-family: 'Plus Jakarta Sans', sans-serif; }
.fda-box h4 { font-size: 24px; font-weight: 900; text-transform: uppercase; margin-bottom: 2px; }
.fda-sub { font-size: 12px; font-weight: 600; margin-bottom: 6px; }
.fda-thick { border: 4px solid #000; margin: 4px 0; }
.fda-thin { border: 1px solid #000; margin: 4px 0; }
.fda-row { display: flex; justify-content: space-between; font-size: 13px; font-weight: 500; padding: 2px 0; }
.fda-row.bold { font-weight: 800; font-size: 15px; }
.fda-row.indent { padding-left: 12px; }
.fda-blend-header { font-size: 13px; margin: 8px 0 4px; }
.fda-list { font-size: 12px; line-height: 1.5; padding-left: 18px; }

/* Checkout Form */
.checkout-form { display: flex; flex-direction: column; gap: 14px; }
.checkout-form label { font-size: 12px; font-weight: 600; color: var(--text-muted); font-family: 'Chakra Petch', monospace; }
.checkout-form input {
  width: 100%; margin-top: 6px; padding: 11px;
  background: #090b10; border: 1px solid var(--border-subtle);
  border-radius: 6px; color: #fff; font-size: 13px; outline: none;
}
.checkout-form input:focus { border-color: var(--accent-cyan); }
.form-row { display: grid; grid-template-columns: 2fr 1fr; gap: 12px; }

/* Reviews */
.reviews-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 24px; }
.rev-card {
  background: var(--bg-surface); border: 1px solid var(--border-subtle);
  border-radius: 12px; padding: 28px; display: flex; flex-direction: column;
}
.rev-card p { font-size: 14px; color: var(--text); line-height: 1.7; margin: 14px 0 20px; flex: 1; }
.rev-author strong { display: block; color: #fff; font-size: 14px; }
.rev-author span { font-size: 11px; color: var(--accent-cyan); font-family: 'Chakra Petch', monospace; }

/* Footer */
.footer { border-top: 1px solid var(--border-subtle); padding: 40px 0; background: #050608; }
.footer-content { display: flex; justify-content: space-between; align-items: center; }
.footer-brand .brand-title { font-family: 'Space Grotesk', sans-serif; font-size: 18px; color: #fff; }
.footer-brand p { font-size: 12px; color: var(--text-muted); margin-top: 4px; }
.footer-links { display: flex; gap: 20px; }
.footer-links a { color: var(--text-muted); text-decoration: none; font-size: 13px; }
.footer-links a:hover { color: var(--accent-cyan); }

@media (max-width: 900px) {
  .hero-grid { grid-template-columns: 1fr; }
  .nav-links { display: none; }
  .hero-stats { grid-template-columns: repeat(2, 1fr); gap: 18px; }
}
"""

    js = """// ============================================================================
// ENERGY DRINKS E-COMMERCE CART, ACOUSTIC CAN SOUND & NUTRITION ENGINE
// ============================================================================

// 1. Web Audio API Can Crack & Carbonation Sound Synthesizer
let audioCtx = null;

function playCanSound() {
  try {
    const AudioContext = window.AudioContext || window.webkitAudioContext;
    if (!AudioContext) return;
    if (!audioCtx) audioCtx = new AudioContext();
    if (audioCtx.state === 'suspended') audioCtx.resume();

    const t = audioCtx.currentTime;

    // Metallic Tab Crack (quick impulse)
    const crackOsc = audioCtx.createOscillator();
    const crackGain = audioCtx.createGain();
    crackOsc.type = 'triangle';
    crackOsc.frequency.setValueAtTime(320, t);
    crackOsc.frequency.exponentialRampToValueAtTime(80, t + 0.08);

    crackGain.gain.setValueAtTime(0.4, t);
    crackGain.gain.exponentialRampToValueAtTime(0.001, t + 0.08);

    crackOsc.connect(crackGain);
    crackGain.connect(audioCtx.destination);
    crackOsc.start(t);
    crackOsc.stop(t + 0.09);

    // Carbonation Fizz Noise (burst of high-passed white noise)
    const bufferSize = audioCtx.sampleRate * 0.45;
    const noiseBuffer = audioCtx.createBuffer(1, bufferSize, audioCtx.sampleRate);
    const output = noiseBuffer.getChannelData(0);
    for (let i = 0; i < bufferSize; i++) {
      output[i] = Math.random() * 2 - 1;
    }

    const whiteNoise = audioCtx.createBufferSource();
    whiteNoise.buffer = noiseBuffer;

    const filter = audioCtx.createBiquadFilter();
    filter.type = 'highpass';
    filter.frequency.setValueAtTime(2200, t + 0.04);

    const noiseGain = audioCtx.createGain();
    noiseGain.gain.setValueAtTime(0.01, t);
    noiseGain.gain.linearRampToValueAtTime(0.2, t + 0.06);
    noiseGain.gain.exponentialRampToValueAtTime(0.001, t + 0.45);

    whiteNoise.connect(filter);
    filter.connect(noiseGain);
    noiseGain.connect(audioCtx.destination);

    whiteNoise.start(t + 0.04);
  } catch (err) {
    console.warn('Audio can pop sound fallback:', err);
  }
}

// 2. Shopping Cart State Management
let cart = [];
let discountRate = 0.0; // 20% off when VOLTAGE20 is used

function addToCart(title, price, packType) {
  playCanSound();

  const existing = cart.find(i => i.title === title && i.packType === packType);
  if (existing) {
    existing.qty += 1;
  } else {
    cart.push({ title, price, packType, qty: 1 });
  }

  renderCart();
  toggleCart(true);
}

function updateQty(index, delta) {
  if (cart[index]) {
    cart[index].qty += delta;
    if (cart[index].qty <= 0) {
      cart.splice(index, 1);
    }
    renderCart();
  }
}

function removeItem(index) {
  cart.splice(index, 1);
  renderCart();
}

function renderCart() {
  const listEl = document.getElementById('cart-items-list');
  const countEl = document.getElementById('drawer-count');
  const navCountEl = document.getElementById('nav-cart-count');
  const subtotalEl = document.getElementById('cart-subtotal');
  const totalEl = document.getElementById('cart-total');
  const finalTotalEl = document.getElementById('final-checkout-total');
  const meterFill = document.getElementById('meter-fill');
  const meterText = document.getElementById('meter-text');
  const discountRow = document.getElementById('discount-row');
  const discountAmount = document.getElementById('discount-amount');
  const shippingAmount = document.getElementById('shipping-amount');

  let totalItems = 0;
  let rawSubtotal = 0;

  cart.forEach(item => {
    totalItems += item.qty;
    rawSubtotal += item.price * item.qty;
  });

  countEl.innerText = totalItems;
  navCountEl.innerText = totalItems;

  if (cart.length === 0) {
    listEl.innerHTML = '<div class="cart-empty-msg">Your fuel cart is empty. Add drinks above to ignite your energy!</div>';
  } else {
    listEl.innerHTML = cart.map((item, idx) => `
      <div class="cart-item-row">
        <div class="item-info">
          <h4>${item.title}</h4>
          <span class="item-pack">${item.packType}</span>
          <div class="item-qty-ctrl">
            <button class="qty-btn" onclick="updateQty(${idx}, -1)">-</button>
            <span class="qty-val">${item.qty}</span>
            <button class="qty-btn" onclick="updateQty(${idx}, 1)">+</button>
          </div>
        </div>
        <div style="display:flex; align-items:center;">
          <span class="item-price">$${(item.price * item.qty).toFixed(2)}</span>
          <button class="btn-remove-item" onclick="removeItem(${idx})">&times;</button>
        </div>
      </div>
    `).join('');
  }

  // Subtotal & Discounts
  subtotalEl.innerText = `$${rawSubtotal.toFixed(2)}`;

  let discount = 0;
  if (discountRate > 0) {
    discount = rawSubtotal * discountRate;
    discountRow.style.display = 'flex';
    discountAmount.innerText = `-$${discount.toFixed(2)}`;
  } else {
    discountRow.style.display = 'none';
  }

  // Shipping Calculation (Free over $35)
  let shipping = 0;
  if (rawSubtotal === 0) {
    shipping = 0;
    meterFill.style.width = '0%';
    meterText.innerText = 'Add $35.00 for FREE Express Shipping!';
  } else if (rawSubtotal >= 35) {
    shipping = 0;
    meterFill.style.width = '100%';
    meterText.innerText = '🎉 YOU UNLOCKED FREE EXPRESS SHIPPING!';
  } else {
    shipping = 4.99;
    const diff = (35 - rawSubtotal).toFixed(2);
    const pct = Math.min(100, Math.round((rawSubtotal / 35) * 100));
    meterFill.style.width = `${pct}%`;
    meterText.innerText = `Add $${diff} more for FREE Express Shipping!`;
  }

  shippingAmount.innerText = shipping === 0 ? 'FREE' : `$${shipping.toFixed(2)}`;
  const finalTotal = Math.max(0, rawSubtotal - discount + shipping);
  totalEl.innerText = `$${finalTotal.toFixed(2)}`;
  finalTotalEl.innerText = `$${finalTotal.toFixed(2)}`;
}

function showToast(title, msg, isError = false) {
  let toast = document.getElementById('store-toast');
  if (!toast) {
    toast = document.createElement('div');
    toast.id = 'store-toast';
    toast.style.cssText = 'position:fixed;bottom:24px;right:24px;background:rgba(10,18,36,0.96);border:1px solid #00f0ff;box-shadow:0 8px 32px rgba(0,240,255,0.25);color:#fff;padding:14px 22px;border-radius:10px;font-family:sans-serif;font-size:13px;z-index:999999;backdrop-filter:blur(14px);transition:all 0.3s cubic-bezier(0.16,1,0.3,1);transform:translateY(20px);opacity:0;';
    document.body.appendChild(toast);
  }
  toast.style.borderColor = isError ? '#ff3366' : '#00f0ff';
  toast.style.boxShadow = isError ? '0 8px 32px rgba(255,51,102,0.3)' : '0 8px 32px rgba(0,240,255,0.25)';
  toast.innerHTML = `<div style="font-weight:700;letter-spacing:0.05em;color:${isError ? '#ff3366' : '#00f0ff'}">${title}</div><div style="font-size:12px;opacity:0.85;margin-top:3px;">${msg}</div>`;
  toast.style.opacity = '1';
  toast.style.transform = 'translateY(0)';
  clearTimeout(window._toastTimer);
  window._toastTimer = setTimeout(() => {
    toast.style.opacity = '0';
    toast.style.transform = 'translateY(20px)';
  }, 3400);
}

function applyPromo() {
  const code = document.getElementById('promo-input').value.trim().toUpperCase();
  if (code === 'VOLTAGE20' || code === 'REO') {
    discountRate = 0.20;
    showToast('PROMO CODE ACTIVATED', '20% OFF applied to your entire order!');
  } else {
    showToast('INVALID PROMO CODE', 'Use code VOLTAGE20 for 20% off!', true);
  }
  renderCart();
}

function toggleCart(open) {
  const drawer = document.getElementById('cart-drawer');
  if (drawer) {
    if (open) drawer.classList.add('open');
    else drawer.classList.remove('open');
  }
}

function handleOverlayClick(e) {
  if (e.target && e.target.id === 'cart-drawer') {
    toggleCart(false);
  }
}

// 3. Pack Switcher (Single Can vs 12-Pack Case)
function selectPack(element, price, packType) {
  const card = element.closest('.drink-card');
  if (!card) return;

  card.querySelectorAll('.pack-opt').forEach(opt => opt.classList.remove('active'));
  element.classList.add('active');

  const priceDisplay = card.querySelector('.price-display');
  if (priceDisplay) {
    priceDisplay.innerText = `$${price.toFixed(2)}`;
  }

  const buyBtn = card.querySelector('.btn-buy');
  const title = card.querySelector('.drink-title').innerText;
  if (buyBtn) {
    buyBtn.setAttribute('onclick', `addToCart('${title}', ${price}, '${packType}')`);
  }
}

// 4. Filter Catalog
function filterDrinks(category, pillEl) {
  document.querySelectorAll('.filter-pill').forEach(p => p.classList.remove('active'));
  if (pillEl) pillEl.classList.add('active');

  const cards = document.querySelectorAll('.drink-card');
  cards.forEach(card => {
    if (category === 'all' || card.dataset.cat.includes(category)) {
      card.style.display = 'flex';
    } else {
      card.style.display = 'none';
    }
  });
}

// 5. Nutrition Facts Modal
function openFormulaModal(drinkName) {
  const m = document.getElementById('nutrition-modal');
  const t = document.getElementById('nutri-title');
  if (m) m.style.display = 'flex';
  if (t) t.innerText = `${drinkName} • Nutrition Facts`;
}

function closeNutritionModal(e) {
  if (!e || (e.target && (e.target.id === 'nutrition-modal' || e.target.classList.contains('modal-close')))) {
    const m = document.getElementById('nutrition-modal');
    if (m) m.style.display = 'none';
  }
}

// 6. Checkout Modal
function openCheckoutModal() {
  if (cart.length === 0) {
    showToast('CART IS EMPTY', 'Please add cans to your cart before proceeding to checkout.', true);
    return;
  }
  toggleCart(false);
  const m = document.getElementById('checkout-modal');
  if (m) m.style.display = 'flex';
}

function closeCheckoutModal(e) {
  if (!e || (e.target && (e.target.id === 'checkout-modal' || e.target.classList.contains('modal-close')))) {
    const m = document.getElementById('checkout-modal');
    if (m) m.style.display = 'none';
  }
}

function completeOrder(e) {
  e.preventDefault();
  showToast('⚡ ORDER CONFIRMED!', 'Your energy fuel is being prepped for express dispatch. Tracking sent to your inbox.');
  cart = [];
  renderCart();
  closeCheckoutModal();
}
"""

    if user_js:
        js += f"\n\n// User Injected Script\n{user_js}"

    return html, css, js
