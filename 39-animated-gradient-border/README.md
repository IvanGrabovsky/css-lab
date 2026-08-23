# 39 — Animated Gradient Border & Spotlight Card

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
