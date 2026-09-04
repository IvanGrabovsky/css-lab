# 49 — CSS Scroll-State Container Queries (`@container scroll-state`)

> The cutting-edge **CSS Container Queries Level 2** standard: Declaratively detect and style elements based on whether they are **stuck**, **snapped**, or **overflowing** — with 100% pure CSS and zero JavaScript scroll listeners or IntersectionObservers.

---

## 🎯 Overview

For over two decades, implementing sticky header morphing, scroll-aware navbar collapses, active carousel slide indicators, or dynamic scroll shadows required JavaScript `window.addEventListener('scroll')` handlers, `getBoundingClientRect()`, or `IntersectionObserver` callbacks.

These JavaScript approaches:
- Degrade 60fps scrolling performance by triggering main-thread layout thrashing.
- Introduce timing delays and visual frame jitter during rapid gestures.
- Break when components are embedded in different scrolling parents.

**CSS Scroll-State Queries** introduce `container-type: scroll-state` and `@container scroll-state(...)` queries directly into the browser compositor engine!

---

## 💡 How It Works

### 1. Declare a Scroll-State Container
```css
.sticky-header-container {
  position: sticky;
  top: 0;
  container-type: scroll-state;
}
```

### 2. Style Based on Sticky State (`stuck`)
```css
/* Triggers automatically when top: 0 boundary is reached and pinned */
@container scroll-state(stuck: top) {
  .nav-bar {
    background: rgba(15, 23, 42, 0.85);
    backdrop-filter: blur(20px);
    border-radius: 9999px;
    padding: 0.5rem 1.25rem;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5), 0 0 20px rgba(99, 102, 241, 0.35);
    transform: scale(0.96);
  }

  .nav-tagline {
    display: none;
  }

  .nav-quick-actions {
    display: flex;
  }
}
```

### 3. Style Snapped Items in Carousels (`snapped`)
```css
.snap-card-wrapper {
  scroll-snap-align: center;
  container-type: scroll-state;
}

@container scroll-state(snapped: inline) {
  .snap-card {
    transform: scale(1.08) translateY(-6px);
    border-color: #6366f1;
    box-shadow: 0 20px 40px rgba(99, 102, 241, 0.4);
    filter: brightness(1.15);
  }

  .active-indicator {
    opacity: 1;
  }
}
```

### 4. Dynamic Scroll Hints (`overflowing`)
```css
.scrollable-feed {
  overflow-y: auto;
  container-type: scroll-state;
}

/* Hide scroll hint arrow when user reaches bottom of container */
@container scroll-state(overflowing: bottom) {
  .scroll-down-hint {
    opacity: 1;
    pointer-events: auto;
  }
}
```

---

## 📊 Scroll-State Query Features

| Query Feature | Possible Values | Common Real-World Use Case |
|:---|:---|:---|
| `stuck` | `none`, `top`, `bottom`, `left`, `right` | Sticky nav morphing, back-to-top FAB appearance, sticky table column shadows |
| `snapped` | `none`, `block`, `inline`, `x`, `y`, `both` | Touch carousels, Apple Watch style wheel selectors, snap card glowing focus |
| `overflowing` | `none`, `top`, `bottom`, `left`, `right`, `inline`, `block` | Dynamic scroll edge gradients, "scroll to reveal" prompts, fade masks |
| `scrolled` | `none`, `top`, `bottom`, `left`, `right` | Detect whether container has been scrolled away from its starting position |

---

## ⚠️ Common Pitfalls & Best Practices (Поширені підводні камені)

1. **Placing `container-type: scroll-state` on the Wrong Node**:
   - The `@container` query styles the **descendants** of the container element, not the container itself (unless combined with nesting or sub-wrappers). Wrap your sticky item inside a dedicated container wrapper with `position: sticky; top: 0; container-type: scroll-state`.
2. **Circular Dependency Loops**:
   - If changing `@container scroll-state(stuck: top)` causes the element's height or position to un-stick itself (e.g. changing `margin-top` dramatically), it can cause rapid oscillation (layout thrashing). Only animate internal visual properties like `background`, `padding`, `border-radius`, `transform`, and `opacity`.
3. **Progressive Enhancement**:
   - Provide a solid fallback design for older browsers using standard CSS `position: sticky`, while modern supporting browsers automatically receive fluid scroll-state morphing.

---

## 🌐 Browser Support & Spec Status

- **W3C Specification**: CSS Container Queries Level 2 (Editor's Draft)
- **Chromium Engines**: Chrome 133+, Edge 133+, Opera 119+ (Feb 2025)
- **Safari / WebKit**: In development (Webkit Feature Flags)
- **Firefox / Gecko**: Under review (Bugzilla 1912854)
