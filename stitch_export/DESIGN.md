---
name: REO Cognitive HUD
colors:
  surface: '#0d131f'
  surface-dim: '#0d131f'
  surface-bright: '#333946'
  surface-container-lowest: '#080e19'
  surface-container-low: '#161c27'
  surface-container: '#1a202b'
  surface-container-high: '#242a36'
  surface-container-highest: '#2f3541'
  on-surface: '#dde2f3'
  on-surface-variant: '#b9cacb'
  inverse-surface: '#dde2f3'
  inverse-on-surface: '#2a303d'
  outline: '#849495'
  outline-variant: '#3b494b'
  surface-tint: '#00dbe9'
  primary: '#dbfcff'
  on-primary: '#00363a'
  primary-container: '#00f0ff'
  on-primary-container: '#006970'
  inverse-primary: '#006970'
  secondary: '#7bd0ff'
  on-secondary: '#00354a'
  secondary-container: '#00a6e0'
  on-secondary-container: '#00374d'
  tertiary: '#f7f4ff'
  on-tertiary: '#131e8c'
  tertiary-container: '#d4d6ff'
  on-tertiary-container: '#4953bc'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#7df4ff'
  primary-fixed-dim: '#00dbe9'
  on-primary-fixed: '#002022'
  on-primary-fixed-variant: '#004f54'
  secondary-fixed: '#c4e7ff'
  secondary-fixed-dim: '#7bd0ff'
  on-secondary-fixed: '#001e2c'
  on-secondary-fixed-variant: '#004c69'
  tertiary-fixed: '#e0e0ff'
  tertiary-fixed-dim: '#bdc2ff'
  on-tertiary-fixed: '#000767'
  on-tertiary-fixed-variant: '#2f3aa3'
  background: '#0d131f'
  on-background: '#dde2f3'
  surface-variant: '#2f3541'
typography:
  display-hero:
    fontFamily: Space Grotesk
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 56px
    letterSpacing: -0.02em
  display-hero-mobile:
    fontFamily: Space Grotesk
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-lg:
    fontFamily: Space Grotesk
    fontSize: 28px
    fontWeight: '600'
    lineHeight: 36px
    letterSpacing: -0.01em
  headline-md:
    fontFamily: Space Grotesk
    fontSize: 22px
    fontWeight: '600'
    lineHeight: 30px
    letterSpacing: 0em
  headline-sm:
    fontFamily: Space Grotesk
    fontSize: 18px
    fontWeight: '500'
    lineHeight: 26px
    letterSpacing: 0.02em
  body-lg:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
    letterSpacing: 0.01em
  body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
    letterSpacing: 0.01em
  body-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '400'
    lineHeight: 18px
    letterSpacing: 0.02em
  telemetry-metric:
    fontFamily: JetBrains Mono
    fontSize: 24px
    fontWeight: '700'
    lineHeight: 28px
    letterSpacing: 0.05em
  label-mono-lg:
    fontFamily: JetBrains Mono
    fontSize: 13px
    fontWeight: '600'
    lineHeight: 18px
    letterSpacing: 0.08em
  label-mono-md:
    fontFamily: JetBrains Mono
    fontSize: 11px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.1em
  label-micro:
    fontFamily: JetBrains Mono
    fontSize: 9px
    fontWeight: '600'
    lineHeight: 12px
    letterSpacing: 0.15em
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  gutter: 1rem
  gutter-desktop: 1.5rem
  margin: 1rem
  margin-desktop: 2rem
  space-xs: 0.25rem
  space-sm: 0.5rem
  space-md: 1rem
  space-lg: 1.5rem
  space-xl: 2.5rem
---

## Brand & Style

This design system expresses a next-generation cybernetic operating environment: omniscient, razor-sharp, analytical, and context-aware. Drawing from military aerospace heads-up displays, tactical sci-fi command terminals, and cinematic AI operating consoles, the visual tone conveys high intelligence, high-throughput capability, and zero latency.

