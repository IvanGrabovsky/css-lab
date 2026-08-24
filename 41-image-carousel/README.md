# 41 — Image Carousel

> Hardware-accelerated image slider featuring smooth GPU transform translation, zero page jumping, active thumbnail sync, and glassmorphic overlays.

---

## 🎯 Overview

Traditional pure CSS carousels relying on URL fragment anchors (`<a href="#slide-2">`) cause the entire browser window to jump because the browser repositions the page scrollport to align the anchor target.

This module demonstrates a **Zero-Jump Pure CSS State Machine** using `<input type="radio">` and `:has(:checked)`, animating the slide track with GPU-accelerated `transform: translate3d(...)` at 60 FPS without moving the page scroll position by a single pixel.

---

## 💡 How It Works

1. **Zero-Jump Radio State Machine**:
   - Hidden radio inputs control the active slide index.
   - Navigation arrows, pagination dots, and thumbnails are semantic `<label for="...">` elements that switch states without altering window scroll.
2. **GPU-Accelerated Track Translation**:
   ```css
   .carousel-track {
     display: flex;
     width: 500%;
     transition: transform 0.55s cubic-bezier(0.25, 1, 0.5, 1);
   }

   .carousel-frame:has(#slide-2-radio:checked) .carousel-track {
     transform: translate3d(-20%, 0, 0);
   }
   ```
3. **Synchronized Active Highlights**:
   - The active thumbnail and pagination dot illuminate and scale dynamically based on `:has(#slide-N:checked)`.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **The URL Fragment Anchor Jump Trap**:
   - Using `<a href="#slide-2">` triggers the browser default scrollport anchor behavior, causing the entire window to jump vertically. Use CSS radio state machines (`:has(:checked)`) for zero-jump sliding.
2. **Horizontal Track Overflow**:
   - Slide tracks with `width: 500%` will expand the page viewport unless the outer container has `overflow: hidden`.
3. **Touch Swipe Interference**:
   - When using CSS radio sliding, mobile swipe gestures should be supplemented with `touch-action: pan-y` to allow natural vertical page scrolling.

---

## 💻 Syntax Reference

```css
/* Zero-Jump Slide Shifting */
.carousel-frame:has(#slide-1-radio:checked) .carousel-track { transform: translate3d(0%, 0, 0); }
.carousel-frame:has(#slide-2-radio:checked) .carousel-track { transform: translate3d(-20%, 0, 0); }
.carousel-frame:has(#slide-3-radio:checked) .carousel-track { transform: translate3d(-40%, 0, 0); }
.carousel-frame:has(#slide-4-radio:checked) .carousel-track { transform: translate3d(-60%, 0, 0); }
.carousel-frame:has(#slide-5-radio:checked) .carousel-track { transform: translate3d(-80%, 0, 0); }
```

---

## 🌐 Browser Support

- `:has()`: ✅ 92%+ (Chrome 105+, Safari 15.4+, Firefox 121+)
- `transform: translate3d()`: ✅ 99%+ (Hardware accelerated everywhere)
