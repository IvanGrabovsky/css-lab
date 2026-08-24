# 11 — Cascade Layers

> Explicit specificity management and architecture for scalable stylesheets using `@layer reset, base, theme, components, overrides;`.

---

## 🎯 Overview

In large-scale codebases, CSS conflicts often lead to selector wars and overuse of `!important`. **Cascade Layers (`@layer`)** solve this by introducing an explicit ordering layer above standard selector specificity calculation.

---

## 💡 How It Works

1. **Explicit Priority Order**:
   ```css
   @layer reset, base, components, overrides;
   ```
2. **Precedence Over Selector Weight**: Any rule inside `@layer components` beats any rule inside `@layer base`, even if the base rule used multiple IDs (`#id #another-id .btn`).
3. **Layer Declaration Up-Front**: Declaring layer hierarchy at the top of your main stylesheet establishes the architecture regardless of file import order.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **The `!important` Layer Inversion Rule**:
   - In standard CSS, later layers win. BUT when `!important` is used, **earlier layers win!** An `!important` rule in `@layer reset` overrides an `!important` rule in `@layer components`. This is intentionally designed to allow reset defaults to enforce unbreakable constraints.
2. **Unlayered Styles Always Win**:
   - Styles written outside of any `@layer` declaration have higher priority than ANY normal layered rule, regardless of selector weight.
3. **Implicit Layer Creation from Imports**:
   - Importing styles via `@import url('lib.css') layer(framework);` places the entire stylesheet inside the `framework` layer. If you forget to declare `framework` in your initial `@layer` list, it gets appended to the very end with high priority!

---

## 💻 Syntax Reference

```css
@layer reset, base, components;

@layer base {
  body main button#submit { background: red; }
}

@layer components {
  .btn { background: blue; } /* WINS over #submit because layer order is higher */
}
```

---

## 🌐 Browser Support

- `@layer`: ✅ 95%+ (Chrome 99+, Safari 15.4+, Firefox 97+)
