---
name: Subdar
description: Find every subscription you forgot. The real app, large, does the persuading.
colors:
  brand: "#3245cf"
  brand-hover: "#2636b0"
  brand-ink: "#f6f7ff"
  brand-ink-2: "#d5daff"
  brand-soft: "#eceffe"
  link: "#3245cf"
  bg: "#fbfbfd"
  band: "#f2f3f7"
  surface: "#ffffff"
  ink: "#0b0d12"
  ink-2: "#4a4f5c"
  ink-3: "#636978"
  line: "#e3e5ec"
  device: "#0e0f12"
  bg-dark: "#0b0d12"
  band-dark: "#12151c"
  surface-dark: "#171b24"
  ink-dark: "#f2f4f8"
  ink-2-dark: "#b6bcc8"
  ink-3-dark: "#959cab"
  line-dark: "#272c38"
  brand-soft-dark: "#171c38"
  link-dark: "#a8b3ff"
  device-dark: "#2a2e38"
typography:
  display:
    fontFamily: "Urbanist, system-ui, sans-serif"
    fontSize: "clamp(2.6rem, 6vw, 4.6rem)"
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: "-0.03em"
  headline:
    fontFamily: "Urbanist, system-ui, sans-serif"
    fontSize: "clamp(2rem, 4vw, 3.2rem)"
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: "-0.03em"
  display-read:
    fontFamily: "Urbanist, system-ui, sans-serif"
    fontSize: "clamp(2.2rem, 4.8vw, 3.3rem)"
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: "-0.03em"
  headline-read:
    fontFamily: "Urbanist, system-ui, sans-serif"
    fontSize: "1.6rem"
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: "-0.03em"
  title:
    fontFamily: "Urbanist, system-ui, sans-serif"
    fontSize: "1.25rem"
    fontWeight: 800
    lineHeight: 1.2
    letterSpacing: "-0.015em"
  lead:
    fontFamily: "Manrope, system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "clamp(1.1rem, 1.6vw, 1.3rem)"
    fontWeight: 400
    lineHeight: 1.65
  body:
    fontFamily: "Manrope, system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: 1.65
  label:
    fontFamily: "Manrope, system-ui, -apple-system, Segoe UI, Roboto, sans-serif"
    fontSize: "0.92rem"
    fontWeight: 600
    lineHeight: 1.65
rounded:
  mark: "8px"
  card: "20px"
  stage: "32px"
  device: "46px"
  pill: "999px"
spacing:
  col-gap: "2.5rem"
  gutter: "clamp(20px, 4vw, 40px)"
  section: "clamp(5rem, 10vw, 8rem)"
  container: "76rem"
  measure-doc: "42rem"
components:
  button-primary:
    backgroundColor: "{colors.brand}"
    textColor: "{colors.brand-ink}"
    rounded: "{rounded.pill}"
    padding: "0.85rem 1.5rem"
  button-primary-hover:
    backgroundColor: "{colors.brand-hover}"
    textColor: "{colors.brand-ink}"
  button-primary-sm:
    backgroundColor: "{colors.brand}"
    textColor: "{colors.brand-ink}"
    rounded: "{rounded.pill}"
    padding: "0.55rem 1.1rem"
  feature-tile:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.stage}"
  hero-stage:
    backgroundColor: "{colors.brand-soft}"
    rounded: "{rounded.stage}"
  plan-card:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.stage}"
    padding: "2.25rem"
  plan-card-pro:
    backgroundColor: "{colors.brand}"
    textColor: "{colors.brand-ink}"
    rounded: "{rounded.stage}"
    padding: "2.25rem"
  guide-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    padding: "1.6rem 1.75rem"
  answer-box:
    backgroundColor: "{colors.brand-soft}"
    rounded: "{rounded.card}"
    padding: "1.3rem 1.5rem"
  cta-inline:
    backgroundColor: "{colors.band}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    padding: "1.6rem 1.75rem"
---

# Design System: Subdar

## Overview

**Creative North Star: "The Product Is the Picture"**

Subdar's site is the category standard for a consumer finance app, executed at the craft level of Copilot Money, Revolut and Apple product pages. The real app screens, shown large in the same phone frame as the Play Store screenshots, do the persuading; everything around them is quiet near-white paper, grey bands, and dark ink. One brand indigo carries every action and appears as a full-bleed block exactly once on the home page.

Density is low and generous: centred hero, alternating text-and-screen feature rows, wide section padding, a narrow reading column for guides, support and privacy. Type is a tight, heavy geometric display (Urbanist 800) over a calm humanist body (Manrope). The system follows the operating system's light or dark scheme with a full token override; nothing else changes between schemes.

The user rejected two earlier worlds (including the wall-planner) for not looking professional or modern. Decoration that stands in for the product is out: no planner motifs, mascots, gradient blobs or icon-tile grids.

