# 45 — Apple Dock

> Recreating iconic Apple interface physics — macOS Dock icon magnification and iPhone Dynamic Island morphing — using pure CSS `:has()`, sibling combinators, and spring cubic-bezier transitions.

---

## 🎯 Overview

Historically, recreating the macOS Dock magnification lens required continuous JavaScript mouse coordinate tracking to compute distances and scales.

With modern CSS selectors like `:has()` combined with direct sibling combinators (`+`), we can achieve realistic parabolic magnification curves natively and smoothly with 0ms script latency.

---

## 💡 How It Works

### 1. Parabolic Dock Magnification
We apply tiered scaling factors using sibling relationships:
- **Hovered item**: `scale(1.65)` and `translateY(-10px)`
- **Immediate neighbor (+1 / -1)**: `scale(1.3)` using `:hover + .dock-item` and `.dock-item:has(+ :hover)`
- **Outer neighbor (+2 / -2)**: `scale(1.12)` using chained sibling combinators

### 2. Spring Physics
Transitions use custom overshoot cubic-bezier curves:
```css
--spring-ease: cubic-bezier(0.34, 1.56, 0.64, 1);
```
This gives micro-interactions natural physical elasticity.

### 3. Dynamic Island Morphing
The Dynamic Island leverages CSS `:has()` parent selectors responding to state inputs, transitioning `width`, `height`, and `border-radius` seamlessly between Compact Pill, Now Playing, Incoming Call, and Timer states.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Isolated Item Hover Without Sibling Proximity**:
   - Using only `.item:hover { scale: 1.5; }` magnifies only the single hovered icon without the classic macOS parabolic wave effect. Use adjacent sibling selectors (`:hover + .item`) or `:has()` to scale neighbors.
2. **Dock Clipping on Top Expansion**:
   - Magnified icons expand upward and can be clipped by parent containers unless `transform-origin: bottom center` and `overflow: visible` are set.
3. **Dynamic Island Layout Shift**:
   - Morphing the Dynamic Island size must use `position: absolute` or fixed coordinates to avoid pushing down underlying dashboard content during expansion.

---

## 🌐 Browser Support

- `:has()` selector: ✅ 92%+ (Chrome 105+, Safari 15.4+, Firefox 121+)
- Sibling combinators: ✅ 100%
- `backdrop-filter`: ✅ 98%+
