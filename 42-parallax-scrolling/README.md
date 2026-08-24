# 42 — Parallax Scrolling

> Hardware-accelerated multi-layer 3D parallax scrolling powered by CSS `perspective: 300px`, optical layer velocities, and GPU compositing.

---

## 🎯 Overview

Building immersive parallax scrolling historically involved attaching heavy `window.addEventListener('scroll')` handlers in JavaScript, which caused main-thread bottlenecks and scroll jank.

This module leverages **Pure CSS 3D Depth Geometry** (`perspective: 300px` and `translateZ(-Npx)`) to move visual planes (starfield, cosmic moon, midground mountains, typography, foreground ridges) at distinct, mathematically calibrated velocities asynchronously on the GPU across all browsers (Chrome, Safari, Firefox).

---

## 💡 How It Works

1. **3D Perspective Camera Setup**:
   ```css
   .parallax-scroller {
     height: 100vh;
     overflow-y: auto;
     overflow-x: hidden;
     perspective: 300px;
     perspective-origin: center top;
   }
   ```
2. **Layer Depths & Scale Compensation**:
   - **Deep Stars**: `translate3d(0, 0, -600px) scale(3)` -> scrolls at **1/3 normal speed**.
   - **Cosmic Moon**: `translate3d(0, 0, -300px) scale(2)` -> scrolls at **1/2 normal speed**.
   - **Midground Mountains**: `translate3d(0, 0, -150px) scale(1.5)` -> scrolls at **2/3 normal speed**.
   - **Hero Typography**: `translate3d(0, 0, -50px) scale(1.17)` -> scrolls at **~85% speed**.
   - **Foreground Ridges**: `translate3d(0, 0, 0) scale(1)` -> scrolls at **100% normal speed**.
3. **Scale Math Formula**:
   $$\text{scale} = 1 + \frac{d}{p} = 1 + \frac{-\text{translateZ}}{\text{perspective}}$$
   For $d = 600\text{px}$ and $p = 300\text{px}$, $\text{scale} = 1 + \frac{600}{300} = 3$.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **The `overflow: hidden` 3D Flattening Trap**:
   - Adding `overflow: hidden` to any intermediate container between `.parallax-scroller` and 3D layers flattens the 3D rendering context, killing the parallax speed variance entirely!
2. **The `perspective: 1px` Subpixel Rounding Bug**:
   - Using tiny perspective values like `perspective: 1px` causes extreme subpixel floating point jitter in WebKit/Blink. Use `perspective: 300px` or `500px` for smooth interpolation.
3. **Scale Compensation Formula**:
   - Always apply the exact scale compensation formula `scale = 1 + (d / p)` to restore original visual dimensions to layers pushed backward on the Z-axis.

---

## 🌐 Browser Support

- CSS 3D Transforms (`perspective`, `translateZ`): ✅ 99%+ (Universal in all browsers)
