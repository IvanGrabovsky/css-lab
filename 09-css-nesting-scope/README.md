# 09 — CSS Nesting & @scope

> Native CSS Nesting (`&`) and boundary encapsulation via `@scope (root) to (slot)` for clean modular stylesheets without Sass preprocessors.

---

## 🎯 Overview

Modern CSS natively provides **CSS Nesting** and **`@scope`**, allowing robust component architecture and "donut scoping" directly in the browser engine without build-time compilers.

---

## 💡 How It Works

1. **Native Nesting**: Nest child classes, pseudo-classes, and media queries using `&`.
2. **`@scope` Boundary Scoping**: Limit where styles apply from a root element down to an optional slot boundary ("donut scoping"):
   ```css
   @scope (.card) to (.card-slot) {
     p { color: #94a3b8; }
   }
   ```

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Nesting Without `&` vs Tag Selectors (Relaxed Syntax)**:
   - In modern CSS Nesting Level 1 (relaxed spec), naked tag selectors like `p { color: red; }` are valid inside nested blocks. However, in older browser versions, omitting `&` (e.g. `p` instead of `& p`) caused silent parsing errors.
2. **Specificity Behavior with `:is()` Under the Hood**:
   - Native CSS nesting expands selectors using `:is()`. For example, `.parent { .child { ... } }` evaluates as `:is(.parent) .child`. This means the specificity takes the **highest** possible specificity in any comma-separated list!
3. **`@scope` Scoping Root Specificity**:
   - `:scope` inside an `@scope` rule has the specificity of a standard pseudo-class (`0-1-0`), not the selector used in `@scope (.class)`. Keep this in mind when styling `:scope`.

---

## 💻 Syntax Reference

```css
/* Scoped with Donut Hole */
@scope (.media-card) to (.media-content) {
  :scope {
    border-radius: 1.5rem;
    background: rgba(15, 23, 42, 0.7);
  }
  img {
    aspect-ratio: 16 / 9;
  }
}
```

---

## 🌐 Browser Support

- CSS Nesting: ✅ 92%+ (Chrome 120+, Safari 17.2+, Firefox 117+)
- `@scope`: ✅ 86%+ (Chrome 118+, Safari 17.4+)
