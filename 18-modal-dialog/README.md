# Modal Dialog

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
