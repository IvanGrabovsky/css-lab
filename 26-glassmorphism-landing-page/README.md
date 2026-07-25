# Glassmorphism Landing Page

A complete, responsive landing page demonstrating the "Glassmorphism" design aesthetic using modern CSS.

## Concepts Covered
- **Glassmorphism**: Visual style mimicking frosted glass.
- `backdrop-filter: blur()`
- Semi-transparent CSS colors (`rgba()`)
- Inner borders and shadows for depth
- Animated CSS gradients & floating background elements
- Vanilla JavaScript for entrance animations (`IntersectionObserver`) and interactive cursor glow.

## What is Glassmorphism?
Glassmorphism is a UI trend characterized by a frosted glass effect. It creates a sense of depth and hierarchy by blurring the background behind an element while keeping the element itself slightly transparent.

**Key Characteristics:**
1. Background blur (`backdrop-filter`).
2. Multi-layered approach with objects floating in space.
3. Vivid backgrounds to highlight the blurred transparency.
4. Subtle light borders on the translucent objects.

## Key CSS Properties
The core of this effect is achieved with two properties:
```css
.glass-panel {
  background: rgba(255, 255, 255, 0.05); /* Semi-transparent background */
  backdrop-filter: blur(16px); /* Blurs whatever is behind the element */
  border: 1px solid rgba(255, 255, 255, 0.1); /* Subtle light border */
}
```

## Best Practices & Accessibility
- **Contrast**: Glassmorphism can suffer from low contrast. Always ensure text on glass panels is readable regardless of what is behind the panel.
- **Fallbacks**: `backdrop-filter` is widely supported, but for older browsers, ensure the `background` color has enough opacity to remain legible without the blur.
- **Performance**: Heavy use of `backdrop-filter` on large elements or many elements simultaneously can cause performance issues (jank) on lower-end devices. Use it sparingly.
- **Prefers Reduced Motion**: Always wrap continuous animations (like our floating orbs) in `@media (prefers-reduced-motion: reduce) { ... }` to respect user settings.

## JavaScript Enhancements
We use minimal Vanilla JS to add that extra "premium" feel:
1. **Intersection Observer**: Triggers CSS transition classes (`.slide-up`, `.fade-in`) only when the element enters the viewport.
2. **Hover Glow**: A radial gradient that follows the mouse cursor strictly within the boundaries of the glass cards.
