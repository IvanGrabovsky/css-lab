# 48 — content-visibility & DOM Virtualization

> Supercharge page load and scrolling performance by up to 10x with pure declarative CSS DOM virtualization: `content-visibility: auto` and `contain-intrinsic-size`.

---

## 🎯 Overview

Rendering heavy, high-density interfaces with hundreds of cards, tables, or feed items traditionally causes long initial render times and scrolling frame drops because the browser calculates styles, layout, and paint for **every single DOM element** — even those miles off-screen.

JavaScript virtualized list libraries (like `react-virtual` or `tanstack-virtual`) work around this by unmounting off-screen DOM nodes, but at the cost of **breaking browser in-page search (`Ctrl+F`)**, breaking accessibility trees, and introducing complex resize measurement loops.

**`content-visibility: auto`** natively instructs the browser rendering engine to skip layout and painting for off-screen elements until they approach the viewport while keeping all nodes present and searchable in the DOM!

---

## 💡 How It Works

1. **Enable On-Demand Element Rendering**:
   ```css
   .feed-card {
     content-visibility: auto;
   }
   ```
2. **Prevent Scrollbar Jumps with `contain-intrinsic-size`**:
   ```css
   .feed-card {
     content-visibility: auto;
     contain-intrinsic-size: auto 250px;
   }
   ```
   - The `auto` keyword tells the browser to use `250px` initially, but automatically remember and reuse the **real rendered height** once the user scrolls past the element!

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **The Scrollbar Jumping / Jitter Trap**:
   - Omitting `contain-intrinsic-size` causes the browser to treat off-screen virtualized elements as having an intrinsic height of `0px`. As the user scrolls, elements suddenly pop into their real height, causing severe scrollbar jumping and unpredictable scroll positions.
   - **Fix**: Always pair `content-visibility: auto` with `contain-intrinsic-size: auto <estimated-height>`.
2. **Applying `content-visibility: auto` to Top-Level Layout Containers**:
   - Never put `content-visibility: auto` on `<body>`, `<main>`, or major grid wrappers! Doing so causes the entire page height to collapse until scrolled. Apply it strictly to individual repeated items (e.g. `.card`, `.row`, `.feed-item`).
3. **Accessibility & Find-in-Page (`Ctrl+F`)**:
   - Browsers automatically wake up and render elements virtualized with `content-visibility: auto` when a user searches for text on the page using `Ctrl+F` / `Cmd+F` or when an element receives keyboard focus.

---

## 💻 Syntax Reference

```css
.card {
  content-visibility: auto;
  contain-intrinsic-size: auto 300px;
}

/* Specific axis placeholders */
.horizontal-card {
  content-visibility: auto;
  contain-intrinsic-size: 350px 200px; /* width height */
}
```

---

## 🌐 Browser Support

- `content-visibility`: ✅ 86%+ (Chrome 85+, Edge 85+, Safari 18+)
- `contain-intrinsic-size: auto <length>`: ✅ 85%+ (Chrome 98+, Safari 18+)
