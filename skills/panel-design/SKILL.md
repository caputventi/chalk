---
name: panel-design
description: "Design system reference for the chalk dashboard. Load when modifying panel HTML, CSS, viewer pages, or templates. Triggers on: 'panel design system', 'panel design rules', 'panel styling', 'viewer template', 'design tokens'. Also load automatically when any skill or agent modifies generator/build.py or panel templates."
---

# Panel design system

Reference skill. Follow these rules when modifying any panel HTML/CSS/JS.

## Design tokens

```css
:root {
  --bg: #FAFAF8;
  --card: #FFFFFF;
  --card-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 1px 2px rgba(0,0,0,0.06);
  --card-shadow-hover: 0 4px 12px rgba(0,0,0,0.08), 0 2px 4px rgba(0,0,0,0.04);
  --primary: #4F46E5;          /* Indigo — interactive elements, active states */
  --primary-light: rgba(79,70,229,0.08);
  --secondary: #F59E0B;        /* Amber — warnings, countdowns, badges */
  --secondary-light: rgba(245,158,11,0.08);
  --success: #0D9488;          /* Teal — completion states */
  --success-light: rgba(13,148,136,0.08);
  --danger: #EF4444;           /* Red — exam urgency */
  --text: #1E1E2E;
  --text-dim: #6B7280;
  --text-faint: #9CA3AF;
  --border: #E5E7EB;
  --radius-sm: 8px;
  --radius: 12px;
  --radius-lg: 16px;
  --font-sans: 'Inter', -apple-system, system-ui, sans-serif;
  --font-mono: 'JetBrains Mono', 'SF Mono', monospace;
  --transition: 0.2s cubic-bezier(0.4, 0, 0.2, 1);
}
```

## Typography hierarchy

| Element | Size | Weight | When to use |
|---------|------|--------|-------------|
| Course name | 1.5rem | 700 | Page title, one per course page |
| Section header | 1.1rem | 600 | Widget titles (Schedule, Exercises, Progress) |
| Card title | 1rem | 500 | Exercise names, proof names |
| Body text | 0.9rem | 400 | Content, descriptions |
| Caption/label | 0.8rem | 400 | Tags, dates, counts |

Inter for all text. JetBrains Mono for countdown numbers and code only.

## Color semantics

| Color | CSS var | Usage | Never use for |
|-------|---------|-------|---------------|
| Indigo | `--primary` | Interactive elements, active nav, links, filter pills | Decoration |
| Amber | `--secondary` | Countdown warnings, week badges, in-progress states | Backgrounds |
| Teal | `--success` | Completed/mastered states, topic tags | Borders |
| Red | `--danger` | Exam urgency, exam week accent | General warnings |

## Card patterns

- Background: `var(--card)` (white)
- Separation: `box-shadow: var(--card-shadow)` — NEVER use borders for card edges
- Corners: `border-radius: var(--radius)` (12px)
- Padding: 20-24px
- Hover: `transform: translateY(-2px)` + `box-shadow: var(--card-shadow-hover)`
- Transition: `var(--transition)`
- Internal dividers (within a card): 1px solid `var(--border)` is OK

## Progress bars

- Height: 4-6px
- Border-radius: full (999px)
- Track: `var(--border)` or lighter
- Fill: `var(--primary)` or `var(--success)`
- Animated fill on load (CSS transition)

## Icons

- Custom SVG, defined as `<symbol>` in a hidden SVG block
- Style: geometric, 2px stroke, `stroke-linecap: round`, `stroke-linejoin: round`
- Size: 16-20px typically
- Color: `currentColor` (inherits from parent)
- Reference: `<svg class="icon"><use href="#icon-name"></use></svg>`
- NEVER emoji or icon libraries (Font Awesome, etc.)

## Anti-AI-slop rules

1. Cards use `box-shadow` only, NEVER `border: 1px solid` for card edges
2. No gradient backgrounds anywhere. Flat colors only.
3. Typography hierarchy is intentional — follow the table above exactly
4. Color use is purposeful — follow the semantics table. No decorative color.
5. Sidebar: 240px width. Main content: left-aligned, max-width 880px. NOT centered.
6. Week cards: single-column timeline, NOT a uniform grid
7. Exercise cards: variable height based on content. No fixed card grids.
8. Hover: translateY(-2px) + shadow deepening. NOT scale or opacity changes.
9. Asymmetry where it makes sense — not everything centered
10. Whitespace is a design element. Generous padding. Don't cram elements.
11. Animations serve function (state change, attention). Never decorative.
12. No stock-photo energy. No generic hero sections. No identical card grids.

## Viewer layout (exercises and proofs)

Every exercise and proof generates a standalone `output/<id>.html`. Structure is always:

```
1. Header          — title, priority badge, meta (course, section ref)
2. Problem card    — exact problem statement as transcribed from the book
                     (border-left: 3px solid var(--secondary), amber accent)
3. Intuition card  — prose "why it works", border-left: 3px solid var(--primary)
4. Step cards      — one .card per key step, each with:
     - Numbered circle (indigo, 28px)
     - Step title (0.875rem/600)
     - Step hint in italic grey ("the trick here is...")
     - Math formula via KaTeX
     - SVG visual block (when the step has geometric meaning)
5. Callout         — the one insight or pitfall to remember
─────────────────────────────────────────────────────────────────
6. <hr class="section-divider">
7. Section label   — "Formellt bevis — som i boken" or "Lösning — som i boken"
8. Proof/solution box — theorem block (indigo tint) + full formal content
```

