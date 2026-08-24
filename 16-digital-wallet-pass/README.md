# 16 — Digital Wallet Pass

## Feature Overview
Modern UI components need to look great across all devices and context areas. This module demonstrates how to build a highly adaptive Digital Wallet Boarding Pass using **Container Queries** for layout adjustments based on available space, and **`clamp()`** for fluid typography and spacing. 

## Problem Statement
Traditional responsive design relies on viewport-based media queries (`@media`). However, when placing a component like a boarding pass into different contexts (e.g., a wide web dashboard vs. a narrow mobile wallet app), it might break because the viewport is large, but its specific container is small. Furthermore, maintaining readable typography (like large flight numbers) across all screen sizes often requires writing numerous media queries for font sizes and padding.

## Syntax Explanation

### Container Queries
Container Queries allow elements to adjust their styling based on the size of their containing element rather than the viewport.

```css
.pass-wrapper {
  /* Establish a container for querying */
  container-type: inline-size;
  container-name: pass;
}

.pass-card {
  display: flex;
  flex-direction: row; /* Wide layout by default */
}

/* When the container is smaller than 500px, switch to a vertical layout */
@container pass (max-width: 500px) {
  .pass-card {
    flex-direction: column;
  }
  
  .barcode-section {
    border-left: none;
    border-top: 2px dashed #ccc;
  }
}
```

### `clamp()` for Fluid Sizing
The `clamp()` function enables fluid values that scale dynamically between a minimum and maximum bound.

```css
.flight-code {
  /* min-size, preferred-size (scales with viewport/container), max-size */
  font-size: clamp(2rem, 5vw, 4rem);
  padding: clamp(1rem, 2vw + 1rem, 2.5rem);
}
```

## Browser Support
- **Container Queries:** Supported in all modern browsers (Chrome 105+, Safari 16+, Firefox 110+).
- **`clamp()`:** Broadly supported in all modern browsers.

## Practical Use Cases
- **Modular Components:** Creating UI components (like tickets, cards, or widgets) that can be dropped into any layout and will adapt perfectly to their available space.
- **Fluid Typography:** Building dynamic headings that scale smoothly on mobile devices without requiring rigid media query breakpoints.
- **Digital Wallets:** Ensuring a ticket displays essential information properly whether embedded in an email or viewed on a smartwatch.

## Best Practices
- Define containers on parent layout wrappers rather than on every single element to optimize performance.
- Use `clamp()` for base text sizing, headings, and padding to create a seamless, fluid experience across varying screen dimensions.
- Combine Container Queries with CSS Grid/Flexbox to handle the macro-layout, using the queries for micro-layout adjustments inside the components.

## Key Takeaway
Container Queries and `clamp()` shift the focus of responsive design from the viewport to the component itself, enabling true modularity and perfectly fluid layouts.

## Official Documentation
- [MDN: CSS Container Queries](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Container_Queries)
- [MDN: clamp()](https://developer.mozilla.org/en-US/docs/Web/CSS/clamp)


---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Notch Mask Antialiasing Artifacts**:
   - Creating pass cutout notches using `radial-gradient(circle at ..., transparent 12px, ...)` can create jagged pixel edges. Use subpixel smoothing: `transparent 12px, var(--bg) 12.5px`.
2. **High Contrast Mode Striping**:
   - Windows Forced Colors / High Contrast mode removes background gradients. Ensure pass borders and divider lines have explicit `border: 1px solid CanvasText` fallbacks.
3. **Barcode Vector Distortion**:
   - Barcode SVGs must retain crisp 1px lines. Always specify `shape-rendering: crispEdges` on barcode graphics to prevent fuzzy subpixel blurring.