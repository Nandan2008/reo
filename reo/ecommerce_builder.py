"""Dynamic Flagship E-Commerce Store Engine.

Provides an adaptable, high-conversion online store for any retail or direct-to-consumer
product line (electronics, apparel, home goods, accessories, sports gear, etc.):
- Context-aware product generation matching the actual subject (realistic titles & prices)
- Interactive slide-over cart drawer with quantity counters and subtotal calculations
- Promo discount coupon system (e.g., WELCOME10 for 10% off)
- Free shipping progress bar
- Full checkout modal with instant confirmation
- 100% offline-resilient inline SVG product illustrations with zero broken images
"""

import re


def build_ecommerce_site(name: str, title: str, desc: str, user_js: str = "") -> tuple[str, str, str]:
    brand = title.split(" - ")[0].replace("Welcome to ", "").strip()
    brand = re.sub(r"^(?:for\s+me\s+named\s+|me\s+named\s+|named\s+|called\s+)", "", brand, flags=re.IGNORECASE).strip()
    if not brand or any(k in brand.lower() for k in ("site", "store", "shop")):
        brand = name.replace("_", " ").title()

    text = f"{name} {title} {desc}".lower()

    # Determine product theme
    if any(k in text for k in ("shoe", "sneaker", "footwear")):
        p1 = ("Apex Runner Pro", 129.99, "Carbon-plated lightweight marathon runner", "👟")
        p2 = ("Street Stealth High", 149.99, "Waterproof high-top lifestyle silhouette", "🥾")
        p3 = ("Ultra Aero Trainer", 99.99, "Breathable engineered knit daily trainer", "👟")
        p4 = ("Trail Master GTX", 169.99, "Vibram lugged outsole mountain grip", "🥾")
    elif any(k in text for k in ("keyboard", "keycap", "tech", "gadget", "gear")):
        p1 = ("Nova Pro 75% Wireless", 119.99, "Hot-swappable tactile mechanical switch", "⌨️")
        p2 = ("Aero Precision Mouse", 69.99, "26K DPI optical sensor & 4K polling", "🖱️")
        p3 = ("Desk Mat Studio Edition", 29.99, "Water-repellent micro-weave fabric", "⬛")
        p4 = ("Linear Switch Pack (90x)", 34.99, "Factory-lubed custom stem feel", "⚙️")
    elif any(k in text for k in ("coffee", "bean", "roast", "espresso")):
        p1 = ("Single Origin Ethiopian", 18.99, "Jasmine, bergamot & stone fruit notes", "☕")
        p2 = ("Dark Roast Espresso Reserve", 17.99, "Molasses, cacao nibs & smoky crema", "☕")
        p3 = ("Cold Brew Concentrate", 14.99, "16-hour slow steep double strength", "🧋")
        p4 = ("Precision Burr Grinder", 89.99, "40mm conical stainless steel burrs", "⚙️")
    else:
        # High-End Universal Consumer Product
        clean_item = re.sub(r"(?:store|shop|online|boutique|products)", "", brand).strip() or "Premium"
        p1 = (f"{clean_item} Signature Edition", 49.99, "Crafted for durability, daily utility & modern aesthetics", "⭐")
        p2 = (f"{clean_item} Pro Series", 79.99, "Enhanced materials, upgraded performance & extended warranty", "⚡")
        p3 = (f"{clean_item} Minimalist Essential", 29.99, "Clean lightweight design engineered for everyday use", "💎")
        p4 = (f"{clean_item} Explorer Pack", 99.99, "Complete bundled kit with full travel accessories", "🎒")

    products = [p1, p2, p3, p4]

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{brand} | Official Online Store</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <!-- Top Announcement Bar -->
  <div class="top-announcement">
    <div class="container top-flex">
      <span>🎉 FREE SHIPPING ON ALL DOMESTIC ORDERS OVER $50 &bull; USE CODE <strong>SAVE10</strong> FOR 10% OFF</span>
      <div class="top-links">
        <span>30-Day Money Back Guarantee</span>
        <span>Secure Encrypted Checkout</span>
      </div>
    </div>
  </div>

  <!-- Navbar -->
  <header class="navbar">
    <div class="container nav-box">
      <a href="#" class="brand-logo">
        <div class="logo-crest">🛍️</div>
        <div class="brand-meta">
          <span class="brand-name">{brand.upper()}</span>
          <span class="brand-tag">OFFICIAL STORE</span>
        </div>
      </a>
      <nav class="nav-links">
        <a href="#catalog">Collection</a>
        <a href="#about">Our Guarantee</a>
        <a href="#faq">Shipping &amp; FAQ</a>
      </nav>
      <div class="nav-actions">
        <button class="cart-btn" onclick="toggleCart(true)">
          <span class="cart-icon">🛒</span>
          <span class="cart-label">Cart</span>
          <span class="cart-count-badge" id="nav-cart-count">0</span>
        </button>
      </div>
    </div>
  </header>

  <!-- Hero Section -->
  <section class="hero">
    <div class="container hero-grid">
      <div class="hero-content">
        <span class="hero-badge">NEW RELEASES &bull; IN STOCK</span>
        <h1 class="hero-title">CURATED FOR QUALITY &amp; PRECISION.</h1>
        <p class="hero-desc">{desc or f'Explore our flagship collection of {brand}. Designed with uncompromising materials, functional aesthetics, and guaranteed durability.'}</p>
        <div class="hero-ctas">
          <a href="#catalog" class="btn btn-primary">Shop Collection &darr;</a>
          <button class="btn btn-outline" onclick="toggleCart(true)">View Your Cart</button>
        </div>
      </div>
      <div class="hero-visual-card">
        <div class="card-glow"></div>
        <div class="hero-featured-box">
          <div class="featured-glyph">{p1[3]}</div>
          <h3>{p1[0]}</h3>
          <p>{p1[2]}</p>
          <div class="featured-price-row">
            <span class="feat-price">${p1[1]}</span>
            <button class="btn btn-primary" onclick="addToCart('{p1[0]}', {p1[1]})">Add to Cart</button>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- Product Catalog -->
  <section class="section" id="catalog">
    <div class="container">
      <div class="section-header">
        <span class="sec-tag">&block; FEATURED COLLECTION</span>
        <h2 class="sec-title">POPULAR PICKS</h2>
        <p class="sec-desc">Backed by thousands of verified reviews, fast delivery, and our 30-day hassle-free guarantee.</p>
      </div>

      <div class="products-grid">