Rules:
- Problem card always first (right after header), intuition second, formal always last.
- The Problem card shows the problem statement exactly as in the book — it's the transcription safety net.
- The formal section must be verbatim from the source.
- Never skip the `<hr>` separator — it signals "below this line = source material".

### Problem card style

```css
.problem {
  border-left: 3px solid #F59E0B;
  background: rgba(245,158,11,0.04);
  font-size: 0.95rem;
  color: #374151;
}
.problem .prob-label {
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: #F59E0B;
  margin-bottom: 8px;
}
```

### CDN dependencies (always include, in this order)

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"
  onload="renderMathInElement(document.body, {
    delimiters: [
      {left: '$$', right: '$$', display: true},
      {left: '$', right: '$', display: false}
    ]
  })"></script>
```

### Section label style

```css
h2 {
  font-size: 0.68rem; font-weight: 700;
  letter-spacing: 0.1em; text-transform: uppercase;
  color: #9CA3AF; margin-bottom: 16px; margin-top: 48px;
}
```

### Step card structure

```html
<div class="card">
  <div class="step-grid">          <!-- grid: 28px 1fr, gap 16px -->
    <div class="step-num">1</div>  <!-- indigo circle, 28px -->
    <div>
      <div class="step-title">Title</div>
      <div class="step-hint">"The trick..."</div>
      <div class="math-line">$$...$$</div>
      <div class="visual-block">   <!-- optional, only when visual helps -->
        <div class="visual-label">Visualisering — topic</div>
        <!-- SVG here -->
        <div class="visual-caption">Prose explanation of the visual.</div>
      </div>
    </div>
  </div>
</div>
```

---

## SVG illustration spec

SVG visuals appear inside `.visual-block` (background `#F9FAFB`, radius 10px, padding 20px).

### Dimensions

- **viewBox**: `0 0 560 200` (default) or `0 0 560 210` if labels below the axis need more room
- **width**: `100%` (fluid), `display: block`
- No fixed pixel sizes on the `<svg>` element itself

### Color palette (SVG only)

| Role | Value | Usage |
|------|-------|-------|
| Primary fill | `rgba(79,70,229,0.12)` | Main area (e.g. F(x)) |
| Focus fill | `rgba(245,158,11,0.25)` | Highlighted region (e.g. thin strip) |
| Key point | `rgba(13,148,136,0.18)` | The special value (e.g. ξ) |
| Curve stroke | `#4F46E5` stroke-width 2 | The function curve |
| Axis stroke | `#9CA3AF` stroke-width 1.5 | x-axis, y-axis |
| Grid / dashes | `#E5E7EB` stroke-width 1 | Reference lines |
| Dashed guide | `#0D9488` stroke-width 1, dasharray 4,3 | ξ line, rectangle outline |

### Text in SVG

- Axis labels and math symbols: `font-family="JetBrains Mono, monospace"` size 12-13
- Prose area labels: `font-family="Inter, sans-serif"` size 11-12
- Always set `text-anchor` explicitly (start / middle / end)

### Curve paths

Smooth cubic bezier path (`C` commands). Example for a convex function:

```svg
<path d="M80,130 C120,110 170,80 240,65 C310,50 370,55 430,70 C470,80 490,95 510,110"
      stroke="#4F46E5" stroke-width="2" stroke-linecap="round" fill="none"/>
```

### Filled regions

Always close a path down to the x-axis at `y=165` (or whatever the axis y is):

```svg
<path d="M100,165 L100,115 C... L370,165 Z" fill="rgba(79,70,229,0.12)" stroke="none"/>
```

### Axes

```svg
<line x1="60" y1="165" x2="525" y2="165" stroke="#9CA3AF" stroke-width="1.5"/>
<line x1="60" y1="20"  x2="60"  y2="170" stroke="#9CA3AF" stroke-width="1.5"/>
<polygon points="525,162 525,168 533,165" fill="#9CA3AF"/>
<polygon points="57,20 63,20 60,13"       fill="#9CA3AF"/>
```

### Tick marks and labels

```svg
<line x1="X" y1="162" x2="X" y2="168" stroke="#6B7280" stroke-width="1.5"/>
<text x="X" y="180" font-size="13" font-family="JetBrains Mono,monospace"
      fill="#6B7280" text-anchor="middle">label</text>
```

### When to add an SVG visual

Add one for any step where you can show:
- A region of area being split, added, or compared
- A geometric construction (rectangle, strip, tangent line)
- A limiting process (strip shrinking, point converging)
- A before/after comparison

Don't add a visual for purely algebraic manipulation steps.

---

## Widget template pattern

Each widget is a Python function in `generator/build.py` that returns an HTML string:

```python
def render_widget_name(course, exercises=None):
    """One-line description."""
    html = '<section class="widget widget-name">'
    html += '<h2 class="widget-title"><svg class="icon"><use href="#icon-name"></use></svg> Title</h2>'
    # ... widget content ...
    html += '</section>'
    return html
```

Universal widgets (always rendered): countdowns, week-cards, exercise-library, progress.
Custom widgets (opt-in via config `widgets` list): proof-tracker, and future additions.
