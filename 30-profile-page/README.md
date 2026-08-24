# 30 — Profile Page

> A modern profile layout using View Transitions and Container Queries.

## 🎯 Feature Overview

This module demonstrates how to build a dynamic profile page component that features:
1. **Container Queries (`@container`)**: The profile layout adjusts based on available space rather than viewport width, ensuring components are truly modular.
2. **View Transitions API**: Smooth, native cross-fade and slide animations when navigating between different tabs (Posts, Media, Likes).

## 💡 The Problem

Traditional media queries (`@media`) require components to know their context (the viewport). A component might look great at `1200px` full width, but completely break when placed in a `400px` sidebar at the same viewport width. 

Furthermore, animating tab changes or navigating within a page typically required complex JavaScript orchestration to measure DOM elements, apply transition classes, and manage state.

## 🔑 The Solution

### 1. Container Queries
By setting `container-type: inline-size` on the parent container, child elements can query the *container's* width (`@container (min-width: X)`) instead of the viewport. This means the profile layout can be dropped anywhere (a sidebar, a modal, or a full page) and it will always adapt gracefully.

### 2. View Transitions
The View Transitions API (`document.startViewTransition()`) allows us to capture the DOM state before and after a change (like switching tabs). The browser automatically creates a smooth cross-fade, and we can customize it further using CSS pseudo-elements like `::view-transition-old()` and `::view-transition-new()`.

## 🛠 Features Explored
- `@container` rules for responsive grids
- `document.startViewTransition` for SPA-like navigation without a framework
- Custom CSS variables for state management
- Advanced CSS Grid for layout
- Premium modern aesthetics (glassmorphism, subtle shadows, vibrant accents)

## 📚 Resources
- [MDN: CSS Container Queries](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Container_Queries)
- [MDN: View Transitions API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transitions_API)


---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Activity Heatmap Mobile Overflow**:
   - 52-week activity commit heatmaps exceed mobile screen widths. Wrap the heatmap in a container with `overflow-x: auto; scrollbar-width: thin;`.
2. **Avatar Status Badge Clipping**:
   - Applying `border-radius: 50%` and `overflow: hidden` to an avatar container clips online status indicator badges positioned on the border. Put badges outside the clipped container.
3. **Tab Focus Outline Invisibility**:
   - Custom animated tab switchers must retain visible keyboard focus outlines (`:focus-visible`) for accessibility compliance.