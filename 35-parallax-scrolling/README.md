# 35 — Cinematic 3D Parallax Scrolling

> Hardware-accelerated multi-layer parallax depth scene engineered purely through CSS 3D Transforms, `perspective`, and `translateZ()`.

---

## 🎯 Overview

Traditional parallax implementations attach heavy `scroll` event listeners in JavaScript, recalculating DOM node positions on every frame. This frequently drops frames and drains mobile battery.

CSS 3D Parallax creates true geometric depth in browser rendering space. By pushing layers backward along the Z-axis, the browser's 3D perspective camera automatically scales their scroll speed proportionally on the GPU compositor.

---

## 💡 How It Works & Scale Math

1. **Perspective Container**: The scroll wrapper is assigned `perspective: 1px` and `perspective-origin: center top`.
2. **Layer Group**: The scene sets `transform-style: preserve-3d`.
3. **Z-Axis Translation**: Moving layers away with `translateZ(-Npx)` slows down their perceived scroll speed.
4. **Scale Compensation Formula**: Moving elements away makes them appear smaller. To maintain visual size across depth layers, apply the scale factor:
   $$\text{scale} = 1 + \frac{|\text{translateZ}|}{\text{perspective}}$$

   - `translateZ(-1px)` with `perspective: 1px` requires `scale(2)`.
   - `translateZ(-2px)` with `perspective: 1px` requires `scale(3)`.
   - `translateZ(-3px)` with `perspective: 1px` requires `scale(4)`.

---

## 💻 Syntax Reference

```css
.parallax-container {
  height: 100vh;
  overflow-x: hidden;
  overflow-y: auto;
  perspective: 1px;
  perspective-origin: center top;
}

.parallax-scene {
  position: relative;
  height: 100vh;
  transform-style: preserve-3d;
}

/* Background Layer */
.layer-stars {
  transform: translateZ(-3px) scale(4);
  z-index: 1;
}

/* Midground Layer */
.layer-mountains {
  transform: translateZ(-1px) scale(2);
  z-index: 3;
}

/* Foreground Layer */
.layer-foreground {
  transform: translateZ(0);
  z-index: 5;
}
```

---

## 🌐 Browser Support

- `perspective`: ✅ 98%+ (All modern browsers)
- `transform-style: preserve-3d`: ✅ 97%+
- `translateZ()`: ✅ 98%+