**Key Characteristics:**
- Real app screens in the Play Store screenshot frame (metal rim, black bezel, centred camera, side keys): full phones in feature tiles, cut by the stage bottom in the hero.
- One indigo, used for actions and one brand block; everything else is neutral.
- Heavy, tight Urbanist headlines; Manrope body at 17px / 1.65.
- Pill buttons, 20px cards, 32px stages, soft diffuse shadows.
- Automatic dark scheme through token overrides only.

## Colors

A neutral near-white and ink system with a single saturated indigo.

### Primary
- **Statement Indigo** (brand): primary pill buttons, links, focus rings, selection, step counters, check icons, the privacy brand block and the Pro plan card. Unchanged in dark mode.
- **Pressed Indigo** (brand-hover): hover state of primary buttons and links.
- **Indigo Paper** (brand-ink): text on indigo surfaces.
- **Indigo Mist** (brand-ink-2): secondary text and hairlines on indigo surfaces (privacy pillars, Pro plan icons).
- **Indigo Wash** (brand-soft): the hero stage behind the phones and the answer box on guide pages. Deepens to a navy wash in dark mode (brand-soft-dark).

### Neutral
- **Near-White Page** (bg): page background and sticky header.
- **Apple-Grey Band** (band): alternating `.tint` sections, guide summary and inline call-to-action panels.
- **Card White** (surface): feature tiles, plan cards, guide cards. Inside a tinted band, tiles drop to the page colour instead.
- **Ink** (ink): headings and primary text.
- **Slate** (ink-2): leads, body support text, nav links, FAQ answers.
- **Muted Slate** (ink-3): meta lines, breadcrumbs, fine print, plan notes.
- **Hairline** (line): header and footer rules, FAQ dividers, card borders, table rules.
- **Bezel Black** (device): device frame. Lifts to a graphite (device-dark) in dark mode so the bezel still reads against the dark page.

Dark mode (`prefers-color-scheme: dark`) swaps every neutral, brand-soft, link and device to its `-dark` token; links move to a light periwinkle (link-dark) for contrast. Brand indigo and its ink pair stay fixed.

### Named Rules
**The One Indigo Rule.** Indigo is the only chromatic colour on the site. It marks actions, and it floods a full section once per page at most (the privacy block). There is no secondary or tertiary accent.

**The Token-Only Dark Rule.** Dark mode is achieved entirely by overriding custom properties on `:root`. Components never carry their own dark-mode styles.

## Typography

**Display Font:** Urbanist (self-hosted variable, with system-ui fallback)
**Body Font:** Manrope (self-hosted variable, with system-ui, -apple-system, Segoe UI, Roboto fallback)

**Character:** A heavy, tightly tracked geometric display for confident short headlines over a warm, open humanist body that reads easily at length.

### Hierarchy
- **Display** (800, clamp 2.6–4.6rem, 1.05, -0.03em): the home h1 only, balanced to two lines, max 22ch. Read pages scale h1 down to clamp(2.2rem, 4.8vw, 3.3rem).
- **Headline** (800, clamp 2–3.2rem, 1.05, -0.03em): section and feature h2s. Inside read pages h2 drops to 1.6rem.
- **Title** (800, 1.25rem, 1.2, -0.015em): h3, fact and pillar labels, guide card titles. Plan names use 1.6rem.
- **Lead** (400, clamp 1.1–1.3rem): one-sentence intros under heroes and section heads, in Slate.
- **Body** (400, 17px, 1.65): all running text; FAQ answers capped at 62ch, read pages at 42rem.
- **Label** (600, 0.92rem): nav links, status line, meta, breadcrumbs, footer. Buttons are Manrope 700 at 1rem.

### Named Rules
**The Heavy Head Rule.** Every heading is Urbanist 800 with negative tracking and `text-wrap: balance`. There is no light or italic display style.

**The No Kicker Rule.** Headings stand alone. No eyebrow or uppercase label sits above them.

## Layout

A centred 76rem container with a fluid gutter (clamp 20–40px). Sections breathe with clamp(5rem, 10vw, 8rem) vertical padding and alternate between the page colour and the grey band.

- **Hero:** centred headline, lead and actions over a 32px-radius indigo-wash stage holding three phones: the front phone centred and raised, two side phones offset lower; the stage clips them at its bottom edge.
- **Facts row:** three columns divided by hairlines, collapsing to one column under 760px.
- **Feature rows:** two equal columns (text beside one screen tile), gap 1.6 × col-gap, alternating sides with `.flip`; stack under 860px.
- **Brand block:** full-width indigo section with a four-column pillar grid under an indigo-mist rule (2 columns under 900px, 1 under 520px).
- **Plans:** two cards, max 60rem; **Guides:** two-column card grid; **FAQ:** sticky heading column beside a 1.6fr question column.
- **Read pages:** single 42rem column with breadcrumbs, meta line, summary panel, answer box, numbered steps and an inline CTA panel at the end.

