# Dashboard Layout

## Feature Overview
Dashboards represent some of the most complex UI challenges because they require macro-layouts (the application shell) and micro-layouts (individual widgets) to interact seamlessly. This module demonstrates how to build an ultra-resilient dashboard using **CSS Grid**, **Container Queries**, and **CSS Subgrid**.

## Problem Statement
Building responsive dashboards with traditional media queries is inherently flawed. A widget might look fine on a tablet viewport, but if placed in a narrow sidebar column on a desktop monitor, the viewport media query will fail to adapt the widget to its actual constrained space. Additionally, aligning internal content across different widgets (like metric titles and large numbers) often results in jagged layouts if content lengths vary.

## Syntax Explanation

### Container Queries for Widgets
By defining a grid container with `container-type: inline-size`, all child widgets can adapt based on the available width of that grid, regardless of the overall viewport.

```css
.dashboard-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  container-type: inline-size;
  container-name: dashboard;
}

@container dashboard (max-width: 600px) {
  .metric-card {
    /* Switch to a compact layout when the container is narrow */
    flex-direction: row;
    align-items: center;
  }
}
```

### CSS Subgrid for Alignment
Subgrid allows nested elements to participate in their parent's grid sizing. If multiple widgets sit in a row, subgrid ensures their internal headers, bodies, and footers align perfectly.

```css
.metric-card {
  display: grid;
  /* Inherit row tracks from the parent grid */
  grid-template-rows: subgrid;
  grid-row: span 3;
}
```

## Browser Support
- **Container Queries:** All modern browsers (Chrome 105+, Safari 16+, Firefox 110+).
- **CSS Grid & Subgrid:** All modern browsers (Subgrid: Chrome 117+, Safari 16+, Firefox 71+).

## Practical Use Cases
- **Analytics Dashboards:** Where users can resize the sidebar or add/remove columns, requiring widgets to be fully context-aware.
- **Admin Panels:** Combining fixed macro-navigation with fluid content grids.
- **Card Grids:** Any grid of cards where internal vertical alignment of disparate content is required.

## Best Practices
- Define the macro-layout (Sidebar + Header + Main Content) using standard CSS Grid on the `body` or `.app-shell`.
- Isolate the widget grid by giving it `container-type: inline-size`.
- Use `auto-fit` with `minmax()` for the primary widget grid to allow natural reflowing before container queries explicitly change widget styles.

## Key Takeaway
A production-ready dashboard is achieved by combining three CSS features: CSS Grid for the macro-shell, Container Queries for context-aware widgets, and Subgrid for internal cross-widget alignment. This completely removes the need for viewport-based breakpoints or JavaScript resize listeners.

## Official Documentation
- [MDN: CSS Container Queries](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Container_Queries)
- [MDN: Subgrid](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Grid_Layout/Subgrid)
