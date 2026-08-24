# 32 — Notification Center

> Slide-out drawer notification center with live badge counters, unread activity dots, and frosted glass backdrop dismissal — zero JavaScript.

---

## 🎯 Overview

Notification centers and activity flyouts are essential in modern SaaS web applications. Using CSS `:has(:checked)` and 2.5D hardware-accelerated drawer sliding, we can deliver native-feeling notifications with scrim dismissal.

---

## 💡 How It Works

1. **Drawer Slide Transform**: The drawer panel starts at `transform: translateX(100%)` and translates to `translateX(0)` when opened.
2. **Backdrop Scrim Overlay**: A frosted glass overlay (`backdrop-filter: blur(6px)`) appears on open and captures background clicks to dismiss the drawer.
3. **Pulsing Indicator**: Live unread indicators are rendered with CSS `box-shadow` glows and badge counters.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Click-Through Scrim Bugs**:
   - When the drawer flyout is closed, the backdrop scrim overlay must have `pointer-events: none; opacity: 0;` so it does not block background UI clicks.
2. **Z-Index Layer Inversion with Sticky Headers**:
   - If the main app header has `z-index: 100`, the notification flyout drawer must have `z-index: 200` to slide above the header cleanly.
3. **Badge Pulsing Performance**:
   - Pulse animations on unread dots should animate `box-shadow` or `transform: scale()`, never `width` or `margin`.

---

## 💻 Syntax Reference

```css
.notification-stage:has(.drawer-checkbox:checked) .notification-drawer {
  transform: translateX(0);
}

.notification-stage:has(.drawer-checkbox:checked) .drawer-scrim {
  opacity: 1;
  pointer-events: auto;
}
```

---

## 🌐 Browser Support

- `:has()`: ✅ 92%+ (Chrome 105+, Safari 15.4+, Firefox 121+)
- `backdrop-filter`: ✅ 97%+