Breakpoints are component-local (520, 680, 760, 820, 860, 900px). Under 680px the hero stage hides the side phones; under 820px secondary nav links hide.

## Elevation & Depth

A mostly flat system with two soft, diffuse shadows. Depth comes first from tonal layering (page, band, surface) and from the device frames themselves.

### Shadow Vocabulary
- **Tile lift** (`box-shadow: 0 1px 2px rgba(11,13,18,.06), 0 4px 12px rgba(11,13,18,.05)`): feature tiles resting on the page.
- **Device float** (`filter: drop-shadow(var(--shadow-device))`, deeper `--shadow-front-drop` on the hero's front phone): follows the phone's real outline; device frames only.

Both shadows deepen to pure-black alphas in dark mode.

### Named Rules
**The Shadows Are for Hardware Rule.** The large shadow belongs to device frames; cards and panels use a hairline border or a tonal step instead.

## Shapes

Generous, friendly curvature throughout, stepped by role: 8px for the brand mark, 20px for cards and panels, 32px for stages, tiles and plan cards, and full pills for buttons; device corners come from the store frame itself. Numbered steps use circles. Focus rings follow the element's own radius.

## Components

### Buttons
Quiet, confident pills.
- **Shape:** fully rounded pill (999px).
- **Primary:** Statement Indigo with Indigo Paper text, Manrope 700 1rem, padding 0.85rem 1.5rem; small variant 0.55rem 1.1rem at 0.92rem (header action).
- **Hover / Active:** background shifts to Pressed Indigo over 0.2s ease; press scales to 0.98.
- **Focus:** 2.5px indigo outline, 3px offset (global).
- **Status line:** beside the primary action, a Slate 600 0.92rem line with a small inline icon ("Coming soon to Google Play").

### Device Frame (signature)
The real app screen (1080x2340, rendered by the app's store-shots test with a drawn 9:41 status bar) framed by `status_bar()` and `phone()` in `subscription-tracker/tool/store/frame_shots.py` (metal rim lighter at the top, black glass bezel, 104px corners, centred punch-hole camera, power and volume keys on the right), the same frame as the Play Store screenshots, exported as transparent WebP at 600 and 900px wide. A drop-shadow follows the phone outline. No fake browser chrome. In the hero the stage clips the phones' bottoms; in feature tiles the whole phone shows.

### Feature Tile
Card White, 32px radius, padded (2 to 3rem), Tile lift shadow, holding one whole centred phone (240 to 300px wide). Inside a tinted band the tile takes the page colour.

### Cards / Containers
- **Plan card:** Card White, 1px hairline border, 32px radius, 2.25rem padding. The Pro card keeps the white surface with a 2px border and check icons in the link colour (indigo in light, periwinkle in dark).
- **Guide card:** Card White, 1px hairline, 20px radius, padding 1.6rem 1.75rem; border turns indigo on hover (0.2s).
- **Answer box:** Indigo Wash panel, 20px radius. **Summary / inline CTA:** grey-band panels, 20px radius.

### Check List
Rows of Ink 600 text led by a 1.3rem stroked check icon in indigo (stroke 2.4, round caps).

### Navigation
Sticky header on the page colour with a hairline bottom rule, 4rem tall. Wordmark left (30px icon at 8px radius, Urbanist 800 1.3rem); links right in Slate 600 0.92rem, turning Ink on hover and for the current page; one small primary pill at the end. Footer: wordmark and tagline over a two-column link grid in Slate, fine print in Muted Slate.

### FAQ Disclosure
Native details/summary separated by hairlines; question in Manrope 700 1.1rem; a drawn plus that becomes a minus when open; question turns indigo on hover.

### Numbered Steps
Read-page ordered lists with a 2rem indigo circle counter in Urbanist 800 at the left of each step.

## Do's and Don'ts

### Do:
- **Do** let a real app screen in a plain dark device frame carry every product claim, cut by the bottom of its stage or tile.
- **Do** use Statement Indigo for actions and at most one full-bleed brand block per page.
- **Do** set headings in Urbanist 800 with -0.03em tracking (-0.015em at title size) and balanced wrapping.
- **Do** route every colour through the `:root` custom properties so the dark scheme follows automatically.
- **Do** use pill buttons, 20px cards and 32px stages; reserve the large shadow for device frames.

### Don't:
- **Don't** add decoration that stands in for the product: no planner motifs, mascots, gradient blobs or icon-tile grids.
- **Don't** draw fake browser or OS chrome around app screens.
- **Don't** introduce a second accent colour.
- **Don't** put eyebrow or kicker labels above headings.
- **Don't** load third-party fonts, scripts or analytics; fonts are self-hosted.
