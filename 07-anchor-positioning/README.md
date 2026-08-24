# 07 — Anchor Positioning

> Tether floating tooltips, popovers, and contextual flyouts directly to anchor elements — zero JavaScript math.

---

## 🎯 Overview

CSS Anchor Positioning allows elements to be tethered and aligned relative to arbitrary reference elements in the DOM without requiring wrapping container hierarchy or JavaScript `getBoundingClientRect()` calculations.

---

## 💡 How It Works

1. **Define Anchor**: Assign a dashed identifier to the anchor element (`anchor-name: --submit-btn`).
2. **Connect Tethered Element**: Use `position-anchor: --submit-btn` on an absolute or fixed element.
3. **Anchor Functions**: Use `anchor(bottom)`, `anchor(center)`, `anchor(right)` to place edges.
4. **Collision Fallbacks**: Use `position-try-fallbacks: flip-block, flip-inline` to flip tooltips when close to viewport edges.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Missing Double Dash (`--`) Prefix**:
   - `anchor-name` **MUST** begin with two dashes (e.g. `anchor-name: --my-trigger;`). Writing `anchor-name: my-trigger` without `--` is invalid CSS syntax and silently fails.
2. **Containing Block / Stacking Context Isolation**:
   - If an anchor is inside an ancestor with `transform`, `filter`, or `contain: paint`, it creates a new containing block. Fixed-position popovers tethered across different stacking contexts may experience coordinate misalignment unless using the native Popover API (`popover="auto"`).
3. **Implicit Default Sides in `anchor()`**:
   - When writing `top: anchor(bottom)`, you must specify the corresponding reference edge. Writing `top: anchor()` without an edge argument defaults to `top: anchor(top)`, which places the element directly on top of the anchor rather than below it.

---

## 💻 Syntax Reference

```css
/* Anchor Trigger */
.trigger-btn {
  anchor-name: --trigger-btn;
}

/* Tethered Floating Popover */
.tooltip {
  position: fixed;
  position-anchor: --trigger-btn;
  top: anchor(bottom);
  left: anchor(center);
  transform: translateX(-50%);
  position-try-fallbacks: flip-block;
}
```

---

## 🌐 Browser Support

- Anchor Positioning: ✅ 85%+ (Chrome 125+, Edge 125+, Safari Technology Preview)
