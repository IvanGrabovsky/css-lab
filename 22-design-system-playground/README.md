# 22 — Design System Playground

A practical module demonstrating how to consolidate modern CSS features into a cohesive design system playground.

## Concepts Covered
- CSS Custom Properties (Variables)
- Fluid Typography with `clamp()`
- CSS Grid for flexible component layouts
- Component styling using semantic names
- Modern CSS theming

## Overview
This module brings together many of the concepts learned in the previous modules to create a simple, scalable design system foundation.

## Features
- Scalable typography system
- Color palette based on custom properties
- Responsive grid layouts
- Base component styling (buttons, cards)


---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Over-Specific Design Token Selectors**:
   - Defining design tokens with `.theme-dark .button { ... }` makes component overrides difficult. Define tokens strictly as custom properties on `:root` and change variable values, not selectors.
2. **Missing Fallback in `var()`**:
   - Always supply fallbacks for critical design tokens: `var(--radius-md, 0.5rem)` prevents total UI breakdown if a token stylesheet fails to load.
3. **Hardcoded Color Utilities**:
   - Creating utilities with raw hex codes (`color: #3b82f6`) breaks multi-theme support. Always bind utilities to semantic design tokens (`color: var(--primary)`).