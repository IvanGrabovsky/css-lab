# 03 — Container Queries

> Component-level responsive layouts adapting to parent container dimensions rather than viewport width.

---

## 🎯 Overview

Container Queries detach responsive design from the global viewport (`@media`), allowing individual components to adapt dynamically based on the width of whatever container they are dropped into (e.g. a wide main feed vs. a narrow sidebar).

---

## 💡 How It Works

1. **Establish Containment Context**: Set `container-type: inline-size` (and optional `container-name`) on the parent wrapper.
2. **Query Container Width**: Use `@container (min-width: 450px)` to adapt child elements.
3. **Container Query Units**: Use `cqw`, `cqh`, `cqi`, `cqb` (1cqi = 1% of container inline size).

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **The Missing `container-type` Silent Failure**:
   - Forgetting `container-type: inline-size` on the parent is the #1 mistake. Without it, `@container` queries will never match and fail silently without errors in dev tools.
2. **Infinite Height Sizing Loop (`container-type: size`)**:
   - Setting `container-type: size` queries both width and height, but causes the container height to collapse to `0` unless explicitly defined. In 95% of use cases, always use `container-type: inline-size`.
3. **Querying the Container Element Itself**:
   - An element cannot query its own container size inside an `@container` block. Styles inside `@container` apply to **descendants** of the container, not the container element itself.
4. **Nested Containers Collision**:
   - If multiple ancestors have `container-type`, `@container` binds to the **nearest ancestor**. Use named containers (`container: widget / inline-size` and `@container widget (...)`) to target specific parents.

---

## 💻 Syntax Reference

```css
/* Container Context */
.widget-wrapper {
  container-type: inline-size;
  container-name: card;
}

/* Query based on container size */
@container card (min-width: 480px) {
  .widget {
    display: grid;
    grid-template-columns: 1fr 2fr;
    gap: 1.5rem;
  }
}

/* Container Units */
.widget-title {
  font-size: clamp(1rem, 4cqi, 2rem);
}
```

---

## 🌐 Browser Support

- `@container`: ✅ 94%+ (Chrome 105+, Safari 16.0+, Firefox 110+)
