# 04 — Subgrid

> Nested grid track inheritance enabling seamless row and column alignment across separate sibling cards.

---

## 🎯 Overview

In standard CSS Grid, a nested grid creates an isolated track context. `grid-template-rows: subgrid` (or `columns: subgrid`) enables child elements to inherit and lock directly into the track geometry defined by the parent grid.

```css
.card {
  display: grid;
  grid-row: span 4;
  grid-template-rows: subgrid;
}
```

---

## 💡 How It Works

- **Row Span Requirement**: The child card must declare how many parent tracks it spans (e.g. `grid-row: span 4`).
- **Subgrid Activation**: `grid-template-rows: subgrid` delegates the sizing of those 4 rows directly to the parent grid definition.
- **Cross-Card Alignment**: Headers, descriptions, price tags, and CTA buttons in different cards automatically align horizontally across the row regardless of varying text lengths.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **The Missing `grid-row: span N` Trap**:
   - Setting `grid-template-rows: subgrid` without specifying a span (e.g. `grid-row: span 4`) causes the subgrid to span only 1 track by default, collapsing all inner elements into a single overlapping row!
2. **Direct Children Only**:
   - Subgrid can only inherit tracks from its **immediate parent grid**. You cannot skip an intermediate DOM node unless that intermediate node is also declared as a subgrid (`display: grid; grid-template-rows: subgrid`).
3. **Implicit Track Sizing Gaps**:
   - If the parent grid has `gap: 1.5rem`, the subgrid inherits that gap unless explicitly overridden with `gap: 0` on the subgrid element.
4. **`display: contents` Conflict**:
   - Do not combine `display: contents` with subgrid on the same element; `display: contents` removes the box from the layout tree entirely.

---

## 💻 Syntax Reference

```css
/* Parent Grid */
.pricing-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  grid-template-rows: auto auto 1fr auto;
  gap: 1.5rem;
}

/* Subgrid Card */
.pricing-card {
  display: grid;
  grid-row: span 4;
  grid-template-rows: subgrid;
}
```

---

## 🌐 Browser Support

- `subgrid`: ✅ 95%+ (Chrome 117+, Safari 16.0+, Firefox 71+)
