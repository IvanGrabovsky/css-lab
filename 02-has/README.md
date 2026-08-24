# 02 — :has()

> Parent selection, state-driven sibling interactions, and declarative reactive DOM styling — zero JavaScript.

---

## 🎯 Overview

`:has()` is a relational pseudo-class that enables selecting and styling an element based on its descendants, direct children, or adjacent siblings.

```css
.card:has(input:checked) {
  border-color: #6366f1;
  box-shadow: 0 0 20px rgba(99, 102, 241, 0.4);
}
```

---

## 💡 How It Works

- **Parent Styling**: Styles a container when a specific child is present (`.card:has(img)`).
- **Form State Machine**: Reacts to validity or checked states (`.field:has(:invalid:not(:placeholder-shown))`).
- **Previous Sibling Selection**: Styles preceding siblings (`li:has(+ li:hover)` styles the element directly *before* the hovered one).

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Nested `:has()` is Illegal (`:has(:has())`)**:
   - The CSS specification explicitly prohibits nesting `:has()` inside `:has()` (e.g. `article:has(section:has(p))`). The selector engine rejects the rule as invalid.
   - **Fix**: Combine selector chains directly: `article:has(section p)` or `article:has(> section > p)`.
2. **Pseudo-Elements are Forbidden Inside `:has()`**:
   - You cannot target pseudo-elements inside `:has()` (e.g. `.card:has(::before)` or `.card:has(::after)` will fail). Pseudo-elements exist only in the render tree, not the DOM tree.
3. **Specificity Inheritance**:
   - The specificity of `:has()` is determined by its **most specific argument** inside parentheses. For example, `:has(#id)` gives the entire selector ID-level specificity!
4. **Performance Overhead on Universal Selectors**:
   - Writing `*:has(...)` forces the browser to evaluate the condition for every single DOM node on every DOM mutation. Always prefix `:has()` with a concrete class or tag name (e.g. `.form-group:has(...)`).

---

## 💻 Syntax Reference

```css
/* Reactive Form Group */
.form-group:has(input:focus) {
  border-color: #6366f1;
}

/* Previous Sibling Targeting */
.nav-item:has(+ .nav-item:hover) {
  opacity: 0.7;
}

/* Card Selection */
.pricing-card:has(input:checked) {
  transform: scale(1.05);
}
```

---

## 🌐 Browser Support

- `:has()`: ✅ 93%+ (Chrome 105+, Safari 15.4+, Firefox 121+)