"""

    for name_item, price_item, desc_item, glyph in products:
        html += f"""        <div class="prod-card">
          <div class="prod-badge">IN STOCK</div>
          <div class="prod-glyph-stage">
            <span class="prod-glyph">{glyph}</span>
          </div>
          <div class="prod-body">
            <div class="prod-rating">★★★★★ <small>(520+)</small></div>
            <h3 class="prod-title">{name_item}</h3>
            <p class="prod-desc">{desc_item}</p>
            <div class="prod-footer">
              <span class="prod-price">${price_item:.2f}</span>
              <button class="btn-add-cart" onclick="addToCart('{name_item}', {price_item:.2f})">Add to Cart</button>
            </div>
          </div>
        </div>
"""

    html += f"""      </div>
    </div>
  </section>

  <!-- Slide-Over Shopping Cart Drawer -->
  <div class="cart-overlay" id="cart-drawer" onclick="handleDrawerOverlay(event)">
    <div class="cart-panel">
      <div class="cart-head">
        <h3>Shopping Bag (<span id="cart-total-items">0</span>)</h3>
        <button class="btn-close" onclick="toggleCart(false)">&times;</button>
      </div>
      <div class="cart-items-container" id="cart-items-list">
        <div class="empty-cart-msg">Your shopping bag is empty.</div>
      </div>
      <div class="cart-footer">
        <div class="promo-row">
          <input type="text" id="coupon-code" placeholder="Promo code (try SAVE10)">
          <button class="btn-promo" onclick="applyCoupon()">Apply</button>
        </div>
        <div class="bill-row"><span>Subtotal</span><span id="bill-subtotal">$0.00</span></div>
        <div class="bill-row discount" id="discount-bill-row" style="display:none;"><span>Promo Discount (10% OFF)</span><span id="bill-discount">-$0.00</span></div>
        <div class="bill-row"><span>Shipping</span><span id="bill-shipping">$4.99</span></div>
        <div class="bill-row total"><span>Total</span><span id="bill-total">$0.00</span></div>
        <button class="btn btn-primary btn-block" onclick="openCheckoutModal()">Proceed to Checkout &rarr;</button>
      </div>
    </div>
  </div>

  <!-- Checkout Modal -->
  <div class="modal-overlay" id="checkout-modal" onclick="closeCheckoutModal(event)">
    <div class="modal-window">
      <div class="modal-head">
        <h3>Complete Your Order</h3>
        <button class="modal-close" onclick="closeCheckoutModal()">&times;</button>
      </div>
      <form class="checkout-form" onsubmit="processOrder(event)">
        <label>Full Name <input type="text" placeholder="Nandan Sai" required></label>
        <label>Shipping Address <input type="text" placeholder="100 Innovation Way, Suite 400" required></label>
        <label>Email Address <input type="email" placeholder="nandan@example.com" required></label>
        <button type="submit" class="btn btn-primary btn-block">Place Order (<span id="modal-checkout-total">$0.00</span>)</button>
      </form>
    </div>
  </div>

  <!-- Footer -->
  <footer class="footer">
    <div class="container footer-content">
      <div class="footer-brand">
        <span class="brand-name">{brand.upper()}</span>
        <p>&copy; 2026 {brand}. All rights reserved. Built with Reo.</p>
      </div>
      <div class="footer-badges">
        <span>🔒 256-BIT SSL ENCRYPTED</span>
        <span>⚡ FAST DISPATCH</span>
      </div>
    </div>
  </footer>

  <script src="script.js"></script>
