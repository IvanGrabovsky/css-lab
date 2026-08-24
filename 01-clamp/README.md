# 01 — clamp()

> Fluid typography, responsive spacing, and dynamic layout scaling with boundary protection — zero media queries.

---

## 🎯 Overview

`clamp()` enables fluid design values that scale continuously between a minimum bound and a maximum bound based on a dynamic viewport or container expression.

```css
font-size: clamp(1rem, 2.5vw + 0.5rem, 2.5rem);
```

---

## 💡 How It Works

- **Minimum Value (`1rem`)**: The floor value that the property will never shrink below.
- **Preferred Expression (`2.5vw + 0.5rem`)**: The dynamic rate of change based on viewport width (`vw`) or container inline size (`cqi`).
- **Maximum Value (`2.5rem`)**: The ceiling value that the property will never exceed.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **The Inverted Bounds Bug (`min > max`)**:
   - If the minimum value evaluates larger than the maximum (e.g. `clamp(2rem, 1vw, 1rem)`), CSS resolves to the **maximum value** (`1rem`), completely ignoring the minimum!
2. **Accessibility Zoombombing (Pure `vw` violates WCAG 1.4.4)**:
   - Never use pure `vw` in preferred values (e.g. `clamp(1rem, 4vw, 3rem)`). When a user zooms their browser to 200%, viewport width (`vw`) does NOT change, preventing text from magnifying.
   - **Fix**: Always include a relative unit in the preferred calculation: `clamp(1rem, 1rem + 2vw, 2.5rem)`.
3. **Unit Incompatibility in `calc()`**:
   - All values in `clamp()` must be comparable dimension units (e.g. `rem`, `px`, `vw`, `em`). Mixing unitless numbers with dimensions (e.g. `clamp(16px, 2, 32px)`) invalidates the entire rule.

---

## 💻 Syntax Reference

```css
/* Fluid Typography */
font-size: clamp(1.25rem, 4vw + 0.75rem, 3.5rem);

/* Fluid Section Padding */
padding: clamp(1.5rem, 5vw, 6rem) clamp(1rem, 3vw, 3rem);

/* Fluid Column Gap */
gap: clamp(0.75rem, 2vw, 2.5rem);
```

---

## 🌐 Browser Support

- `clamp()`: ✅ 98%+ (Universal support in all modern browsers)
