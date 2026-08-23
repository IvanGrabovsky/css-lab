# CSS Lab

> A practical collection of modern CSS features, real-world UI components, and production-ready patterns.

CSS Lab is a hands-on learning repository focused on modern CSS. Each module demonstrates a practical use case rather than an isolated code snippet, making the repository both a learning resource and a reusable reference.

---

# 🎯 Goals

- Learn modern CSS through practical examples
- Understand how modern CSS features solve real UI problems
- Build reusable UI patterns
- Create a professional portfolio project
- Develop a long-term CSS knowledge base

---

# 📚 Learning Philosophy

Every module follows the same approach.

Instead of dozens of small snippets, each topic contains one polished demonstration that answers four questions:

1. What problem does this feature solve?
2. How does it work?
3. When should it be used?
4. How is it applied in real-world interfaces?

The focus is not only on learning CSS syntax, but also on understanding design decisions and component architecture.

---

# 🗺 Learning Roadmap

## Phase 1 — Modern CSS Foundations

Learn individual CSS features and understand their purpose.

| Module | Feature | Status |
|--------|---------|--------|
| 01 | clamp() | ✅ |
| 02 | :has() | ✅ |
| 03 | Container Queries | ✅ |
| 04 | Subgrid | ✅ |
| 05 | Scroll Animations | ✅ |
| 06 | View Transitions | ✅ |
| 07 | Anchor Positioning | ✅ |

---

## Phase 2 — Modern CSS Components

Combine multiple CSS features into reusable UI components.

| Module | Component | Features |
|--------|-----------|----------|
| 08 | Adaptive Product Card | clamp() + :has() + Container Queries |
| 09 | Basic Dashboard Grid | Container Queries + Subgrid |
| 10 | Interactive Form | :has() + Anchor Positioning |
| 11 | Settings Panel | Subgrid + :has() |
| 12 | Digital Wallet Pass | clamp() + Container Queries |
| 13 | Floating Action Menu | Anchor Positioning + :has() |
| 16 | Animated Gallery | View Transitions + :has() |
| 17 | Command Palette | Anchor Positioning + View Transitions |
| 18 | Design System Playground | All previously learned features |

---

## Phase 3 — Production UI Patterns

Build complete interfaces similar to those used in modern web applications.

| Module | Pattern | Features | Status |
|--------|---------|----------|--------|
| 19 | Modal Dialog | `<dialog>` + `@starting-style` + `::backdrop` | ✅ |
| 20 | Dropdown Menu | Anchor Positioning + `:has()` | ✅ |
| 21 | Sidebar Navigation | Container Queries + Grid | ✅ |
| 22 | Kanban Board | Subgrid + Scroll Snapping | ✅ |
| 23 | Data Table | Subgrid + `position: sticky` | ✅ |
| 24 | Audio Workstation | Container Queries + Subgrid + Grid | ✅ |
| 25 | Messaging App UI | Flexbox constraints + `scroll-snap` + `clamp()` | ✅ |
| 26 | Profile Page | View Transitions + Container Queries | ✅ |

---

## Phase 4 — Modern Aesthetics

Focus on visually stunning, modern design trends like Glassmorphism, Neon Glow, 3D Transforms, Mesh Gradients, Marquees, Dynamic Island, and Conic Gradient Borders.

| Module | Theme | Features | Status |
|--------|-------|----------|--------|
| 27 | Glassmorphism Landing Page | `backdrop-filter` + Advanced Gradients | ✅ |
| 28 | Noise & Texture UI | SVG Noise Filter + Blend Modes | ✅ |
| 29 | Bento Grid Layout | CSS Grid + Fluid Cards | ✅ |
| 30 | Neon Glow Components | `box-shadow` Glows + Text Effects | ✅ |
| 31 | CSS-Only Dark/Light Mode | CSS Variables + `:has()` | ✅ |
| 32 | Scroll-Driven Hero | `animation-timeline: scroll()` | ✅ |
| 33 | 3D Card Flip Gallery | `perspective` + `transform-style: preserve-3d` | ✅ |
| 34 | Image Carousel | `scroll-snap-type` + Flexbox | ✅ |
| 35 | Parallax Scrolling | CSS 3D Transforms / `perspective` | ✅ |
| 36 | Aurora Mesh Background | Mesh Gradients + GPU `@keyframes` + `filter: blur()` | ✅ |
| 37 | Infinite Marquee & Ticker | CSS Keyframes + `mask-image` + `animation-play-state` | ✅ |
| 38 | Apple Dock & Dynamic Island | `:has()` + Sibling Selectors + Spring Transitions | ✅ |
| 39 | Animated Gradient Border | CSS `@property --angle` + `conic-gradient` | ✅ |

