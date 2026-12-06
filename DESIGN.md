---
name: Subdar
description: A wall planner where every subscription is a pen circle on the same day each month.
colors:
  paper: "#ffffff"
  paper-night: "#14161a"
  paper-shade: "#f3f7fc"
  paper-shade-night: "#1a1e25"
  planner-grid: "#9cc3e6"
  planner-grid-night: "#34506d"
  planner-grid-soft: "#d6e6f5"
  planner-grid-soft-night: "#252f3c"
  ink: "#1d1f24"
  ink-night: "#eef0f3"
  ink-secondary: "#4b505b"
  ink-secondary-night: "#b9bfca"
  print-blue: "#4f7091"
  print-blue-night: "#8aa7c6"
  band-night: "#262b33"
  pen-red: "#d7263d"
  pen-red-night: "#ff6b7a"
  pen-green: "#13805a"
  pen-green-night: "#4cc38a"
  pen-blue: "#3245cf"
  pen-blue-night: "#9aa8ff"
  pen-amber: "#b35c00"
  pen-amber-night: "#f2a94a"
  sticky-yellow: "#ffe36e"
  sticky-yellow-night: "#e9d35d"
  sticky-ink: "#1d1f24"
typography:
  display:
    fontFamily: "Urbanist, system-ui, sans-serif"
    fontSize: "clamp(2.25rem, 5.6vw, 4.25rem)"
    fontWeight: 800
    lineHeight: 1.08
    letterSpacing: "-0.02em"
  headline:
    fontFamily: "Urbanist, system-ui, sans-serif"
    fontSize: "clamp(1.9rem, 3.6vw, 2.75rem)"
    fontWeight: 800
    lineHeight: 1.08
    letterSpacing: "-0.02em"
  headline-read:
    fontFamily: "Urbanist, system-ui, sans-serif"
    fontSize: "1.6rem"
    fontWeight: 800
    lineHeight: 1.08
    letterSpacing: "-0.02em"
  title:
    fontFamily: "Urbanist, system-ui, sans-serif"
    fontSize: "1.2rem"
    fontWeight: 800
    lineHeight: 1.08
    letterSpacing: "-0.01em"
  body:
    fontFamily: "Manrope, system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.65
    fontFeature: "tnum"
  label-band:
    fontFamily: "Urbanist, system-ui, sans-serif"
    fontSize: "1rem"
    fontWeight: 800
    lineHeight: 1
  label-print:
    fontFamily: "Manrope, system-ui, sans-serif"
    fontSize: "0.8rem"
    fontWeight: 700
    lineHeight: 1
    fontFeature: "tnum"
  small:
    fontFamily: "Manrope, system-ui, sans-serif"
    fontSize: "0.92rem"
    fontWeight: 600
    lineHeight: 1.4
  lead:
    fontFamily: "Manrope, system-ui, sans-serif"
    fontSize: "clamp(1.08rem, 1.6vw, 1.22rem)"
    fontWeight: 400
    lineHeight: 1.65
  lead-fixed:
    fontFamily: "Manrope, system-ui, sans-serif"
    fontSize: "1.08rem"
    fontWeight: 400
    lineHeight: 1.65
  display-read:
    fontFamily: "Urbanist, system-ui, sans-serif"
    fontSize: "clamp(2.2rem, 4.8vw, 3.3rem)"
    fontWeight: 800
    lineHeight: 1.08
  headline-note:
    fontFamily: "Urbanist, system-ui, sans-serif"
    fontSize: "clamp(1.7rem, 3.4vw, 2.3rem)"
    fontWeight: 800
    lineHeight: 1.08
  figure:
    fontFamily: "Urbanist, system-ui, sans-serif"
    fontSize: "1.9rem"
    fontWeight: 800
    lineHeight: 1
  wordmark:
    fontFamily: "Urbanist, system-ui, sans-serif"
    fontSize: "1.4rem"
    fontWeight: 800
    lineHeight: 1
rounded:
  none: "0px"
  button: "3px"
  app-icon: "8px"
