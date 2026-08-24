# 28 — Audio Workstation

## Feature Overview
A Digital Audio Workstation (DAW) represents one of the most complex UI layouts possible in a web application. It requires an intricate alignment of track headers to a main timeline grid, and a bottom mixer panel with individual channel strips that must adapt fluidly to the available screen width. This module demonstrates how to build an ultra-resilient DAW interface using **CSS Grid**, **CSS Subgrid**, and **Container Queries**.

## Problem Statement
Building a timeline interface where the track controls (left sidebar) must perfectly align horizontally with the track data (timeline lanes) is notoriously difficult. Without `subgrid`, developers often resort to syncing two separate lists via JavaScript scroll listeners or fixed row heights, which breaks down if content wraps. Furthermore, the mixer channel strips at the bottom need to behave intelligently—when the mixer panel is narrowed, strips should either shrink down or change their layout, which cannot be solved by viewport media queries since the user can manually resize the mixer pane itself.

## Syntax Explanation

### CSS Subgrid for Perfect Track Alignment
Subgrid allows nested elements to participate in their parent's grid sizing. The main layout is a grid, and the tracks list is a child that creates its own subgrid, allowing track headers and timeline lanes to align seamlessly to the parent grid rows.

```css
.daw-grid {
  display: grid;
  grid-template-columns: 250px 1fr;
  /* Parent defines the row sizes for each track */
  grid-template-rows: 40px repeat(auto-fill, minmax(80px, 1fr));
}

.track-row {
  display: grid;
  grid-template-columns: subgrid;
  /* Spans across both the header column and the timeline column */
  grid-column: 1 / -1;
}
```

### Container Queries for Mixer Strips
By defining the mixer panel as an inline-size container, the individual channel strips can adapt their layout (e.g., hiding labels or compressing faders) based on how much width the mixer panel currently has.

```css
.mixer-panel {
  container-type: inline-size;
  container-name: mixer;
}

@container mixer (max-width: 600px) {
  .channel-strip {
    /* Compress the strip layout */
    padding: 0.5rem;
  }
  .channel-strip .fader-label {
    display: none; /* Hide non-essential info when squished */
  }
}
```

## Browser Support
- **Container Queries:** All modern browsers (Chrome 105+, Safari 16+, Firefox 110+).
- **CSS Grid & Subgrid:** All modern browsers (Subgrid: Chrome 117+, Safari 16+, Firefox 71+).

## Practical Use Cases
- **Creative Software UIs:** DAWs, Video Editors, 3D Animation Timelines.
- **Gantt Charts & Schedulers:** Aligning a sidebar of tasks with a timeline view.
- **Complex Data Dashboards:** Where multiple interconnected widgets need perfectly synced horizontal and vertical alignment.

## Best Practices
- Define the macro-layout (Header, Main Timeline, Bottom Mixer) using CSS Grid.
- Use `subgrid` whenever sibling relationships across different DOM structures need to stay in perfect lockstep.
- Apply `container-type: inline-size` to panels that the user might resize (like a side panel or a bottom dock), and let the child components respond via `@container` queries.

## Key Takeaway
A production-ready complex software UI is achieved by combining three CSS features: CSS Grid for the macro-shell, Subgrid for intricate internal alignment across disparate panels, and Container Queries for context-aware panel components. This entirely removes the need for fixed heights or brittle JavaScript layout synchronization.

## Official Documentation
- [MDN: CSS Container Queries](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Container_Queries)
- [MDN: Subgrid](https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_Grid_Layout/Subgrid)


---

## ⚠️ Common Pitfalls & Gotchas (Поширені підводні камені)

1. **VU Meter Repaint Lag**:
   - Animating VU meter levels by changing `height` triggers continuous CPU layout reflows. Always animate `transform: scaleY()` with `transform-origin: bottom`.
2. **Custom Range Slider Touch Inconsistencies**:
   - Custom audio fader thumbs fail to slide on iOS Safari unless explicitly styled with `-webkit-appearance: none` and `touch-action: none`.
3. **Track Timeline Grid Misalignment**:
   - Track waveforms and beat markers drift out of sync on wide screens unless aligned to a shared CSS Grid template with identical column fractions.