# 37 — Neon Glow Components

> Vibrant cyberpunk luminous UI components crafted using multi-layer `box-shadow` chains, `text-shadow` layers, and pulse keyframes.

---

## 🎯 Overview

Authentic neon lighting effects cannot be achieved with a single shadow. Real physical gas-discharge neon tubes emit an intense white-hot core, surrounded by an inner colored bleed, and an ambient outer atmospheric falloff halo.

In modern CSS, cascading shadow chains reproduce this optical physics accurately.

---

## 💡 How It Works

1. **Multi-Layer Shadow Chains**: Stacking 4–5 comma-separated shadows with increasing radii and decreasing opacities creates smooth logarithmic light diffusion.
2. **Neon Text Layering**: `text-shadow: 0 0 7px #fff, 0 0 10px #fff, 0 0 21px #06b6d4, 0 0 42px #06b6d4`.
3. **Inset Glow**: Adding `inset 0 0 15px rgba(...)` gives buttons and cards internal volume and glass tube reflections.
4. **Keyframe Pulsing**: Animating shadow blur radii simulates flickering or breathing gas tubes.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Box-Shadow Chain Animation Frame Drops**:
   - Animating 5-layer `box-shadow` chains (`0 0 10px, 0 0 20px, 0 0 40px...`) triggers costly raster repaints. Animate `opacity` on a pseudo-element (`::before`) instead for 60fps GPU performance.
2. **Illegible Neon Text on Bright Backgrounds**:
   - Pure glowing text lacks contrast without a solid dark background. Always enforce dark mode or add dark text strokes for neon components.
3. **Horizontal Scrollbars from Glowing Halos**:
   - Large blur radiuses (`box-shadow: 0 0 100px ...`) extend beyond container boundaries and can trigger unwanted horizontal scrollbars unless the parent has `overflow: hidden`.

---

## 💻 Syntax Reference

```css
.neon-btn-cyan {
  color: #06b6d4;
  border: 1px solid #06b6d4;
  background: rgba(6, 182, 212, 0.05);
  box-shadow: 
    0 0 5px #06b6d4,
    0 0 20px rgba(6, 182, 212, 0.4),
    0 0 40px rgba(6, 182, 212, 0.2),
    inset 0 0 10px rgba(6, 182, 212, 0.1);
}

.neon-btn-cyan:hover {
  background: #06b6d4;
  color: #050811;
  box-shadow: 
    0 0 10px #06b6d4,
    0 0 30px #06b6d4,
    0 0 60px #06b6d4;
}
```

---

## 🌐 Browser Support

- `box-shadow` & `text-shadow`: ✅ 99%+ (All browsers)