spacing:
  gutter: "clamp(16px, 3vw, 32px)"
  container: "78rem"
  read-measure: "40rem"
  cell: "2.2rem"
  section: "clamp(3.5rem, 8vw, 6rem)"
  head-gap: "2.5rem"
components:
  button-ink:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    rounded: "{rounded.button}"
    padding: "0.9rem 1.4rem"
  button-ink-hover:
    backgroundColor: "{colors.pen-blue}"
    textColor: "{colors.paper}"
  button-line:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.button}"
    padding: "0.9rem 1.4rem"
  button-line-hover:
    textColor: "{colors.pen-blue}"
  month-band:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    typography: "{typography.label-band}"
    rounded: "{rounded.none}"
    width: "4.25rem"
  day-cell:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.print-blue}"
    typography: "{typography.label-print}"
    height: "3.7rem"
  day-cell-weekend:
    backgroundColor: "{colors.paper-shade}"
  sticky-note:
    backgroundColor: "{colors.sticky-yellow}"
    textColor: "{colors.sticky-ink}"
    rounded: "{rounded.none}"
    padding: "2rem 2rem 1.8rem"
  table-head:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    padding: "0.85rem 1rem"
---

# Design System: Subdar

## Overview

**Creative North Star: "The Wall Planner"**

A subscription is a pen mark that lands on the same day every month. The whole site is one matte planner card: a printed cyan-blue day grid, ink-black headings and month bands, and hand-drawn pen circles that line up in columns so the repeat is visible before any copy explains it. Every section is another page of the same planner: ruled rows, printed tables, a lined notes page, and one yellow sticky note at the close.

Density is a printed object's density: square corners, 2px ink rules between sections, 1px blue grid lines inside them, tabular figures everywhere. Nothing floats, glows or gradients; depth exists only where a real object would lift off the paper (the sticky note). The dark scheme is the same planner read at night: charcoal card, dim blue grid, brighter inks. Light is the primary rendition.

The build replaced a rejected generic SaaS look; it refuses the category's centred headline, phone mock-up hero and feature-card rows.

**Key Characteristics:**
- Planner grid as structure: months as rows, days 1 to 31 as columns, 2.2rem cells.
- Four pen inks, one per subscription, fixed across the whole site.
- Ink-black rules (2px) frame; printed-blue lines (1px) divide.
- Square, printed forms; the only radius is a 3px button corner.
- One soft shadow, on the one sticky note.

## Colors

Matte paper, printed blue, black ink, and four pen colours that each mean one subscription. Every token has a `-night` sibling used under `prefers-color-scheme: dark`; the night set lifts the inks and dims the grid.

### Primary
- **Ink Black** (ink): headings, body text, 2px section rules, month bands, table heads, the filled button. The planner's printing ink.
- **Brand Pen Blue** (pen-blue): the app's indigo. It is both one subscription's pen (iCloud in the demo) and the single interactive accent: link underlines, hover colour, focus ring, `accent-color`.

### Secondary
- **Pen Red, Pen Green, Pen Amber** (pen-red, pen-green, pen-amber): the other three subscription inks for hand-drawn circles, key swatches and the red underline on a matched statement row.
- **Sticky Yellow** (sticky-yellow): the one sticky note and text selection. Text on it is always Sticky Ink.

### Neutral
- **Planner Paper** (paper): the card; page background.
- **Weekend Shade** (paper-shade): weekend cells, column heads, table group rows, inline call-to-action boxes, image placeholders.
- **Printed Grid Blue** (planner-grid): 1px cell lines and row dividers; scrollbar thumb.
- **Faint Grid** (planner-grid-soft): hatching on days a month lacks, ruled lines inside key, statement and step lists, the graph-paper close.
- **Secondary Ink** (ink-secondary): leads, descriptions, captions, footer.
- **Printed Label Blue** (print-blue): day numbers, breadcrumbs, dates, example captions, "no" marks in the pricing table.
- **Night Band** (band-night): replaces ink-filled bands (month bands, mini calendar month, pricing head) in the dark scheme, with Ink (night) text.

