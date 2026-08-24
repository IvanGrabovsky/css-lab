# 35 — Noise & Texture UI

> Tactile, organic interfaces powered by SVG `feTurbulence` noise filters, CSS grain overlays, and blend modes.

---

## 🎯 Overview

Modern digital interfaces often feel sterile when rendered with flat solid colors and clean gradients. Adding a micro-grain or subtle noise texture introduces tactile richness, tactile depth, and prevents 8-bit gradient banding artifacts.

---

## 💡 How It Works

1. **Inline SVG Filter**: An SVG filter element defines `<feTurbulence type="fractalNoise" baseFrequency="0.65" numOctaves="3" stitchTiles="stitch"/>`.
2. **Desaturation & Blend**: `<feColorMatrix type="saturate" values="0"/>` converts the noise to pure monochrome, and `<feBlend mode="overlay"/>` composites it smoothly onto the background.
3. **Data URI Grain Overlay**: Alternatively, an inline SVG data URI can be applied as a repeated background on `::after` pseudo-elements with `mix-blend-mode: overlay`.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **High-DPI SVG feTurbulence Performance**:
   - Generating live SVG `feTurbulence` noise on a 4K Retina screen can consume excessive GPU memory. Use a small repeating SVG tile or pre-rendered noise asset for maximum performance.
2. **Noise Overlay Intercepting Mouse Clicks**:
   - Full-screen noise texture layers MUST have `pointer-events: none;`, otherwise all clicks, links, and text selections on the page will be blocked!
3. **Blend Mode Color Banding**:
   - `mix-blend-mode: overlay` on dark backgrounds can cause visible color banding unless the background uses 10-bit or OKLCH color interpolation.

---

## 💻 Syntax Reference

```html
<svg width="0" height="0" style="position:absolute">
  <filter id="grain-filter">
    <feTurbulence type="fractalNoise" baseFrequency="0.65" numOctaves="3" stitchTiles="stitch"/>
    <feColorMatrix type="saturate" values="0"/>
    <feBlend in="SourceGraphic" mode="overlay"/>
  </filter>
</svg>
```

```css
.grain-card::after {
  content: '';
  position: absolute;
  inset: 0;
  background-image: url("data:image/svg+xml,...");
  opacity: 0.05;
  mix-blend-mode: overlay;
  pointer-events: none;
}
```

---

## 🌐 Browser Support

- SVG `feTurbulence`: ✅ 98%+ (All modern browsers)
- `mix-blend-mode`: ✅ 97%+
