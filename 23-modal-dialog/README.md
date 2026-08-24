# 23 — Modal Dialog

A production-ready modal using the native HTML `<dialog>` element and modern CSS animations.

## Concepts Covered
- HTML `<dialog>` element
- `::backdrop` pseudo-element
- Animating discrete properties (`display`, `overlay`)
- `@starting-style` for entry animations

## Overview
This module demonstrates how to build a fully functional, accessible modal dialog using native web platform features, without relying on complex JavaScript libraries for focus trapping, backdrop management, or entry/exit animations.

## How It Works
1. **`<dialog>` Element**: Provides native accessibility (focus trapping, keyboard navigation) and layering (top layer).
2. **`::backdrop`**: Styles the area behind the dialog natively, including blur effects.
3. **`@starting-style`**: Defines the initial state for the entry animation before the element is fully rendered in the DOM, allowing us to transition the `display` and `overlay` properties smoothly.
4. **`allow-discrete`**: Added to the transition property to enable transitions on discrete properties like `display`.


---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Abrupt Exit Transitions Without Discrete Behavior**:
   - When a `<dialog>` closes, it immediately switches to `display: none`. To animate the exit fade, you must declare `transition-behavior: allow-discrete` on `display` and `overlay`.
2. **Opening with `.show()` Instead of `.showModal()`**:
   - Calling `dialog.show()` opens a non-modal popup without top-layer elevation and without a `::backdrop`. Always use `dialog.showModal()` for true modals.
3. **Background Body Scroll Bleed**:
   - While a modal is open, scrolling inside the modal can accidentally scroll the background page. Add `overscroll-behavior: contain` to the dialog content.