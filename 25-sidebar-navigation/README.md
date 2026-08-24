# 25 — Sidebar Navigation

## Feature Overview
Sidebar navigation is a cornerstone pattern in modern web application interfaces. This module demonstrates how to build a flexible, responsive sidebar navigation system using **CSS Container Queries** (`@container`) and **CSS Grid**.

## Problem Statement
Traditional sidebar navigation controls rely heavily on JavaScript state or rigid viewport media queries (`@media (min-width: ...)`). Viewport queries fail when a sidebar is embedded inside user-resizable containers, split views, or nested dashboard frames. Without container queries, components inside the sidebar cannot respond dynamically to the sidebar's specific width changes, leading to layout shifts or broken UI text when collapsed.

## Syntax Explanation

### Container Queries (`@container`)
Setting `container-type: inline-size` allows child elements to respond to the width of the sidebar itself, rather than the browser window.

```css
.sidebar {
  container-type: inline-size;
  container-name: sidebar;
  width: var(--sidebar-width, 260px);
  transition: width 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

/* Expanded Sidebar State (Default) */
.nav-item {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

/* Collapsed Sidebar State (< 180px container width) */
@container sidebar (max-width: 180px) {
  .nav-text,
  .nav-badge,
  .sidebar-section-title {
    display: none;
  }
  
  .nav-item {
    justify-content: center;
    padding: 0.75rem;
  }

  .nav-tooltip {
    display: block;
  }
}
```

### CSS Grid Layout
Using CSS Grid to define the main application shell ensures predictable column sizing and height management.

```css
.app-shell {
  display: grid;
  grid-template-columns: auto 1fr;
  grid-template-rows: 1fr;
  min-height: 100vh;
}
```

## Browser Support
- **Container Queries:** Supported in all modern browsers (Chrome 105+, Safari 16+, Firefox 110+).
- **CSS Grid:** Baseline widely supported in all browsers.

## Practical Use Cases
- **Collapsible Application Navigation:** Automatically morphing navigation links from full labels to icon-only buttons with tooltips when space is constrained.
- **Resizable Side Panels:** Building admin panels, IDE sidebars, or email clients where sidebars can be resized by the user.
- **Micro-State Components:** Adjusting badge counters, user profile snippets, and action buttons dynamically based on sidebar width.

## Best Practices
- Assign explicit `container-name` values when working with nested containers to avoid query targets conflicting.
- Combine `:checked` or CSS custom properties with `:has()` for zero-JavaScript or lightweight interactive sidebar collapse toggles.
- Use tooltips or `aria-label` elements in icon-only modes to maintain accessibility.

## Key Takeaway
Container Queries enable sidebars to become context-aware UI modules. The sidebar's content automatically reflows between expanded and compact icon-only views depending solely on the available width of the sidebar container, regardless of screen size.

## Official Documentation
- [MDN: CSS Container Queries](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Container_Queries)
- [MDN: CSS Grid Layout](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Grid_Layout)


---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Width Transition Layout Reflow Jank**:
   - Animating `width` from `260px` to `70px` causes browser layout recalculations on every frame. Use `transform: translateX()` or CSS Grid `grid-template-columns` for smoother expansion.
2. **Tooltip Clipping in Collapsed State**:
   - When the sidebar is collapsed and has `overflow: hidden`, navigation item tooltips will be clipped by the sidebar boundary. Use `position: fixed` or Popover API for tooltips.
3. **Missing `min-height: 100vh` on Main Shell**:
   - If the main page content is short, the sidebar might truncate halfway down the page unless the app wrapper has `min-height: 100vh`.