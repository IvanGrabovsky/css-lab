# 24 — Dropdown Menu

A robust, pure CSS dropdown menu utilizing Anchor Positioning, the Popover API, and `:has()`.

## Concepts Covered
- **Anchor Positioning**: Dynamically placing the dropdown menu relative to the trigger button using `anchor-name`, `position-anchor`, and `position-area`.
- **Popover API**: Using `popover` and `popovertarget` to handle the floating layer, focus management, and light-dismiss without JavaScript.
- **`:has()` Pseudo-class**: Changing the styling of the trigger button (and its chevron icon) based on whether the popover is currently open (`body:has(#dropdown-menu:popover-open)`).
- **CSS Transitions on Discrete Properties**: Using `@starting-style` and `allow-discrete` to animate the menu's entry and exit natively.

## Overview
This module demonstrates how modern web capabilities eliminate the need for JavaScript to create interactive, accessible, and properly positioned dropdown menus.


---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Anchor Coordinate Drift on Transformed Ancestors**:
   - If an anchor trigger is inside an ancestor with CSS `transform` or `filter`, coordinate calculation can drift unless using the modern Popover API in the top layer.
2. **Viewport Edge Overflow**:
   - Dropdown menus placed near the bottom or right edges of the screen will get cut off unless configured with `position-try-fallbacks: flip-block, flip-inline`.
3. **Nested Dropdown Dismissal**:
   - Clicking inside a nested dropdown submenu can accidentally dismiss the parent dropdown unless using `popover="auto"` hierarchical nesting.