# 47 — interpolate-size: allow-keywords & height: auto

> The Holy Grail of CSS: Transitioning smoothly between `height: 0` and `height: auto` using `interpolate-size: allow-keywords` and `calc-size()` — zero JavaScript.

---

## 🎯 Overview

For decades, animating an element to its natural content height required measuring `element.scrollHeight` in JavaScript or using restrictive `max-height: 1000px` hacks that broke animation timing functions.

The modern **`interpolate-size: allow-keywords`** property and **`calc-size()`** mathematical function fundamentally solve this by enabling native browser interpolation between fixed numeric lengths and intrinsic sizing keywords (`auto`, `min-content`, `max-content`, `fit-content`).

---

## 💡 How It Works

1. **Enable Intrinsic Size Interpolation**:
   ```css
   :root {
     interpolate-size: allow-keywords;
   }
   ```
2. **Declare Natural Height Transitions**:
   ```css
   .drawer {
     height: 0;
     overflow: hidden;
     transition: height 0.4s cubic-bezier(0.25, 1, 0.5, 1);
   }

   .card:has(:checked) .drawer {
     height: auto; /* Animates smoothly! */
   }
   ```
3. **Mathematical Intrinsic Sizing with `calc-size()`**:
   - `height: calc-size(auto, size * 0.75)` expands to $75\%$ of the natural content height.
   - `height: calc-size(auto, size + 2rem)` adds $2\text{rem}$ of extra breathing room to the natural content height.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **The Missing `:root` Declaration Trap**:
   - `interpolate-size: allow-keywords` is an inherited property. Forgetting to declare it on `:root` or on the parent element will cause `height: auto` transitions to snap abruptly without any animation.
2. **Padding & Border Bleed in Collapsed State**:
   - When an element is at `height: 0`, any `padding-top` or `padding-bottom` on that same element will still take up physical layout space.
   - **Fix**: Keep the animated container at `padding: 0; overflow: hidden;` and apply internal padding to an inner child element (`.drawer-inner`).
3. **Cross-Browser Fallbacks (Safari & Firefox)**:
   - `interpolate-size` is natively available in Chrome/Edge 129+. For browsers where it is still behind experimental flags, provide a graceful fallback using CSS Grid `grid-template-rows: 0fr -> 1fr`:
   ```css
   @supports not (interpolate-size: allow-keywords) {
     .drawer {
       display: grid;
       grid-template-rows: 0fr;
       transition: grid-template-rows 0.4s ease;
     }
     .drawer > .inner { overflow: hidden; }
     .card:has(:checked) .drawer { grid-template-rows: 1fr; }
   }
   ```

---

## 💻 Syntax Reference

```css
:root {
  interpolate-size: allow-keywords;
}

.accordion-body {
  height: 0;
  overflow: hidden;
  transition: height 0.4s ease-out;
}

.accordion:has(.toggle:checked) .accordion-body {
  height: auto;
}
```

---

## 🌐 Browser Support

- `interpolate-size`: ✅ 82%+ (Chrome 129+, Edge 129+, Safari TP)
- CSS Grid 0fr $\rightarrow$ 1fr Fallback: ✅ 97%+ (Universal cross-browser support)
