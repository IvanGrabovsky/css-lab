# 10 — Trig Math Functions

> Procedural circular orbits, wave trajectories, and coordinate placement using native `sin()`, `cos()`, `tan()`, `round()`, and `mod()`.

---

## 🎯 Overview

Before CSS Trigonometry functions, positioning elements in a circular orbit or calculating harmonic wave paths required manual pre-computed JavaScript coordinates. Modern CSS supports native trigonometric operations directly inside `calc()` expressions.

---

## 💡 How It Works

1. **Circular Coordinate Placement**:
   $$\text{X} = R \times \cos(\theta), \quad \text{Y} = R \times \sin(\theta)$$
2. **CSS Implementation**:
   ```css
   .orbit-node {
     transform: translate(
       calc(var(--radius) * cos(var(--angle))),
       calc(var(--radius) * sin(var(--angle)))
     );
   }
   ```

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **The Unitless Angle Argument Mistake**:
   - `sin()` and `cos()` **REQUIRE** an angle unit (e.g. `deg`, `rad`, `turn`, `grad`). Passing a unitless number (e.g. `sin(45)`) is a syntax error! Always write `sin(45deg)` or `sin(0.25turn)`.
2. **Unit Multiplication in `calc()`**:
   - `cos()` and `sin()` return pure unitless ratios between $-1.0$ and $+1.0$. To convert this into a pixel displacement, you must multiply it with a dimensional unit: `calc(var(--radius) * cos(var(--angle)))` where `--radius: 120px;`.
3. **`tan(90deg)` Asymptote Overflow**:
   - $\tan(90^\circ)$ approaches infinity ($\infty$). In CSS, evaluating `tan(90deg)` resolves to `infinity`, which can cause elements to disappear or clamp to max system integer boundaries.

---

## 💻 Syntax Reference

```css
:root {
  --radius: 120px;
}

.item-1 { --angle: 0deg; }
.item-2 { --angle: 90deg; }
.item-3 { --angle: 180deg; }

.item {
  transform: translate(
    calc(var(--radius) * cos(var(--angle))),
    calc(var(--radius) * sin(var(--angle)))
  );
}
```

---

## 🌐 Browser Support

- `sin()`, `cos()`, `tan()`: ✅ 93%+ (Chrome 111+, Safari 15.4+, Firefox 108+)
- `round()`, `mod()`, `rem()`: ✅ 88%+ (Chrome 125+, Safari 17.4+, Firefox 120+)
