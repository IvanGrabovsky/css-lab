# 05 — Scroll Animations

> Hardware-accelerated animations linked directly to scroll progress via `animation-timeline: scroll()` and `view()` — zero JavaScript.

---

## 🎯 Overview

CSS Scroll-Driven Animations link keyframe progression to the scroll distance of a container (`scroll()`) or the intersection visibility of an element within the viewport (`view()`).

---

## 💡 How It Works

- **Scroll Timeline (`scroll()`)**: Tracks the scrollbar offset from 0% to 100% of the scroll container (ideal for top reading progress bars).
- **View Timeline (`view()`)**: Tracks when an element enters and exits the viewport (ideal for reveal-on-scroll cards).
- **Animation Range (`animation-range`)**: Fine-tunes start and end points using `entry`, `exit`, `cover`, and `contain` keywords.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **The `overflow: hidden` Parent Isolation**:
   - `animation-timeline: scroll(nearest)` searches up the DOM tree for the nearest scroll container. If an intermediate parent has `overflow: hidden` or `overflow: clip`, the scroll timeline gets trapped on a non-scrolling ancestor and fails to trigger!
2. **Missing `animation-fill-mode: both`**:
   - In standard time-based animations, elements revert when finished. For scroll animations, always ensure `animation-fill-mode: both` (or use the animation shorthand) so elements stay in their final transformed state after scrolling past.
3. **Browser Compatibility Check (`@supports`)**:
   - `animation-timeline: scroll()` is fully supported in Chrome/Edge 115+, but currently experimental or behind flags in Safari and Firefox. Always provide graceful non-animated or standard layout fallbacks inside `@supports not (animation-timeline: scroll())`.

---

## 💻 Syntax Reference

```css
/* Reading Progress Bar */
.progress-bar {
  animation: progress-grow linear;
  animation-timeline: scroll();
}

/* Card Reveal on Scroll */
.feature-card {
  animation: card-reveal ease-out both;
  animation-timeline: view();
  animation-range: entry 20% cover 40%;
}
```

---

## 🌐 Browser Support

- `animation-timeline`: ✅ 86%+ (Chrome 115+, Edge 115+, Safari TP)
