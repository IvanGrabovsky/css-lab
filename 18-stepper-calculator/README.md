# 18 — Stepper & Calculator

> Multi-step form wizard and dynamic pricing calculator engine built entirely with declarative CSS `:has(:checked)` state transitions — zero JavaScript.

---

## 🎯 Overview

Step wizards and onboarding calculators are vital UI components for SaaS platforms, e-commerce checkouts, and cloud provisioners. Using CSS `:has()` parent selectors, we can construct fully accessible, multi-stage state machines where forward and backward navigation, active progress bars, and cost calculations react instantly to user input.

---

## 💡 How It Works

1. **Hidden Radio Routing**: Radio buttons `<input type="radio" name="wizard-step">` maintain the active step state index.
2. **Label Triggering**: Next and previous buttons are semantically linked `<label for="step-N-radio">` elements that switch steps on click without JavaScript event handlers.
3. **Dynamic Progress Line**: The progress indicator uses `.stepper-form:has(#step-2-radio:checked) .progress-line::after { width: 50%; }`.
4. **Pane Visibility**: Panes display via `.stepper-form:has(#step-N-radio:checked) .pane-N { display: flex; }`.

---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **State Isolation with Conflicting Names**:
   - Using the same `name` attribute across steps causes selecting an option in Step 2 to uncheck the option in Step 1! Ensure each wizard step has a distinct radio name.
2. **Hiding Inactive Steps with `display: none`**:
   - Using `display: none` on inactive wizard panels prevents CSS transitions between steps. Use `opacity: 0; pointer-events: none; position: absolute;` for animated multi-step flows.
3. **Unbounded Math in Dynamic Counter Formulas**:
   - Calculating totals with `calc()` requires careful validation to prevent division by zero or NaN values when input values are empty.

---

## 💻 Syntax Reference

```css
/* Progress fill */
.stepper-form:has(#step-2-radio:checked) .progress-line::after {
  width: 50%;
}
.stepper-form:has(#step-3-radio:checked) .progress-line::after {
  width: 100%;
}

/* Active Pane Switch */
.stepper-form:has(#step-1-radio:checked) .pane-1,
.stepper-form:has(#step-2-radio:checked) .pane-2,
.stepper-form:has(#step-3-radio:checked) .pane-3 {
  display: flex;
}
```

---

## 🌐 Browser Support

- `:has()`: ✅ 92%+ (Chrome 105+, Safari 15.4+, Firefox 121+)
