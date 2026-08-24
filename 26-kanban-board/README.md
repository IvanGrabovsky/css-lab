# 26 — Kanban Board

## Feature Overview
A Kanban board is a visual project management tool that organizes tasks into columns representing workflow stages. This module demonstrates how to build a production-ready, scroll-snapping Kanban board using **CSS Subgrid** and **CSS Scroll Snapping**.

## Problem Statement
Traditional Kanban boards built with JavaScript frameworks manage card alignment and column heights imperatively. Without Subgrid, aligning card sections (header, body, footer) across multiple cards within a column is either impossible or requires fixed heights that break at varying content lengths. CSS Scroll Snapping solves the mobile UX problem of swipeable columns without requiring any JavaScript or third-party libraries.

## Syntax Explanation

### CSS Subgrid
Subgrid enables child elements within a grid track to inherit and participate in the parent grid's row or column definitions. This is essential for aligning card contents across sibling cards.

```css
.kanban-column {
  display: grid;
  /* Each card will span 3 rows: header, body, footer */
  grid-template-rows: auto 1fr auto;
  gap: 0.75rem;
}

.kanban-card {
  display: grid;
  /* Inherit the column's row tracks */
  grid-row: span 3;
  grid-template-rows: subgrid;
}
```

### CSS Scroll Snapping
Scroll snapping creates a smooth, intentional scroll experience where content snaps to defined positions — ideal for swiping through Kanban columns on mobile.

```css
.kanban-board {
  overflow-x: auto;
  scroll-snap-type: x mandatory;
  scroll-padding: 1rem;
}

.kanban-column {
  scroll-snap-align: start;
}
```

## Browser Support
- **Subgrid:** All modern browsers (Chrome 117+, Safari 16+, Firefox 71+).
- **Scroll Snapping:** All modern browsers (Chrome 69+, Safari 11+, Firefox 68+).

## Practical Use Cases
- **Project Management Boards:** Trello-style boards where tasks move between workflow columns.
- **Mobile Swiping UX:** Horizontally swipeable card columns with guaranteed snap alignment.
- **Card Alignment:** Ensuring card metadata rows (assignee, due date, tags) align precisely across cards within a column.

## Best Practices
- Use `scroll-snap-type: x mandatory` for strict snap behavior on mobile, and `x proximity` for looser desktop snapping.
- Set `scroll-padding` on the scroll container to account for sticky headers or fixed sidebars.
- Combine `subgrid` with `grid-row: span N` so cards consistently occupy the correct number of parent rows.

## Key Takeaway
Subgrid solves cross-card visual alignment declaratively, while CSS Scroll Snapping delivers native-feeling swipe navigation — together they eliminate the need for JavaScript in building a polished, production-quality Kanban board.

## Official Documentation
- [MDN: Subgrid](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Grid_Layout/Subgrid)
- [MDN: CSS Scroll Snap](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Scroll_Snap)


---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Mobile Gesture Conflict with Horizontal Scroll**:
   - Swiping through Kanban columns on mobile can trigger browser back/forward history navigation. Add `overscroll-behavior-x: contain` to the board container.
2. **Column Height Synchronization Collapse**:
   - If one column has 20 cards and another has 2, the board can look unbalanced. Give column card lists independent `overflow-y: auto; max-height: calc(100vh - 200px);`.
3. **Card Drag Shadow Clipping**:
   - When cards are dragged or hovered with large `box-shadow` values, they can get clipped by the column border unless the column list has internal padding.