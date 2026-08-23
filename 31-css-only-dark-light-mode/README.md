# 31 — CSS-Only Dark/Light Mode

> Declarative theming with `color-scheme`, `prefers-color-scheme`, CSS Custom Properties, and interactive `:has(:checked)` toggle switches — zero JavaScript.

---

## 🎯 Overview

Building dark mode traditionally meant writing JavaScript event listeners, setting `localStorage`, and manipulating `document.documentElement.classList`.

Modern CSS provides native primitives for theming: `prefers-color-scheme`, `color-scheme: light dark`, `light-dark()`, and parent state inspection via `:has()`.

---

## 💡 How It Works

1. **Semantic CSS Tokens**: Define theme variables (`--bg`, `--surface`, `--text`) at the root.
2. **System Preference Detection**: Use `@media (prefers-color-scheme: dark)` to automatically respect OS settings.
3. **Pure CSS Manual Switcher**: Place an `<input type="checkbox" id="theme-toggle">` and override variables using `:has(#theme-toggle:checked)`.
4. **Native `light-dark()` Function**: Modern CSS allows `color: light-dark(#111, #fff);` which evaluates dynamically based on the active `color-scheme`.

---

## 💻 Syntax Reference

```css
:root {
  color-scheme: light dark;
  --bg: #ffffff;
  --text: #0f172a;
}

@media (prefers-color-scheme: dark) {
  :root {
    --bg: #0f172a;
    --text: #f8fafc;
  }
}

/* Manual toggle override via :has() */
.app:has(#theme-toggle:checked) {
  --bg: #0f172a;
  --text: #f8fafc;
}
```

---

## 🌐 Browser Support

- `prefers-color-scheme`: ✅ 98%+
- `:has()`: ✅ 92%+
- `light-dark()`: ✅ 88%+ (Chrome 123+, Safari 17.5+, Firefox 120+)
