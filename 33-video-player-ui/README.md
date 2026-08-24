# 33 — Video Player UI

> Glassmorphic custom video player controls with custom scrub sliders (`accent-color`), timeline duration counters, and hover-activated HUD overlays.

---

## 🎯 Overview

Default browser media player controls look inconsistent across Chrome, Safari, and Firefox. Modern streaming and media platforms build bespoke player skins.

Using modern CSS `accent-color`, range input pseudo-elements, and glassmorphism backdrop blurs, we can construct aesthetic video player skins.

---

## 💡 How It Works

1. **Custom Slider Styling**: `accent-color: #06b6d4` styles native range tracks instantly across all browsers.
2. **Backdrop Blur HUD**: Layering `backdrop-filter: blur(12px)` and a subtle dark gradient protects text contrast across bright video scenes.
3. **Responsive Geometry**: Uses `aspect-ratio: 16 / 9` with `object-fit: cover` to preserve video frame proportions.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Control HUD Auto-Hide While Scrubbing**:
   - Video controls that auto-hide on hover must NOT hide while the user is actively dragging the scrubber slider (use `:hover`, `:focus-within`, or `:active`).
2. **Browser Slider Pseudo-Element Split**:
   - WebKit (`::-webkit-slider-thumb`) and Firefox (`::-moz-range-thumb`) cannot be combined in a single comma-separated CSS rule; browsers will drop the entire block!
3. **Subtitle Contrast Over Bright Scenes**:
   - Video subtitles and HUD overlays must have a subtle background gradient scrim to maintain readability over bright white video footage.

---

## 💻 Syntax Reference

```css
.scrub-range {
  width: 100%;
  accent-color: #06b6d4;
  cursor: pointer;
}

.player-hud {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  backdrop-filter: blur(12px);
}
```

---

## 🌐 Browser Support

- `accent-color`: ✅ 95%+ (Chrome 93+, Safari 15.4+, Firefox 92+)
- `backdrop-filter`: ✅ 97%+
- `aspect-ratio`: ✅ 97%+
