# 39 — Scroll-Driven Hero

> Cinematic parallax reveals, floating orbs, and reading progress bars powered natively by CSS `animation-timeline: scroll()` and `animation-range`.

---

## 🎯 Overview

Scroll-driven animations connect the progress of CSS keyframe animations directly to the scrollbar offset of a container or the viewport. Instead of tying animation progress to chronological time (seconds), progress is mapped to 0%–100% scroll distance.

---

## 💡 How It Works

1. **Scroll Timeline**: Set `animation-timeline: scroll()` on the animated element to link its animation to the nearest scroll ancestor.
2. **Animation Range**: Use `animation-range: entry 0% cover 50%` to control the exact phase of scroll intersection during which the animation executes.
3. **Hardware Acceleration**: Because CSS scroll timelines are computed on the compositor thread, scrolling remains silky smooth even under intense main-thread JS execution.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Scroll Range Exceeding Document Height**:
   - Setting `animation-range: 0vh 200vh` on a page that is only `150vh` tall will cause animations to clip and never reach their final 100% state.
2. **Faded Hero Elements Blocking Content Clicks**:
   - When hero elements fade to `opacity: 0` during scroll, they still exist in the DOM and can block clicks to underlying content sections. Add `pointer-events: none` in the final keyframe.
3. **Browser Fallbacks**:
   - `animation-timeline: scroll()` requires graceful layout fallbacks inside `@supports not (animation-timeline: scroll())` for non-supporting browsers.

---

## 💻 Syntax Reference

```css
/* Progress Bar tied to page scroll */
.scroll-progress-bar {
  position: fixed;
  top: 0;
  left: 0;
  height: 4px;
  background: linear-gradient(90deg, #6366f1, #ec4899);
  transform-origin: left;
  animation: grow-progress linear;
  animation-timeline: scroll();
}

@keyframes grow-progress {
  from { transform: scaleX(0); }
  to { transform: scaleX(1); }
}

/* Element revealing on scroll entry */
.feature-card {
  animation: reveal-card linear both;
  animation-timeline: view();
  animation-range: entry 20% cover 40%;
}

@keyframes reveal-card {
  from {
    opacity: 0;
    transform: translateY(40px) scale(0.95);
  }
  to {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
}
```

---

## 🌐 Browser Support

- `animation-timeline: scroll()` / `view()`: ✅ 85%+ (Chrome 115+, Edge 115+, Safari Technology Preview)
