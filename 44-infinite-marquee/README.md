# 44 — Infinite Marquee

> Seamless, hardware-accelerated infinite horizontal ticker walls crafted with pure CSS `@keyframes`, `-webkit-mask-image` gradient edge blending, and `animation-play-state: paused`.

---

## 🎯 Overview

Infinite tickers and marquee ribbons are staples of modern SaaS landing pages (Linear, Stripe, Vercel, Apple) for showcasing partner logos, badges, and social proof.

Older marquee libraries cloned DOM nodes via JavaScript and recalculated translation offsets on every tick. Modern CSS achieves flawless 60 FPS infinite wrapping natively with two repeating groups and hardware-accelerated `translate3d()`.

---

## 💡 How It Works

1. **Dual Group Structure**: Place two identical children (`.marquee-group`) inside the scrolling track.
2. **Translate-50 Percent Wrap**: Animate the groups from `translateX(0)` to `translateX(-100%)`. Because each group is 100% width, the loop repeats imperceptibly without any visual gap.
3. **Edge Gradient Feathering**: Apply `mask-image: linear-gradient(to right, transparent, black 15%, black 85%, transparent)` to the track container to naturally dissolve edges into the background.
4. **Pause on Hover**: Utilize `:hover` and `:focus-within` with `animation-play-state: paused` for smooth accessibility and interaction.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Loop Seam Stutter (Track Duplication Mismatch)**:
   - For an infinite marquee to loop seamlessly without jumping, the track content must be duplicated identically and translated from `translateX(0%)` to `translateX(-50%)`.
2. **Animating `left` vs `transform: translateX()`**:
   - Animating `left` triggers CPU layout recalculations and repaints on every frame (janky 30fps). Animating `transform: translateX()` runs smoothly on the GPU compositor at 60+ FPS.
3. **Harsh Edge Cutoffs**:
   - Marquee tracks ending abruptly at container borders look unpolished. Use `mask-image: linear-gradient(to right, transparent, black 15%, black 85%, transparent)` for feathered fades.

---

## 💻 Syntax Reference

```css
.marquee-track {
  display: flex;
  overflow: hidden;
  gap: 1.5rem;
  mask-image: linear-gradient(to right, transparent, black 15%, black 85%, transparent);
}

.marquee-group {
  display: flex;
  flex-shrink: 0;
  gap: 1.5rem;
  min-width: 100%;
  animation: scroll-left 25s linear infinite;
}

.marquee-track:hover .marquee-group {
  animation-play-state: paused;
}

@keyframes scroll-left {
  0% { transform: translate3d(0, 0, 0); }
  100% { transform: translate3d(-100%, 0, 0); }
}
```

---

## 🌐 Browser Support

- `mask-image` / `-webkit-mask-image`: ✅ 97%+
- `translate3d()`: ✅ 99%+
- `animation-play-state`: ✅ 99%+
