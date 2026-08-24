# 06 — View Transitions

> Smooth visual morphing and shared element transitions across DOM state updates.

---

## 🎯 Overview

The View Transitions API creates animated transitions between different DOM states or pages by capturing visual snapshots and interpolating position, size, and opacity changes.

---

## 💡 How It Works

- **Document Snapshots**: When `document.startViewTransition()` is called, the browser captures the outgoing state (`::view-transition-old`) and incoming state (`::view-transition-new`).
- **Named Elements (`view-transition-name`)**: By assigning matching `view-transition-name: hero-image;` to elements across two states, the browser smoothly morphs and resizes the element across states.
- **Declarative Navigation**: In modern MPA browsers, `@view-transition { navigation: auto; }` enables cross-page transitions automatically.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Duplicate `view-transition-name` Conflict**:
   - Each `view-transition-name` must be **globally unique** in the rendered DOM at any given moment. If two visible elements share the same transition name simultaneously, the entire view transition is aborted immediately!
2. **Text Morphing Artifacts**:
   - Assigning `view-transition-name` to a text container causes the text to stretch and distort during the transition as a raster snapshot.
   - **Fix**: Apply `view-transition-name` to wrapper boxes rather than typography lines, or use `contain: layout` to protect aspect ratio.
3. **Z-Index Layer Inversion**:
   - The pseudo-element tree (`::view-transition`) sits in the top layer above the `<html>` root. Standard page `z-index` properties will NOT reorder view transition pseudo-elements. Style the pseudo-elements directly (e.g. `::view-transition-group(my-card) { z-index: 10; }`).

---

## 💻 Syntax Reference

```css
/* Declarative Cross-Page Transition */
@view-transition {
  navigation: auto;
}

/* Morphing Shared Card Element */
.gallery-card.active {
  view-transition-name: selected-card;
}

/* Custom Transition Animation */
::view-transition-old(selected-card),
::view-transition-new(selected-card) {
  animation-duration: 0.4s;
  animation-timing-function: cubic-bezier(0.34, 1.56, 0.64, 1);
}
```

---

## 🌐 Browser Support

- View Transitions (SPA): ✅ 90%+ (Chrome 111+, Safari 18+, Edge 111+)
- View Transitions (Cross-document MPA): ✅ 80%+ (Chrome 126+, Safari TP)