The aesthetic fuses **Glassmorphism** with **Technical Tactical Sci-Fi**:
- **Deep space backdrop:** Dark, absorptive obsidian planes that eliminate visual noise and allow luminescent telemetry to command focal priority.
- **Micro-luminescence:** Subtle neon edge highlights, precise 1px cyan-tinted borders, and calibrated inner glow states that feel powered by real-time hardware cycles.
- **Analytical density:** Structured brackets, crosshairs, micro-telemetry readouts, and metric clusters that provide instantaneous visibility into ambient computing nodes.

## Colors

The color architecture is built around deep spatial obsidian backgrounds contrasted against radiant light-emitting diode (LED) spectrums. Primary interaction nodes emit pure cyber cyan, secondary telemetry utilizes electric sky, and plasma violet denotes background compute threads and predictive AI hypotheses.

### Palette Implementation
- **Base Canvas (`#02060c`):** Deep spatial obsidian base layer. Absolute black with minimal blue saturation to anchor all glow dynamics.
- **Surface Elevation (`#070d18` / `#0c1527`):** Elevated container tones, styled with 70–85% alpha layering for frosted backdrop glass synthesis.
- **Cyber Cyan (`#00f0ff`):** Primary command state, focal tracking vectors, active telemetry dials, and critical interface focus rings.
- **Electric Sky (`#38bdf8`):** Secondary data stream indicators, informational metrics, and resting interactive states.
- **Plasma Violet (`#818cf8`):** AI reasoning matrices, continuous background operations, and cognitive process graphs.
- **Alert Coral (`#f43f5e`):** Hardware thermal anomalies, critical system interrupts, and fatal diagnostic signals.
- **Pulse Emerald (`#10b981`):** Subsystem nominal confirmations, synchronized network links, and optimal throughput readouts.

## Typography

The typographic hierarchy balances instant legibility with precise computational structure:
- **Display & Section Headers (`Space Grotesk`):** Delivers a geometric, futuristic stance that remains grounded and human. Used in module titles, modal alerts, and core HUD zones.
- **Narrative Content & Conversational Logs (`Inter`):** Deployed for multi-line AI transcripts, system documentation, and conversational feed items to guarantee effortless scan speed under high cognitive load.
- **Telemetry, Coordinates, & Metadata (`JetBrains Mono`):** Applied to micro-status banners, memory offsets, real-time clock cycles, coordinates, and state indicators. All micro-labels (`label-micro` and `label-mono-md`) must default to uppercase styling with positive tracking (`letterSpacing >= 0.08em`).

## Layout & Spacing

The layout model simulates a multi-tier cockpit tactical grid that balances high density with strict alignment:
- **HUD Modular Matrix:** A 16-column desktop matrix configured for high-density workspace allocation. Peripheral rails (left: navigation & AI orchestrator; right: system telemetry & vitals) lock to fixed fractions, while central space accommodates neural interaction canvases and command nodes.
- **Screen Adaptation:**
  - **Desktop (1440px+):** Full 16-column HUD layout with peripheral telemetry rails, floating dynamic floating docks, and persistent diagnostic widgets. `gutter-desktop: 1.5rem`, `margin-desktop: 2rem`.
  - **Tablet / Mini Display (768px - 1439px):** 8-column layout. Peripheral telemetry folds into collapsed status badges; command canvas maintains central priority.
  - **Mobile / Compact Viewports (< 768px):** 4-column layout. Telemetry docks switch to gesture-toggled drawer layers with strict bottom-pinned action zones.
- **Spacing Rhythm:** Micro-gaps (`space-xs`, `space-sm`) partition dense metric clusters; container padding scales dynamically via `space-md` through `space-lg`.

## Elevation & Depth