### Named Rules
**The One Pen Per Subscription Rule.** Red, green, blue and amber each belong to one subscription and keep it on every page. Never use a pen ink as decoration or as a second meaning.

**The Chroma Carries Meaning Rule.** Chromatic colour appears only as subscription ink, as blue for interaction, or as the yellow of the note. Structure is ink, paper and printed blue. (The direction contract said colour lives only in ink marks; the build also uses blue for links and focus, and that is the recorded rule.)

## Typography

**Display Font:** Urbanist (with system-ui, sans-serif)
**Body Font:** Manrope (with system-ui, -apple-system, Segoe UI, Roboto)

**Character:** Urbanist at weight 800 with tight tracking reads like a planner's printed headings; Manrope carries calm body copy with tabular figures so amounts and dates line up in columns. Both are self-hosted variable fonts, matching the app.

### Hierarchy
- **Display** (800, clamp(2.25rem, 5.6vw, 4.25rem), 1.08): home H1 only, held to 14ch. Read pages use a smaller clamp(2.2rem, 4.8vw, 3.3rem).
- **Headline** (800, clamp(1.9rem, 3.6vw, 2.75rem), 1.08): section H2s. On read pages H2 is 1.6rem with a 2px ink rule above.
- **Title** (800, 1.12 to 1.2rem): H3, FAQ summaries, guide list titles, key and reminder names.
- **Body** (400, 17px, 1.65): all prose; leads at 1.08 to 1.22rem in Secondary Ink, measure 34rem for section intros, 62 to 64ch for list and FAQ text.
- **Label, band** (Urbanist 800, 1rem, sentence case, untracked): month bands (Sep, Oct, Nov). Pricing group rows are Manrope 700 at 0.92rem in Printed Label Blue. No label anywhere uses tracked capitals.
- **Label, print** (Manrope 700, 0.8rem, Printed Label Blue); **Small** (0.92rem) for nav, captions, status lines and table text: day numbers, column heads, dates, captions.

### Named Rules
**The Tabular Figures Rule.** `font-variant-numeric: tabular-nums` is set on body; every price, date and day number aligns in columns.

**The Printed Caps Rule.** Uppercase tracked type is reserved for printed planner bands (month names, table group rows). It never sits above a heading as a label.

## Layout

One centred container (78rem max, gutter clamp(16px, 3vw, 32px)). Sections stack full-width, each opened by a 2px ink rule and padded clamp(3.5rem, 8vw, 6rem). Section heads are a two-column grid (heading left, explanation right, 1fr / 1.3fr, aligned to the bottom) that collapses to one column under 860px.

The hero splits H1 left and lead plus action right (1.25fr / 1fr), then runs the full-width year-planner strip: a 4.25rem sticky month column plus 31 day columns of at least 2.2rem, scrolling sideways inside a 2px ink frame. Under 640px the hero reorders to H1, lead, action, planner.

Lists are grids, not cards: three unequal-width step columns (1.25 / 0.85 / 1) inside one ink frame (one column under 900px), a horizontally scroll-snapping row of screenshot cells, ruled rows with icon / title / text columns. Read pages (guides, support, privacy) use a single 40rem column.

Breakpoints observed: 600, 640, 720, 760, 860, 900px.

## Elevation & Depth

Flat. Depth is conveyed by ink weight (2px ink frames versus 1px grid lines), by Weekend Shade fills, and by the planner grid itself. The single exception is the sticky note, which is a physical object on the page: rotated -1.4deg with a soft drop shadow.

### Shadow Vocabulary
- **Sticky lift** (`box-shadow: 0 14px 22px -12px rgba(20, 22, 26, .45), 0 2px 4px rgba(20, 22, 26, .12)`): the sticky note only.

### Named Rules
**The Paper Is Flat Rule.** Nothing printed on the planner casts a shadow. Only an object stuck onto it (the note) lifts.

## Shapes

