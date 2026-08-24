# 38 — Dark/Light Mode

> Declarative theming with `color-scheme`, CSS Custom Properties, and interactive `body:has(#theme-toggle:checked)` toggle switches — zero JavaScript.

---

## 🎯 Overview

Building dark and light mode traditionally required JavaScript event listeners, setting `localStorage`, and manipulating `document.documentElement.classList`.

Modern CSS provides native primitives for theming: `color-scheme: light dark`, `light-dark()`, and parent state inspection via `body:has(#theme-toggle:checked)`.

---

## 💡 How It Works

1. **Semantic CSS Tokens**: Define theme variables (`--bg-page`, `--bg-surface`, `--text-main`, `--border-color`) at the root with dark mode as default.
2. **Pure CSS Manual Switcher**: Place an `<input type="checkbox" id="theme-toggle">` at the top of the body.
3. **Reactive Re-theming via `:has()`**: 
   ```css
   body:has(#theme-toggle:checked) {
     color-scheme: light;
     --bg-page: #f1f5f9;
     --bg-surface: #ffffff;
     --text-main: #0f172a;
     --border-color: rgba(0, 0, 0, 0.1);
   }
   ```
4. **Smooth Interpolation**: `transition: background-color 0.3s ease, color 0.3s ease, border-color 0.3s ease` smoothly animates all surfaces.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Forgetting `color-scheme` Declaration**:
   - Changing CSS custom properties without setting `color-scheme: light dark` leaves browser scrollbars, form inputs, and canvas backgrounds in the wrong default theme.
2. **Initial Theme Flashing (FOUC)**:
   - Pure CSS themes switch instantly, but ensure `:root` defaults match `@media (prefers-color-scheme)` so users do not see an inverted theme flash before page load.
3. **Scoped Theming Leaks**:
   - Applying theme variables to a sub-container instead of `body:has(#theme-toggle:checked)` leaves modals, toasts, and popovers in the wrong theme.

---

## 💻 Syntax Reference

```css
:root {
  color-scheme: dark;
  --bg-page: #080c16;
  --text-main: #f8fafc;
}

body:has(#theme-toggle:checked) {
  color-scheme: light;
  --bg-page: #f1f5f9;
  --text-main: #0f172a;
}
```

---

## 🌐 Browser Support

- `:has()`: ✅ 92%+ (Chrome 105+, Safari 15.4+, Firefox 121+)
- `color-scheme`: ✅ 98%+ (All modern browsers)
- `light-dark()`: ✅ 88%+ (Chrome 123+, Safari 17.5+, Firefox 120+)