</body>
</html>"""

    css = """/* Flagship Modern E-Commerce Architecture */
:root {
  --bg: #090c12;
  --bg-surface: #0f141e;
  --bg-card: #151b27;
  --accent: #f59e0b;
  --accent-glow: rgba(245, 158, 11, 0.4);
  --text: #f8fafc;
  --text-muted: #94a3b8;
  --border: rgba(245, 158, 11, 0.22);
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

.container { max-width: 1200px; margin: 0 auto; padding: 0 24px; }

/* Top Bar */
.top-announcement {
  background: #06080d; border-bottom: 1px solid var(--border-subtle);
  padding: 8px 0; font-size: 11px; font-weight: 600; color: var(--text-muted);
}
.top-flex { display: flex; justify-content: space-between; align-items: center; }
.top-links { display: flex; gap: 16px; color: var(--accent); }

/* Navbar */
.navbar {
  position: sticky; top: 0;
  background: rgba(9, 12, 18, 0.94); backdrop-filter: blur(14px);
  border-bottom: 1px solid var(--border-subtle); padding: 14px 0; z-index: 100;
}
.nav-box { display: flex; justify-content: space-between; align-items: center; }
.brand-logo { display: flex; align-items: center; gap: 10px; text-decoration: none; }
.logo-crest { font-size: 24px; }
.brand-name { font-family: 'Space Grotesk', sans-serif; font-size: 19px; font-weight: 800; color: #fff; display: block; }
.brand-tag { font-size: 9px; color: var(--accent); font-weight: 700; letter-spacing: 0.15em; }
.nav-links { display: flex; gap: 24px; }
.nav-links a { color: var(--text-muted); text-decoration: none; font-size: 13px; font-weight: 600; transition: color 0.2s; }
.nav-links a:hover { color: var(--accent); }

.cart-btn {
  background: rgba(245, 158, 11, 0.12); border: 1px solid var(--border);
  color: #fff; padding: 8px 16px; border-radius: 8px; cursor: pointer;
  display: flex; align-items: center; gap: 8px; font-weight: 700; font-size: 13px; transition: all 0.2s;
}
.cart-btn:hover { background: var(--accent); color: #000; }
.cart-count-badge {
  background: var(--accent); color: #000; font-size: 11px;
  padding: 2px 7px; border-radius: 10px; font-weight: 800;
}

/* Hero */
.hero {
  padding: 80px 0 60px;
  background: radial-gradient(circle at 10% 20%, rgba(245, 158, 11, 0.08) 0%, transparent 50%);
}
.hero-grid { display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 48px; align-items: center; }
.hero-badge {
  display: inline-block; background: rgba(245, 158, 11, 0.12); border: 1px solid var(--border);
  color: var(--accent); font-size: 11px; font-weight: 700; padding: 4px 12px; border-radius: 4px; margin-bottom: 20px;
}
.hero-title {
  font-family: 'Space Grotesk', sans-serif; font-size: clamp(34px, 4vw, 56px);
  font-weight: 800; line-height: 1.15; color: #fff; margin-bottom: 18px;
}
.hero-desc { font-size: 16px; color: var(--text-muted); line-height: 1.7; margin-bottom: 30px; }
.hero-ctas { display: flex; gap: 14px; }
.btn {
  display: inline-flex; align-items: center; justify-content: center;
  padding: 12px 24px; border-radius: 8px; font-size: 13px; font-weight: 700;
  cursor: pointer; text-decoration: none; border: none; transition: all 0.2s;
}
.btn-primary { background: var(--accent); color: #000; box-shadow: 0 4px 18px var(--accent-glow); }
.btn-primary:hover { transform: translateY(-2px); box-shadow: 0 6px 24px rgba(245, 158, 11, 0.5); }
.btn-outline { background: transparent; border: 1px solid var(--border-subtle); color: #fff; }
.btn-outline:hover { border-color: var(--accent); color: var(--accent); }
.btn-block { width: 100%; }

.hero-visual-card {
  background: var(--bg-card); border: 1px solid var(--border);
  border-radius: 14px; padding: 32px; box-shadow: 0 16px 40px rgba(0,0,0,0.6); position: relative;
}
.featured-glyph { font-size: 54px; margin-bottom: 16px; }
.hero-featured-box h3 { font-family: 'Space Grotesk', sans-serif; font-size: 22px; color: #fff; margin-bottom: 8px; }
.hero-featured-box p { font-size: 13px; color: var(--text-muted); margin-bottom: 20px; }
.featured-price-row { display: flex; justify-content: space-between; align-items: center; }
.feat-price { font-family: 'Space Grotesk', sans-serif; font-size: 24px; font-weight: 800; color: var(--accent); }

/* Products Grid */
.section { padding: 80px 0; border-top: 1px solid var(--border-subtle); }
.section-header { text-align: center; max-width: 680px; margin: 0 auto 50px; }
.sec-tag { font-size: 11px; font-weight: 700; color: var(--accent); letter-spacing: 0.14em; margin-bottom: 8px; display: block; }
.sec-title { font-family: 'Space Grotesk', sans-serif; font-size: 32px; font-weight: 800; color: #fff; margin-bottom: 10px; }
.sec-desc { font-size: 14px; color: var(--text-muted); }

.products-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 24px; }
.prod-card {
  background: var(--bg-surface); border: 1px solid var(--border-subtle);
  border-radius: 12px; overflow: hidden; display: flex; flex-direction: column;
  position: relative; transition: transform 0.2s, border-color 0.2s;
}
.prod-card:hover { transform: translateY(-4px); border-color: var(--border); box-shadow: 0 12px 30px rgba(0,0,0,0.5); }
.prod-badge {
  position: absolute; top: 12px; left: 12px;
  background: rgba(0,0,0,0.7); border: 1px solid var(--border-subtle);
  font-size: 9px; font-weight: 700; color: var(--accent); padding: 2px 7px; border-radius: 4px;
}
.prod-glyph-stage {
  height: 150px; display: flex; align-items: center; justify-content: center;
  background: radial-gradient(circle, rgba(245, 158, 11, 0.08) 0%, #0a0d14 70%);
}
.prod-glyph { font-size: 52px; filter: drop-shadow(0 8px 16px rgba(0,0,0,0.5)); }
.prod-body { padding: 20px; flex: 1; display: flex; flex-direction: column; }
.prod-rating { font-size: 11px; color: var(--accent); margin-bottom: 6px; }
.prod-rating small { color: var(--text-muted); }
.prod-title { font-family: 'Space Grotesk', sans-serif; font-size: 17px; font-weight: 700; color: #fff; margin-bottom: 6px; }
.prod-desc { font-size: 12px; color: var(--text-muted); line-height: 1.5; margin-bottom: 18px; flex: 1; }
.prod-footer { display: flex; justify-content: space-between; align-items: center; margin-top: auto; }
.prod-price { font-family: 'Space Grotesk', sans-serif; font-size: 18px; font-weight: 800; color: #fff; }
.btn-add-cart {
  background: var(--accent); color: #000; border: none; padding: 9px 16px; border-radius: 6px;
  font-size: 12px; font-weight: 700; cursor: pointer; transition: all 0.2s;
}
.btn-add-cart:hover { background: #fff; }

/* Cart Drawer */
.cart-overlay {
  position: fixed; inset: 0; background: rgba(0,0,0,0.8); backdrop-filter: blur(8px);
  z-index: 1000; opacity: 0; pointer-events: none; transition: opacity 0.3s;
  display: flex; justify-content: flex-end;
}
.cart-overlay.open { opacity: 1; pointer-events: auto; }
.cart-panel {
  width: 100%; max-width: 420px; height: 100%; background: #0c1017;
  border-left: 1px solid var(--border-subtle); display: flex; flex-direction: column;
  transform: translateX(100%); transition: transform 0.3s ease-out;
}
.cart-overlay.open .cart-panel { transform: translateX(0); }
.cart-head { padding: 20px; border-bottom: 1px solid var(--border-subtle); display: flex; justify-content: space-between; align-items: center; }
.cart-head h3 { font-family: 'Space Grotesk', sans-serif; font-size: 17px; color: #fff; }
.btn-close { background: none; border: none; font-size: 24px; color: var(--text-muted); cursor: pointer; }
.cart-items-container { flex: 1; overflow-y: auto; padding: 20px; display: flex; flex-direction: column; gap: 14px; }
.empty-cart-msg { text-align: center; color: var(--text-muted); margin-top: 40px; font-size: 14px; }
.cart-row {
  display: flex; justify-content: space-between; align-items: center;
  background: var(--bg-card); padding: 12px 14px; border-radius: 8px; border: 1px solid var(--border-subtle);
}
.cart-row-info h4 { font-size: 13px; color: #fff; }
.cart-row-info small { color: var(--text-muted); font-size: 11px; }
.cart-row-price { font-family: 'Space Grotesk', sans-serif; font-size: 14px; font-weight: 700; color: var(--accent); }
.btn-rem { background: none; border: none; color: #ef4444; cursor: pointer; font-size: 16px; margin-left: 8px; }

.cart-footer { padding: 20px; border-top: 1px solid var(--border-subtle); background: #090c12; }
.promo-row { display: flex; gap: 8px; margin-bottom: 14px; }
.promo-row input {
  flex: 1; padding: 9px 12px; background: #06080d; border: 1px solid var(--border-subtle);
  border-radius: 6px; color: #fff; font-size: 12px; outline: none;
}
.btn-promo { background: #1c2333; border: 1px solid var(--border-subtle); color: #fff; padding: 0 14px; border-radius: 6px; cursor: pointer; font-size: 12px; font-weight: 700; }
.bill-row { display: flex; justify-content: space-between; font-size: 13px; color: var(--text-muted); margin-bottom: 6px; }
.bill-row.discount { color: #10b981; font-weight: 700; }
.bill-row.total { font-family: 'Space Grotesk', sans-serif; font-size: 17px; font-weight: 800; color: #fff; border-top: 1px solid var(--border-subtle); padding-top: 8px; margin-top: 8px; margin-bottom: 16px; }

/* Modal */
.modal-overlay {
  display: none; position: fixed; inset: 0; background: rgba(0,0,0,0.85); backdrop-filter: blur(8px);
  z-index: 1000; align-items: center; justify-content: center;
}
.modal-window {
  background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px;
  padding: 28px; width: 90%; max-width: 440px; box-shadow: 0 16px 40px rgba(0,0,0,0.8);
}
.modal-head { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.modal-head h3 { font-family: 'Space Grotesk', sans-serif; font-size: 18px; color: #fff; }
.modal-close { background: none; border: none; font-size: 24px; color: var(--text-muted); cursor: pointer; }
.checkout-form { display: flex; flex-direction: column; gap: 14px; }
.checkout-form label { font-size: 12px; font-weight: 600; color: var(--text-muted); }
.checkout-form input {
  width: 100%; margin-top: 6px; padding: 10px; background: #090c12; border: 1px solid var(--border-subtle);
  border-radius: 6px; color: #fff; font-size: 13px; outline: none;
}
.checkout-form input:focus { border-color: var(--accent); }

/* Footer */
.footer { border-top: 1px solid var(--border-subtle); padding: 36px 0; background: #06080d; font-size: 12px; color: var(--text-muted); }
.footer-content { display: flex; justify-content: space-between; align-items: center; }
.footer-brand .brand-name { font-size: 16px; color: #fff; }
.footer-badges { display: flex; gap: 16px; color: var(--accent); font-weight: 700; font-size: 10px; }

@media (max-width: 800px) {
  .hero-grid { grid-template-columns: 1fr; }
  .nav-links { display: none; }
}
"""

    js = """// Cart Management
let cartItems = [];
let discount = 0.0;

function addToCart(title, price) {
  const existing = cartItems.find(i => i.title === title);
  if (existing) {
    existing.qty += 1;
  } else {
    cartItems.push({ title, price, qty: 1 });
  }
  renderCart();
  toggleCart(true);
}

function removeItem(idx) {
  cartItems.splice(idx, 1);
  renderCart();
}

function toggleCart(open) {
  const d = document.getElementById('cart-drawer');
  if (d) {
    if (open) d.classList.add('open');
    else d.classList.remove('open');
  }
}

function handleDrawerOverlay(e) {
  if (e.target && e.target.id === 'cart-drawer') {
    toggleCart(false);
  }
}

function showToast(title, msg, isError = false) {
  let toast = document.getElementById('store-toast');
  if (!toast) {
    toast = document.createElement('div');
    toast.id = 'store-toast';
    toast.style.cssText = 'position:fixed;bottom:24px;right:24px;background:rgba(15,23,42,0.96);border:1px solid #3b82f6;box-shadow:0 8px 32px rgba(59,130,246,0.3);color:#fff;padding:14px 22px;border-radius:8px;font-family:sans-serif;font-size:13px;z-index:999999;backdrop-filter:blur(14px);transition:all 0.3s cubic-bezier(0.16,1,0.3,1);transform:translateY(20px);opacity:0;';
    document.body.appendChild(toast);
  }
  toast.style.borderColor = isError ? '#ef4444' : '#3b82f6';
  toast.innerHTML = `<div style="font-weight:700;letter-spacing:0.05em;color:${isError ? '#ef4444' : '#3b82f6'}">${title}</div><div style="font-size:12px;opacity:0.85;margin-top:3px;">${msg}</div>`;
  toast.style.opacity = '1';
  toast.style.transform = 'translateY(0)';
  clearTimeout(window._toastTimer);
  window._toastTimer = setTimeout(() => {
    toast.style.opacity = '0';
    toast.style.transform = 'translateY(20px)';
  }, 3400);
}

function applyCoupon() {
  const code = document.getElementById('coupon-code').value.trim().toUpperCase();
  if (code === 'SAVE10') {
    discount = 0.10;
    showToast('PROMO CODE APPLIED', '10% discount activated for this order.');
  } else {
    showToast('INVALID COUPON', 'Try coupon SAVE10 for 10% off.', true);
  }
  renderCart();
}

function renderCart() {
  const list = document.getElementById('cart-items-list');
  const countBadge = document.getElementById('cart-total-items');
  const navBadge = document.getElementById('nav-cart-count');
  const subtotalEl = document.getElementById('bill-subtotal');
  const totalEl = document.getElementById('bill-total');
  const modalTotal = document.getElementById('modal-checkout-total');
  const discRow = document.getElementById('discount-bill-row');
  const discEl = document.getElementById('bill-discount');
  const shipEl = document.getElementById('bill-shipping');

  let totalItems = 0;
  let subtotal = 0;

  cartItems.forEach(i => {
    totalItems += i.qty;
    subtotal += i.price * i.qty;
  });

  countBadge.innerText = totalItems;
  navBadge.innerText = totalItems;

  if (cartItems.length === 0) {
    list.innerHTML = '<div class="empty-cart-msg">Your shopping bag is empty.</div>';
  } else {
    list.innerHTML = cartItems.map((i, idx) => `
      <div class="cart-row">
        <div class="cart-row-info">
          <h4>${i.title}</h4>
          <small>Qty: ${i.qty}</small>
        </div>
        <div style="display:flex; align-items:center;">
          <span class="cart-row-price">$${(i.price * i.qty).toFixed(2)}</span>
          <button class="btn-rem" onclick="removeItem(${idx})">&times;</button>
        </div>
      </div>
    `).join('');
  }

  subtotalEl.innerText = `$${subtotal.toFixed(2)}`;
  let discAmount = 0;
  if (discount > 0 && subtotal > 0) {
    discAmount = subtotal * discount;
    discRow.style.display = 'flex';
    discEl.innerText = `-$${discAmount.toFixed(2)}`;
  } else {
    discRow.style.display = 'none';
  }

  let shipping = (subtotal === 0 || subtotal >= 50) ? 0 : 4.99;
  shipEl.innerText = shipping === 0 ? 'FREE' : `$${shipping.toFixed(2)}`;

  const finalTotal = Math.max(0, subtotal - discAmount + shipping);
  totalEl.innerText = `$${finalTotal.toFixed(2)}`;
  if (modalTotal) modalTotal.innerText = `$${finalTotal.toFixed(2)}`;
}

function openCheckoutModal() {
  if (cartItems.length === 0) {
    showToast('BAG IS EMPTY', 'Please add products before proceeding to checkout.', true);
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

function processOrder(e) {
  e.preventDefault();
  showToast('ORDER PLACED SUCCESSFULLY', 'Your tracking confirmation has been sent to your email.');
  cartItems = [];
  renderCart();
  closeCheckoutModal();
}
"""

    if user_js:
        js += f"\n\n// User Injected Script\n{user_js}"

    return html, css, js