Square and printed. Frames, tables, cells, the sticky note and callout boxes have no radius. Buttons take a barely softened 3px corner; the app icon keeps its own 8px. Hand-drawn pen circles are the one organic form: SVG strokes (2.6px, round caps and joins) each rotated a few degrees by a per-mark `--r` so no two look stamped. Days a month lacks are hatched with 135deg lines in Faint Grid. The top of every page carries a repeating wire-binding strip over a 2px ink line.

## Components

### Buttons
Printed and square-cornered.
- **Shape:** 3px corners, 2px ink border.
- **Ink (primary):** Ink Black fill, paper text, Manrope 800 1rem, padding 0.9rem 1.4rem.
- **Line (secondary):** transparent with ink border and text.
- **Hover / Focus:** both turn Brand Pen Blue (fill for Ink, border and text for Line). Focus is a 2.5px blue outline offset 3px, site-wide.
- **On the sticky note:** the Ink button inverts to Sticky Ink fill with yellow text.

### Navigation
Plain text links in Manrope 700 0.95rem, Secondary Ink, under a 2px underline that appears in Ink on hover and on the current page. Brand mark left (32px icon plus Urbanist 800 wordmark). Under 720px, secondary links hide.

### Year-Planner Strip (signature)
Month bands in Ink Black with Urbanist 800 in sentence case (Sep, Oct, Nov); day heads in Printed Label Blue on Weekend Shade; 3.7rem day cells divided by 1px Printed Grid Blue lines; weekends shaded, missing days hatched. Each charge is a hand-drawn circle in its subscription's pen. Hovering a key row fades every other subscription's circles to 18% and thickens the hovered one's strokes to 4 (CSS `:has`, no script). Under it: a key table (charge, day, amount, seen) with a pen swatch beside each charge, and a right-aligned monthly total in Urbanist 800 1.9rem. Facts sit in columns, never joined with middle dots.

### Ruled Rows
Privacy and feature lists: a 2px ink rule on top, 1px grid lines between rows, a pen-stroke tick in Ink, an H3, and Secondary Ink text in three columns (two under 760px). The guides list and FAQ use the same ruled language; FAQ toggles are a drawn plus that loses its vertical stroke when open, and the guides list ends each row with a masked arrow.

### Printed Table
The pricing comparison: 2px ink frame, Ink Black head row with Urbanist 800 text, sentence-case group rows in Manrope 700 on Weekend Shade, 1px grid dividers, tick marks in Ink and dashes in Printed Label Blue.

### Read-Page Boxes
Answer boxes and the privacy summary are 2px ink frames with no fill; the inline call-to-action adds Weekend Shade. Numbered steps sit in 2rem square ink-bordered counters.

### Sticky Note
Sticky Yellow, max 30rem, rotated -1.4deg, carrying the only shadow, set on a graph-paper section built from Faint Grid lines at the planner's 2.2rem cell size. One per site.

## Do's and Don'ts

### Do:
- **Do** frame and separate with 2px Ink Black rules and divide inside with 1px Printed Grid Blue lines.
- **Do** keep each subscription in its one pen colour everywhere it appears (Netflix red, Spotify green, iCloud blue, Gym amber in the demo).
- **Do** rotate each hand-drawn circle slightly with its own `--r` so the marks read as handwriting.
- **Do** set every number in tabular figures.
- **Do** give every colour token its `-night` counterpart; the dark scheme is the same planner, not a different theme.
- **Do** keep blue as the single interactive accent: link underline, hover, focus ring.

### Don't:
- **Don't** use a centred hero headline, a phone mock-up hero or rows of feature cards.
- **Don't** round frames, tables or boxes; only buttons (3px) and the app icon (8px) have corners.
- **Don't** add shadows to anything printed on the page; the sticky note is the only lifted object, and there is one.
- **Don't** animate the circles drawing on; captures, crawlers and background tabs froze it half-drawn, so they ship as static ink.
- **Don't** use a pen ink for decoration, status or emphasis unrelated to its subscription.
- **Don't** set any label in tracked capitals, month bands included; labels are the body face, a step smaller, sentence case.
