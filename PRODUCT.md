# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

(This repo is the marketing and support website for Subdar. The product itself is a native Android app in `../subscription-tracker`.)

## Stack

Static HTML and CSS served by GitHub Pages at https://subdar.app. No JavaScript, no web fonts or assets from other hosts, no analytics: the site keeps the app's privacy promise. JSON-LD blocks are allowed (data, not code).

## Users

Android users in the UK, US, Canada, Australia and India who suspect they pay for subscriptions they forgot, but will not give any app their bank login. They arrive from search or the Play Store, often worried about a charge they don't recognise, and want to know whether Subdar can find their subscriptions without connecting to their bank.

## Product Purpose

Subdar finds the subscriptions people forgot in a bank or card statement, then reminds them before every charge and before free trials end, and helps them cancel. Success: a user imports one statement session, sees every recurring charge they pay, and cancels or keeps each one knowingly.

## Positioning

Statement-based, on-device discovery. The user downloads a statement (PDF, CSV, OFX, PayPal activity export, or a photo) and Subdar reads it on the phone. No bank connection, no account, nothing uploaded during a scan. Bank-linked apps (open banking, Plaid-style aggregation) cannot truthfully claim this.

## Operating Context

- The user downloads statements from their bank's app or website; the import screen asks for the last 3 months, because one month can't prove a charge repeats.
- Results are suggestions ("Seen 3 times", "Monthly, on the 2nd"); the user ticks what to add.
- Plan prices are checked on each service's own pricing page for the US, UK, Canada, Australia and India.
- Pro is bought through Google Play (yearly or lifetime); RevenueCat handles purchases under an anonymous ID.

## Capabilities and Constraints

- Android only; no iPhone version.
- Not yet published on Google Play (as of 6 Dec 2026). The Play URL `https://play.google.com/store/apps/details?id=app.subdar` returns 404 until launch, so the site must not link to it as live.
- Free: unlimited tracking, reminders (up to 3 per item, free-trial and cancel-by reminders), the first statement scan, totals by category, cancel help and refund tracking, encrypted backup, light and dark themes.
- Pro: a statement scan every month with price-rise alerts, a check that cancellations stopped, cost per use with a keep/review/cancel verdict, deep insights, home-screen widget (not yet verified on a phone), attachments, CSV and .ics export.
- Copy rules (from the Play listing): "hundreds of services", never a count like 500+; no Pro prices (Play shows local prices); no "best" or "#1"; no competitor names; hedge "any bank" as "any bank that lets you download a statement"; never promise a Gmail scan.
- URLs `/privacy`, `/support` and `/support#delete-data` are registered in Play Console and must not change. Privacy policy text must not be edited for style.

## Brand Commitments

- Name: Subdar. Publisher: HV Pubudu. Contact: support@subdar.app.
- App icon `img/icon.png`. The app uses Urbanist (headings) and Manrope (body), both OFL, accent indigo #3245CF.
- Voice: plain, specific, calm. Short sentences, real numbers, no hype.
- Site look (user decision, 7 Dec 2026): professional and modern, sitting alongside Copilot Money, Revolut/Monzo and Apple product pages. Category standard at full craft: real app screens large in device frames, bold type, generous white space, one strong brand-colour block. The earlier generic-SaaS and wall-planner looks were both rejected.

## Evidence on Hand

- Store screenshots (phone frames, captions) in `../subscription-tracker/docs/release/store/*.png`, web copies in `img/`. The 6-insights screenshot is stale; don't use it.
- Feature graphic: `../subscription-tracker/docs/release/store/feature-graphic.png`.
- No testimonials, ratings, user counts or press exist. Do not invent any.

## Product Principles

1. Privacy is the mechanism, not a badge: every claim about data must match the privacy policy exactly.
2. Show the statement, not the promise: the product's proof is a real statement with its repeats found.
3. The user decides: Subdar suggests, the user ticks; it never cancels or changes amounts by itself.
4. Honest before launch: no fake proof, no dead store links, no prices.

## Accessibility & Inclusion

WCAG 2.2 AA: text contrast, visible focus, keyboard access to everything, reduced-motion respected, light and dark schemes.