Spatial layering relies on translucent glass optics, spectral refraction, and precise photonic edge glows rather than traditional ambient drop shadows:
- **Base Substrate (Level 0):** Solid deep space `#02060c` with optional SVG micro-dot coordinate grids at 4% opacity.
- **Module Enclosures (Level 1):** `#070d18` at 70% opacity with `backdrop-filter: blur(16px)`. Framed by a 1px border colored `rgba(0, 240, 255, 0.15)`.
- **Active Focus & Tactical Pods (Level 2):** `#0c1527` at 85% opacity with `backdrop-filter: blur(24px)`. Border transitions to `rgba(0, 240, 255, 0.45)`, supplemented with an inner edge glow: `box-shadow: inset 0 0 12px rgba(0, 240, 255, 0.12), 0 0 20px rgba(0, 240, 255, 0.1)`.
- **Command Overlays & Critical Alerts (Level 3):** Frosted high-refraction glass (`blur(32px)`), encapsulated by dual-frequency cyan/plasma neon halos: `0 0 35px rgba(0, 240, 255, 0.28)`.

## Shapes

The geometric vernacular uses restrained, engineered contours:
- **Corner Architecture:** Default geometry conforms to subtle technical rounding (`roundedness: 1` — 4px base radius, 8px on larger panels) to evoke precision-milled aerospace avionics.
- **Chamfered Cuts & Corner Brackets:** High-priority cards and floating HUD widgets utilize 45-degree chamfered top-right or diagonal corner trims with 1px bracketed tick-marks (+, -, L-shaped accents).
- **Segmented Dividers:** Structural dividers implement dashed or staggered line strokes (`stroke-dasharray: 2 4`) instead of continuous soft rules.

## Components

### Buttons & Interactive Triggers
- **Primary Cyber Pulse:** Cyber cyan background fill at 15% opacity with 1px solid `#00f0ff` border, crisp uppercase `label-mono-lg` typography, and corner bracket ticks. Hover triggers 100% border luminosity, subtle text bloom (`text-shadow: 0 0 8px rgba(0, 240, 255, 0.8)`), and a background glow expand.
- **Secondary Ghost Actuator:** Dark frosted glass fill (`rgba(12, 21, 39, 0.6)`) with `rgba(56, 189, 248, 0.25)` border. Hover transitions stroke to electric sky `#38bdf8`.
- **Tactical Destructive:** `#f43f5e` outline with striped hazard background fill at 8% opacity.

### Chips & Telemetry Status Tags
- **Micro-Capsule:** JetBrains Mono font (`label-micro`), height of 20px, 4px border radius, nested inside a 1px border. Always preceded by a 4px animated pulsating status dot (Emerald for synchronized, Cyan for active processing, Amber/Coral for queue interrupts).

### HUD Cards & Sensor Panels
- **Structure:** Frosted glass panels with a reinforced top header rail containing: left-aligned section glyph, capitalized module title in `Space Grotesk`, and right-aligned hexadecimal timestamp or live frequency readout.
- **Framing:** Outer edges feature subtle mechanical corner ticks (`+` markers at intersection nodes) in 30% cyan opacity.

### Input Fields & Terminal Prompts
- **Terminal Input Line:** Monospaced typing line preceded by an active prompt glyph (`REO // >`). Resting state carries a bottom-only 1px border (`rgba(0, 240, 255, 0.2)`). Focus activates full 4-sided enclosure glow and a flashing cyan block cursor.

### Form Toggles (Checkboxes & Radios)
- **Checkboxes:** Square technical frames (16x16px) with angled corners. Checked state activates an illuminated cyber cyan inner core with crosshair or diagonal strike tick.
- **Radio Nodes:** Concentric high-precision ring arrays that contract into a solid cyan point source upon activation.

### Telemetry Gauges & Circular Readouts
- **Radial Dials:** High-precision SVG arc meters with segmented tick rings, micro numeric percentages centered in `JetBrains Mono`, and variable plasma-to-cyan gradient stroke sweeps.