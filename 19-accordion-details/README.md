# 19 — Accordion & Details

> Accessible, zero-JavaScript collapsible disclosure widgets built with native HTML5 `<details name="group">`, CSS grid height interpolation, and `@starting-style`.

---

## 🎯 Overview

Collapsible accordions are standard across FAQ sections, sidebars, and nested document trees. Traditionally, animating height from `0` to `auto` and managing exclusive toggle states required JavaScript event handling.

With modern HTML `name="group"` attributes and CSS `interpolate-size: allow-keywords` (or grid-template-rows transition tricks), disclosure widgets are 100% declarative and native.

---

## 💡 How It Works

1. **Exclusive Grouping**: Adding `name="faq-group"` to multiple `<details>` elements causes the browser to close siblings automatically when a new one opens.
2. **Height Interpolation via Grid**:
   ```css
   .accordion-content {
     display: grid;
     grid-template-rows: 0fr;
     transition: grid-template-rows 0.3s ease;
   }
   .accordion-item[open] .accordion-content {
     grid-template-rows: 1fr;
   }
   ```
3. **Chevron Indicator**: Rotating the arrow indicator using `details[open] .chevron-icon { transform: rotate(-135deg); }`.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **Animating `<details>` Height to Auto**:
   - Prior to `interpolate-size: allow-keywords`, animating height from `0` to `auto` was impossible in CSS. Use CSS grid `grid-template-rows: 0fr -> 1fr` for universal smooth accordion expansion.
2. **Native Marker Arrow Removal Inconsistencies**:
   - Removing the default browser summary disclosure triangle requires both `list-style: none` (Firefox/Chrome) and `summary::-webkit-details-marker { display: none; }` (Safari).
3. **Exclusive Grouping with `name`**:
   - Adding `name="faq-group"` automatically turns `<details>` into an exclusive accordion where opening one item closes all others in modern browsers (Chrome 120+, Safari 17.2+).

---

## 💻 Syntax Reference

```html
<details name="faq-group" open>
  <summary>What is exclusive accordion grouping?</summary>
  <div class="content">
    <p>Natively supported in modern browsers.</p>
  </div>
</details>

<details name="faq-group">
  <summary>Does it need JavaScript?</summary>
  <div class="content">
    <p>Zero JavaScript required.</p>
  </div>
</details>
```

---

## 🌐 Browser Support

- `<details>` & `<summary>`: ✅ 99%+ (Universal)
- `name` attribute on `<details>`: ✅ 90%+ (Chrome 120+, Safari 17.2+, Firefox 125+)
- `interpolate-size`: ✅ 82%+ (Chrome 129+)
