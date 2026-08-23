# 29 — Bento Grid Layout

> Asymmetric, content-driven modern grid structures popularized by Apple and Linear, crafted with CSS Grid, fluid spans, and glow effects.

---

## 🎯 Overview

The Bento Grid layout organizes diverse content blocks (hero banners, stats, user avatars, charts, quotes) into an aesthetically harmonious, non-uniform patchwork grid inspired by Japanese bento lunch boxes.

---

## 💡 How It Works

1. **Explicit Multi-Column Grid**: Declare a responsive grid container with `grid-template-columns: repeat(12, 1fr)` or `repeat(auto-fit, minmax(280px, 1fr))`.
2. **Asymmetric Spanning**: Hero cells span multiple rows and columns (`grid-column: span 2`, `grid-row: span 2`), creating visual rhythm and hierarchy.
3. **Aspect Ratio Preservation**: Use `aspect-ratio` to maintain square or landscape geometry without layout shift.
4. **Internal Micro-Layouts**: Each cell acts as its own flex or subgrid container, embedding metrics, avatars, or progress bars.

---

## 💻 Syntax Reference

```css
.bento-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  grid-auto-rows: minmax(180px, auto);
  gap: 1.25rem;
}

.cell-hero {
  grid-column: span 2;
  grid-row: span 2;
}

.cell-wide {
  grid-column: span 2;
}
```

---

## 🌐 Browser Support

- CSS Grid: ✅ 99%+ (All modern browsers)
- `aspect-ratio`: ✅ 97%+
