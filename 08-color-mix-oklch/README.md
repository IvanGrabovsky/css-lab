# 08 — color-mix() & OKLCH

> Perceptually uniform dynamic palette generation and wide-gamut color interpolation with `color-mix(in oklch, ...)` and OKLCH color spaces.

---

## 🎯 Overview

Traditional color models like `rgb()`, `hsl()`, and `hex` operate inside the legacy sRGB gamut. When mixing colors in sRGB (e.g. between cyan and pink), gradients pass through muddy "gray dead zones" because sRGB is not perceptually uniform.

The modern **OKLCH** color space and `color-mix()` CSS function solve this problem by modeling human visual lightness and saturation accurately.

---

## 💡 How It Works

1. **`color-mix()` Syntax**:
   ```css
   /* Blend 80% primary brand color with 20% white */
   background: color-mix(in oklch, var(--primary) 80%, white);
   ```
2. **Perceptual Uniformity**: OKLCH separates color into Lightness ($L \in [0, 1]$), Chroma ($C \ge 0$), and Hue ($H \in [0, 360^\circ]$).
3. **Wide Gamut P3**: Devices with OLED and Retina screens can render up to 25% richer saturated tones without clipping.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **The Missing Interpolation Color Space**:
   - The first argument of `color-mix()` must always be an interpolation color space preceded by `in` (e.g. `color-mix(in oklch, ...)`). Writing `color-mix(red, blue)` without `in <colorspace>` is a syntax error that breaks the entire rule.
2. **The 100% Percentage Sum Math**:
   - If percentages specified for two colors do not sum to 100%, CSS automatically normalizes them. However, specifying a single percentage (e.g. `color-mix(in srgb, red 30%, blue)`) means `blue` will automatically receive the remaining $70\%$.
3. **P3 Gamut Clipping on Standard Displays**:
   - Defining high chroma values in OKLCH (e.g. `oklch(0.7 0.35 150)`) exceeds the physical capability of standard sRGB monitors. The browser clips the color to the nearest sRGB edge unless viewed on a wide-gamut Display P3 screen.

---

## 💻 Syntax Reference

```css
:root {
  --brand: oklch(0.65 0.24 260);
  --brand-tint: color-mix(in oklch, var(--brand) 20%, white);
  --brand-shade: color-mix(in oklch, var(--brand) 70%, black);
}

.gradient {
  background: linear-gradient(in oklch to right, #06b6d4, #ec4899);
}
```

---

## 🌐 Browser Support

- `color-mix()`: ✅ 92%+ (Chrome 111+, Safari 16.2+, Firefox 113+)
- `oklch()`: ✅ 93%+ (Chrome 111+, Safari 15.4+, Firefox 113+)
