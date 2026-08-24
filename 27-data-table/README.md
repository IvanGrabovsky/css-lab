# 27 — Data Table

## Feature Overview
Data tables are fundamental UI components for displaying complex, structured information. This module demonstrates how to build a robust, responsive data table using **CSS Grid**, **CSS Subgrid**, and **Sticky Positioning**.

## Problem Statement
Traditional HTML `<table>` elements are rigid and difficult to style responsively. While building grid-based tables using `div` elements provides more flexibility, ensuring that column widths stay perfectly aligned across all rows is challenging without `display: table` or rigid fixed widths. Furthermore, large datasets require fixed headers and sometimes fixed leading columns so context isn't lost while scrolling, which traditionally required complex JavaScript calculations.

## Syntax Explanation

### CSS Subgrid for Table Alignment
By defining the main table wrapper as a grid and applying `grid-template-columns: subgrid` to the table rows, each row's child elements (the cells) automatically participate in the parent's track sizing.

```css
.data-table {
  display: grid;
  /* Define the main column structure here */
  grid-template-columns: 50px 2fr 1fr 1fr 100px;
}

.table-row {
  display: grid;
  /* Inherit the parent's column definition */
  grid-template-columns: subgrid;
  /* Make the row span across all columns */
  grid-column: 1 / -1;
}
```

### Sticky Positioning
`position: sticky` allows elements to scroll normally until they reach a specified offset, at which point they "stick" in place.

```css
/* Sticky Header */
.table-header-group {
  position: sticky;
  top: 0;
  z-index: 10;
}

/* Sticky First Column */
.table-cell.sticky-col {
  position: sticky;
  left: 0;
  z-index: 5;
}
```

## Browser Support
- **Subgrid:** All modern browsers (Chrome 117+, Safari 16+, Firefox 71+).
- **Position Sticky:** All modern browsers (Chrome 56+, Safari 13+, Firefox 59+).

## Practical Use Cases
- **Admin Dashboards:** Displaying user lists, transactions, or system logs.
- **Financial Applications:** Complex data grids where seeing the header and primary identifier column (like a ticker symbol) is critical while scrolling horizontally.
- **Responsive Data Views:** Switching from a grid-based row layout on desktop to a stacked card layout on mobile.

## Best Practices
- Use `z-index` carefully when combining sticky headers and sticky columns. The intersection (e.g., top-left header cell) needs a higher `z-index` than both the row headers and the column headers.
- Always provide accessible roles (`role="table"`, `role="rowgroup"`, `role="row"`, `role="columnheader"`, `role="cell"`) when replacing standard `<table>` elements with `div`-based grids to maintain screen reader support.
- Ensure sticky elements have a solid background color; otherwise, scrolling content will be visible underneath them.

## Key Takeaway
CSS Subgrid makes `div`-based tables completely viable by solving the column alignment problem declaratively, while `position: sticky` provides native, performant fixed headers and columns without a single line of JavaScript.

## Official Documentation
- [MDN: CSS Subgrid](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Grid_Layout/Subgrid)
- [MDN: position: sticky](https://developer.mozilla.org/en-US/docs/Web/CSS/position)


---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Sticky Headers Failing Due to Parent Overflow**:
   - `position: sticky; top: 0;` on `<th>` elements will completely fail if ANY ancestor container has `overflow: hidden` instead of `overflow: auto`.
2. **Border Collapse Erasing Sticky Borders in Safari**:
   - Using `border-collapse: collapse` causes sticky header borders to detach and disappear during scrolling in WebKit. Use `border-collapse: separate; border-spacing: 0;`.
3. **Text Truncation Tooltip Clipping**:
   - Truncating cell text with `text-overflow: ellipsis` requires explicit `max-width` and `white-space: nowrap` on cell containers.