---

# 🏗 Repository Structure

```text
css-lab/

├── Phase 1 — Modern CSS Foundations
│   ├── 01-clamp/
│   ├── 02-has/
│   ├── 03-container-queries/
│   ├── 04-subgrid/
│   ├── 05-scroll-animations/
│   ├── 06-view-transitions/
│   └── 07-anchor-positioning/
│
├── Phase 2 — Modern CSS Components
│   ├── 08-adaptive-product-card/
│   ├── 09-dashboard-layout/
│   ├── 10-interactive-form/
│   ├── 11-settings-panel/
│   ├── 12-digital-wallet-pass/
│   ├── 13-floating-action-menu/
│   ├── 16-animated-gallery/
│   ├── 17-command-palette/
│   └── 18-design-system-playground/
│
├── Phase 3 — Production UI Patterns
│   ├── 19-modal-dialog/
│   ├── 20-dropdown-menu/
│   ├── 21-sidebar-navigation/
│   ├── 22-kanban-board/
│   ├── 23-data-table/
│   ├── 24-audio-workstation/
│   ├── 25-messaging-app/
│   └── 26-profile-page/
│
├── Phase 4 — Modern Aesthetics
│   ├── 27-glassmorphism-landing-page/
│   ├── 28-noise-texture-ui/
│   ├── 29-bento-grid-layout/
│   ├── 30-neon-glow-components/
│   ├── 31-css-only-dark-light-mode/
│   ├── 32-scroll-driven-hero/
│   ├── 33-3d-card-flip/
│   ├── 34-image-carousel/
│   ├── 35-parallax-scrolling/
│   ├── 36-aurora-background/
│   ├── 37-infinite-marquee/
│   ├── 38-apple-dock-magnification/
│   └── 39-animated-gradient-border/
│
├── index.html
├── shared.css
├── style.css
└── README.md
```

---

# 📖 Module Structure

Every module contains:

```
README.md
```

- Feature overview
- Problem statement
- Syntax explanation
- Browser support
- Practical use cases
- Best practices
- Key takeaway
- Official documentation

```
index.html
```

- Interactive demo

```
style.css
```

- Complete implementation

---

# 🧩 Demo Principles

Every example should be:

- Practical
- Interactive
- Self-contained
- Easy to understand
- Production-oriented
- Focused on one concept
- Written with minimal or no JavaScript

---

# 🚀 Learning Progress

```
Modern CSS Foundations
████████████████████████ 100%

Modern CSS Components
████████████████████████ 100%

Production UI Patterns
████████████████████████ 100%

Modern Aesthetics
████████████████████████ 100%
```

---

# 📈 Repository Metrics

| Metric | Value |
|---------|------:|
| Completed Modules | 37 |
| Repository Phases | 4 |
| Practical Demos | 37+ |
| Real UI Components | 25+ |

---

# 🧠 Skills Covered

- Responsive Design
- Component-Based Layout
- State Management with CSS
- Modern Grid
- Fluid Typography
- Adaptive Components
- Native Animations
- Page Transitions
- Floating UI
- Design Systems
- Progressive Enhancement
- Production UI Patterns

---

# 📚 Resources

- MDN Web Docs  
  https://developer.mozilla.org/en-US/docs/Web/CSS

- CSS Specifications  
  https://www.w3.org/Style/CSS/

- Can I Use  
  https://caniuse.com/

---

# ⭐ Purpose

This repository is designed to evolve from learning individual CSS features into building complete production-ready user interfaces.

By the end of the project, CSS Lab will serve as:

- a personal knowledge base
- a practical CSS reference
- a UI component collection
- a portfolio project
- a showcase of modern CSS techniques

---

## 📄 License

This project is intended for educational purposes and continuous learning.