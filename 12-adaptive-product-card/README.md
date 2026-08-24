# 12 — Adaptive Product Card

## Goal

Build a real product card by combining multiple modern CSS features.

---

## Features

- clamp()
- :has()
- Container Queries

---

## What this demo shows

- Fluid spacing and typography
- Responsive layout without media queries
- Component-level responsiveness
- Pure CSS state management

---

## Key takeaway

Modern CSS features become much more powerful when combined.

Instead of solving isolated problems, they allow components to become responsive, interactive and reusable without JavaScript.

---

## Technologies

- HTML5
- CSS Grid
- clamp()
- :has()
- Container Queries


---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Container Query Loops on Intrinsic Sizing**:
   - Setting `min-content` or `max-content` on a container querying its own `@container` size causes an infinite layout calculation loop. Always use concrete lengths or `1fr` grid tracks.
2. **Aspect-Ratio Squishing Without `object-fit: cover`**:
   - Declaring `aspect-ratio: 1 / 1` on product images without `object-fit: cover` will stretch or distort the product photo disproportionately across varying container breakpoints.
3. **Swatch State Focus Trap**:
   - Building color swatch selectors with `<input type="radio">` inside cards must maintain visible `:focus-visible` outline rings so keyboard tab navigation remains accessible.