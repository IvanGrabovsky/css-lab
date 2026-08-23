# 34 — Pure CSS Image Carousel & Slider

> A hardware-accelerated, touch-friendly, fluid image slider built exclusively with modern CSS `scroll-snap-type`, smooth anchor navigation, and zero JavaScript.

---

## 🎯 Overview

Traditional web carousels rely heavily on bulky JavaScript libraries that hijack native scrolling, calculate touch velocities, and cause jank.

With CSS Scroll Snap Level 1, modern browsers handle momentum scrolling, magnetic locking, and swipe gestures natively on the compositor thread with 60+ FPS smoothness.

---

## 💡 How It Works

1. **Snap Container**: The parent viewport declares `scroll-snap-type: x mandatory;`, which directs the browser to always stop at a snap point after scrolling or swiping.
2. **Snap Alignment**: Each slide sets `scroll-snap-align: center;`, snapping directly into the center of the frame.
3. **Smooth Anchoring**: Applying `scroll-behavior: smooth;` to the viewport allows `<a href="#slide-N">` anchor links (dots, thumbnails, arrows) to glide smoothly to the target slide without script code.
4. **Gesture Isolation**: `overscroll-behavior-x: contain;` prevents lateral swipe gestures from inadvertently triggering browser navigation history.

---

## 💻 Syntax Reference

```css
.carousel-viewport {
  display: flex;
  overflow-x: auto;
  scroll-snap-type: x mandatory;
  scroll-behavior: smooth;
  overscroll-behavior-x: contain;
  -webkit-overflow-scrolling: touch;
  scrollbar-width: none;
}

.carousel-slide {
  flex: 0 0 100%;
  scroll-snap-align: center;
  scroll-snap-stop: always;
}
```

---

## 🌐 Browser Support

- `scroll-snap-type`: ✅ 98%+ (All modern browsers)
- `scroll-snap-align`: ✅ 98%+
- `scroll-behavior: smooth`: ✅ 97%+
