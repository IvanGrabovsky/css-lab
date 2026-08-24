# 46 — Animated Gradient Border

> Next-generation glowing animated card borders and spotlight reflections powered by CSS `@property`, `conic-gradient`, and hardware-accelerated transforms.

---

## 🎯 Overview

Animated gradient borders have become the signature visual hallmark of cutting-edge AI and SaaS products (Linear, OpenAI, Supabase, Vercel).

Before the CSS Houdini `@property` specification, animating gradient angles was impossible without bloated canvas scripts or SVG filters. Now, by registering custom properties with `<angle>` syntax, browsers can smoothly interpolate rotation angles directly in native CSS.

---

## 💡 How It Works

1. **Custom Angle Registration**: Declare `@property --angle { syntax: '<angle>'; initial-value: 0deg; inherits: false; }`.
2. **Rotating Conic Gradient**: Apply `conic-gradient(from var(--angle), ...)` to an outer border element or pseudo-element.
3. **Keyframe Rotation**: Animate `--angle` from `0deg` to `360deg` (or rotate the outer wrapper with GPU transforms).
4. **Inset Clipping**: Place an inner content card positioned `1px-2px` inside with a dark background to clip the center, leaving a crisp 1px glowing perimeter light bar.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Unregistered Custom Property Animation Failure**:
   - CSS cannot interpolate raw custom properties (`--angle`) in `@keyframes` unless they are explicitly registered with `@property --angle { syntax: "<angle>"; inherits: false; initial-value: 0deg; }`.
2. **Inner Card Border Radius Geometry**:
   - If the outer border wrapper has `border-radius: 1.5rem` and padding `2px`, the inner card MUST have `border-radius: calc(1.5rem - 2px)`, otherwise the corners will have uneven border thickness.
3. **GPU Layer Compositing**:
   - Rotating conic gradients across large cards can cause high GPU power consumption. Ensure borders use `contain: paint` or `will-change: transform` to isolate repaints.

---

## 💻 Syntax Reference

```css
@property --angle {
  syntax: '<angle>';
  initial-value: 0deg;
  inherits: false;
}

.glow-card__border {
  background: conic-gradient(
    from var(--angle),
    #06b6d4,
    #3b82f6,
    #a855f7,
    #ec4899,
    #06b6d4
  );
  animation: rotate-angle 4s linear infinite;
}

@keyframes rotate-angle {
  to {
    --angle: 360deg;
  }
}
```

---

## 🌐 Browser Support

- `@property` CSS Houdini: ✅ 92%+ (Chrome 85+, Safari 16.4+, Firefox 128+)
- `conic-gradient()`: ✅ 97%+
