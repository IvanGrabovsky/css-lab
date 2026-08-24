# 31 — Split Pane Layout

> Production IDE code-editor & preview split-pane layout engineered with native CSS `resize: horizontal`, flexible container math, and boundaries.

---

## 🎯 Overview

Split-pane layouts are fundamental to developer tools, dashboards, and media editors. By combining native CSS `resize: horizontal` with flexbox layout flow, we can build high-performance draggable multi-pane workspaces without heavyweight JavaScript splitter libraries.

---

## 💡 How It Works

1. **Native Resize Handle**: Setting `resize: horizontal` and `overflow: auto` on the left pane enables the browser's hardware-accelerated drag resize corner.
2. **Fluid Expansion**: The right pane uses `flex: 1 1 0%` to automatically claim all remaining horizontal real estate.
3. **Clamping Limits**: Setting `min-width: 280px` and `max-width: 75%` protects the layout from extreme collapse.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Collapse Without Min/Max Boundaries**:
   - Dragging a `resize: horizontal` pane without `min-width: 250px` and `max-width: 75%` can completely crush neighboring editor panes to 0px.
2. **Right Pane Flex Auto Sizing**:
   - The flexible companion pane must have `flex: 1 1 0%` and `min-width: 0` so it absorbs resized space without breaking outer layout containers.
3. **Touch Device Dragging**:
   - Native CSS `resize` handles are designed for mouse cursor dragging. Provide accessible keyboard width controls or touch gestures for mobile users.

---

## 💻 Syntax Reference

```css
.split-container {
  display: flex;
}

.pane-left {
  width: 50%;
  min-width: 280px;
  max-width: 75%;
  resize: horizontal;
  overflow: auto;
}

.pane-right {
  flex: 1 1 0%;
  min-width: 260px;
}
```

---

## 🌐 Browser Support

- `resize: horizontal`: ✅ 98%+ (All modern desktop browsers)
