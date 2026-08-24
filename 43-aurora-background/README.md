# 43 — Aurora Background

> Mesmerizing, organic, fluid gradient glow backgrounds created with pure CSS keyframe animations, blurred mesh orbs, and blend modes.

---

## 🎯 Overview

The **Aurora Background** (also known as Mesh Gradient or Ambient Glow) is one of the most prominent aesthetic trends in modern web design, popularized by Stripe, Linear, Vercel, and Apple. It creates a subtle, ethereal, moving light atmosphere behind foreground content.

Instead of heavy video files or complex WebGL / Canvas scripts, modern CSS allows you to achieve smooth 60fps aurora animations purely through declarative styling and GPU acceleration.

---

## 💡 How It Works

1. **Layered Gradient Orbs**: Multiple absolute-positioned elements (`.aurora__blob`) styled with radial gradients and vivid color stops.
2. **Deep Blur Filter**: An extreme Gaussian blur (`filter: blur(80px)` to `blur(120px)`) diffuses sharp circular shapes into fluid light clouds.
3. **Blend Modes**: `mix-blend-mode: screen` or `color-dodge` allows intersecting color blobs to blend dynamically, creating vibrant highlights.
4. **GPU-Accelerated Keyframes**: Translating and scaling blobs using `transform: translate3d()` avoids layout reflows and runs directly on the GPU compositor thread.
5. **Glassmorphic Foreground**: Content cards placed on top with `backdrop-filter: blur(...)` and semi-transparent borders catch the aurora light underneath.

---

## 💻 Syntax & Architecture

```css
/* Container isolating blur overflow and creating stacking context */
.aurora-container {
  position: relative;
  overflow: hidden;
  background: #090d16;
}

/* Base glowing blob */
.aurora-blob {
  position: absolute;
  filter: blur(90px);
  opacity: 0.7;
  mix-blend-mode: screen;
  border-radius: 50%;
  will-change: transform;
  animation: aurora-float 18s ease-in-out infinite alternate;
}

/* Individual blob positions and gradients */
.blob-1 {
  width: 500px;
  height: 500px;
  background: radial-gradient(circle, #6366f1 0%, transparent 70%);
  top: -10%;
  left: 20%;
  animation-duration: 20s;
}

.blob-2 {
  width: 600px;
  height: 600px;
  background: radial-gradient(circle, #ec4899 0%, transparent 70%);
  top: 30%;
  right: 10%;
  animation-duration: 25s;
  animation-delay: -5s;
}

/* Fluid organic motion */
@keyframes aurora-float {
  0% {
    transform: translate3d(0, 0, 0) scale(1) rotate(0deg);
  }
  50% {
    transform: translate3d(80px, -60px, 0) scale(1.15) rotate(45deg);
  }
  100% {
    transform: translate3d(-50px, 70px, 0) scale(0.9) rotate(-30deg);
  }
}
```

---

## 🎨 Best Practices & Performance

- **Use `transform: translate3d()` and `scale()`**: Never animate `top`, `left`, `width`, or `margin` to prevent costly CPU layout recalculations.
- **Set `will-change: transform`**: Hints the browser engine to promote the blur layer to its own hardware-accelerated compositor layer.
- **Add subtle noise/grain**: A fine CSS grain texture on top prevents color banding (stepped gradient artifacts) on 8-bit displays.
- **Respect `prefers-reduced-motion`**: Pause or slow down the animations for users sensitive to continuous motion.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Extreme Filter Blur GPU Overdraw**:
   - Animating elements with `filter: blur(120px)` on large screen areas can overload GPU fill rates. Use smaller blurred elements scaled up with `transform: scale(2)` to save memory.
2. **Aurora Blob Viewport Overflow**:
   - Animated floating blobs drifting across screen edges can trigger unwanted horizontal scrollbars unless the background root has `overflow: hidden; position: fixed;`.
3. **Text Readability on Light Aurora Themes**:
   - Saturated aurora colors behind light text require a dark tinted backdrop scrim or text shadow to pass WCAG AAA legibility.

---

## 🌐 Browser Support

- `filter: blur()`: ✅ Supported in all modern browsers (98%+)
- `mix-blend-mode`: ✅ Supported in all modern browsers (97%+)
- `backdrop-filter`: ✅ Supported across modern Chrome, Safari, Firefox, and Edge.
