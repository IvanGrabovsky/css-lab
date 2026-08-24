# 40 — 3D Card Flip

> Ultra-smooth 3D card flips on hover and focus using `perspective`, `transform-style: preserve-3d`, `rotateY()`, and `backface-visibility: hidden`.

---

## 🎯 Overview

The 3D card flip is a classic interactive UI pattern for revealing additional information (such as product specifications, user skillsets, or back-of-card details) without cluttering the initial layout or requiring JavaScript modal popups.

---

## 💡 How It Works

The pattern requires four essential CSS properties working in harmony:

1. **`perspective: 800px` on the Container**: Establishes 3D depth and focal distance. Lower values create dramatic fisheye perspective; higher values create subtle depth.
2. **`transform-style: preserve-3d` on the Inner Card**: Prevents the browser from flattening 3D child transformations onto a 2D plane.
3. **`backface-visibility: hidden` on Both Faces**: Hides each side when rotated away from the viewer.
4. **Pre-Rotated Back Face**: The reverse side starts at `transform: rotateY(180deg)`. On hover, the inner wrapper rotates 180°, smoothly bringing the back to the front.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Missing `transform-style: preserve-3d`**:
   - Forgetting `transform-style: preserve-3d` on the flipping card container causes the browser to flatten the card into 2D, rendering the back face invisible!
2. **Missing `backface-visibility: hidden`**:
   - If `backface-visibility: hidden` is omitted, the front face text will appear backward and mirror-inverted on the back side of the card.
3. **Perspective Stacking Context**:
   - Setting `perspective: 1000px` on the parent creates a 3D context. Setting perspective too low (e.g. `100px`) creates extreme fisheye distortion.

---

## 💻 Syntax Reference

```css
.card {
  perspective: 1000px;
}

.card__inner {
  position: relative;
  width: 100%;
  height: 100%;
  transform-style: preserve-3d;
  transition: transform 0.6s cubic-bezier(0.4, 0, 0.2, 1);
}

.card:hover .card__inner,
.card:focus-within .card__inner {
  transform: rotateY(180deg);
}

.card__face {
  position: absolute;
  inset: 0;
  backface-visibility: hidden;
  -webkit-backface-visibility: hidden;
}

.card__face--back {
  transform: rotateY(180deg);
}
```

---

## 🌐 Browser Support

- `perspective`: ✅ 99%+ (All modern browsers)
- `transform-style: preserve-3d`: ✅ 98%+
- `backface-visibility`: ✅ 98%+
