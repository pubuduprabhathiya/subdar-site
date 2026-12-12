"""Generate /guides/cancel/<service> pages from the Subdar app catalog.

Usage: python3 tools/cancel_guides.py [path/to/subscription-tracker/catalog]

Only services with a checked cancel link and at least 3 steps get a page. Header and footer are
copied from guides/index.html so the pages stay in step with the rest of the site.
Prints the page count; rewrites guides/cancel/ in full each run.
"""
import html, json, pathlib, re, shutil, sys
from urllib.parse import urlparse

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from typography import smart_html  # noqa: E402

SITE = pathlib.Path(__file__).resolve().parents[1]
CATALOG = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else SITE.parent / "subscription-tracker/catalog")
OUT = SITE / "guides/cancel"
BASE = "https://subdar.app"
DATE = "2026-12-06"
CATEGORIES = {
    "streaming": "TV and video streaming", "music": "Music and audio", "software": "Software and apps",
    "ai_tools": "AI tools", "gaming": "Gaming", "books": "Books and audiobooks", "cloud_storage": "Cloud storage",
    "news": "News and magazines", "fitness": "Fitness and health", "phone_internet": "Phone and internet",
    "other": "Food, shopping, dating and more",
}
APP_CATEGORIES = {"streaming", "music", "software", "ai_tools", "gaming", "books", "cloud_storage", "news"}

e = html.escape


def descriptor(patterns):
    """Turn the first statement pattern into plain text like NETFLIX, or None if it isn't simple."""
    p, depth = "", 0
    for ch in patterns[0]:  # keep only the first top-level alternative
        depth += (ch == "(") - (ch == ")")
        if ch == "|" and depth == 0:
            break
        p += ch
    p = p.replace("^", "").replace("$", "").replace("\\b", "")
    while True:  # innermost first: drop optional groups "( LTD)?", reduce "(AI|TECH)" to its first choice
        q = re.sub(r"\([^()]*\)\?", "", p)
        q = re.sub(r"\(([^()|]*)(?:\|[^()]*)?\)(?!\?)", r"\1", q)
        if q == p:
            break
        p = q
    p = p.replace(" ?\\+", "+").replace(" ?", " ").replace("\\+", "+").replace("\\.", ".").replace("\\", "")
    p = re.sub(r"\s+", " ", p).strip()
    if not p or re.search(r"[\\()\[\]{}|?*^$]", p) or len(p) < 3:
        return None
    return p


def short_url(u):
    return urlparse(u).netloc.removeprefix("www.")


def billed_via(s):
    return {p["billedVia"] for pl in s.get("plans", []) for p in pl.get("prices", [])}


def page(s, related, header, footer):
    name, slug = s["name"], s["id"].replace("_", "-")
    url = f"{BASE}/guides/cancel/{slug}"
    steps = s["cancelSteps"]
    n = len(steps)
    title = f"How to Cancel {name}: Steps and Official Link"
    if len(title) > 60:
        title = f"How to Cancel {name}"
    desc = f"Cancel {name} in {n} steps, with {name}'s official cancel page, refunds and how the charge shows on your bank statement."
    via = billed_via(s)
    desc_text = descriptor(s["statementPatterns"])

    graph = [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Subdar", "item": f"{BASE}/"},
            {"@type": "ListItem", "position": 2, "name": "Guides", "item": f"{BASE}/guides/"},
            {"@type": "ListItem", "position": 3, "name": "Cancel guides", "item": f"{BASE}/guides/cancel/"},
            {"@type": "ListItem", "position": 4, "name": f"Cancel {name}", "item": url}]},
        {"@type": "HowTo", "name": f"How to cancel {name}", "description": desc, "url": url,
         "step": [{"@type": "HowToStep", "position": i + 1, "text": t} for i, t in enumerate(steps)]},
        {"@type": "Article", "headline": f"How to cancel {name}", "description": desc, "url": url,
         "mainEntityOfPage": url, "datePublished": DATE, "dateModified": DATE, "inLanguage": "en",
         "image": f"{BASE}/img/og.jpg", "about": {"@type": "Thing", "name": name, "url": s["website"]},
         "author": {"@type": "Organization", "name": "Subdar", "url": f"{BASE}/"},
         "publisher": {"@type": "Organization", "name": "Subdar",
                       "logo": {"@type": "ImageObject", "url": f"{BASE}/img/icon.png"}}},
    ]
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1, ensure_ascii=False)

    body = [f'<p class="meta">Updated 6 December 2026 · {e(CATEGORIES[s["category"]])}</p>',
            '<div class="answer-box">',
            f'<p><strong>Short answer:</strong> it takes {n} steps, listed below. '
            f'{e(name)}\'s official cancel instructions are on <a href="{e(s["cancelUrl"])}" rel="nofollow">{e(short_url(s["cancelUrl"]))}</a>.</p>',
            '</div>',
            f'<h2>Steps to cancel {e(name)}</h2>',
            '<ol class="steps-doc">', *[f"<li>{e(t)}</li>" for t in steps], '</ol>']

    if via & {"google_play", "apple"} or s["category"] in APP_CATEGORIES:
        sold = []
        if "google_play" in via:
            sold.append("Google Play")
        if "apple" in via:
            sold.append("Apple's App Store")
        lead = f"{e(name)} also sells subscriptions through {' and '.join(sold)}. " if sold else ""
        body += ['<h2>Paid through Google Play or the App Store?</h2>',
                 f'<p>{lead}If you subscribed inside the {e(name)} app and the payment went through an app store, '
                 'the steps above won\'t show it. Cancel where you paid instead:</p>',
                 '<ul>',
                 '<li><strong>Google Play:</strong> Play Store › your profile picture › Payments &amp; subscriptions › Subscriptions. '
                 '<a href="/guides/cancel-google-play-subscription">Full steps</a>.</li>',
                 '<li><strong>App Store:</strong> iPhone Settings › your name › Subscriptions.</li>',
                 '</ul>']

    body.append(f'<h2>How {e(name)} shows on your bank statement</h2>')
    if desc_text:
        body.append(f'<p>Look for a charge containing <strong>{e(desc_text)}</strong>, often with a reference number after it. '
                    'If you pay through Google Play, Apple or PayPal, the charge carries their name instead, '
                    'such as GOOGLE *, APPLE.COM/BILL or PAYPAL *.</p>')
    else:
        body.append(f'<p>Look for a charge with {e(name)}\'s name in it. If you pay through Google Play, Apple or PayPal, '
                    'the charge carries their name instead, such as GOOGLE *, APPLE.COM/BILL or PAYPAL *.</p>')
    body.append('<p>Not sure what you\'re paying for? <a href="/guides/find-forgotten-subscriptions">Here\'s how to find '
                'every subscription in your statement</a>.</p>')

    body += ['<h2>After you cancel</h2>', '<ul>',
             '<li>Keep the confirmation email or a screenshot.</li>',
             '<li>Deleting the app doesn\'t cancel the subscription.</li>',
             '<li>Check your next statement to make sure the charge stopped.</li>']
    if s.get("refundUrl"):
        body.append(f'<li>Want money back? Use <a href="{e(s["refundUrl"])}" rel="nofollow">{e(name)}\'s refund or contact page</a>.</li>')
    body.append('</ul>')

    if related:
        body += [f'<h2>More cancel guides: {e(CATEGORIES[s["category"]])}</h2>', '<ul>',
                 *[f'<li><a href="/guides/cancel/{r["id"].replace("_", "-")}">How to cancel {e(r["name"])}</a></li>' for r in related],
                 '</ul>']

    labels, helps = [], 0
    # sources also holds price-check pages (pricing, App Store listings); only the cancel and refund hosts' pages say how to cancel.
    hosts = {urlparse(u).netloc for u in (s["cancelUrl"], s.get("refundUrl")) if u}
    helpish = re.compile(r"help|support|faq|cancel|knowledge", re.I)
    keep = [u for u in s["sources"] if urlparse(u).netloc in hosts or helpish.search(urlparse(u).netloc + urlparse(u).path)]
    for u in dict.fromkeys(keep[:4]):  # each link gets its own words (WCAG 2.4.4)
        if u == s["cancelUrl"]:
            labels.append((u, "cancel page"))
        elif u == s.get("refundUrl"):
            labels.append((u, "refund or contact page"))
        else:
            helps += 1
            labels.append((u, "help page" if helps == 1 else f"help page {helps}"))
    srcs = ", ".join(f'<a href="{e(u)}" rel="nofollow">{t}</a>' for u, t in labels)
    body.append(f'<p class="meta">Steps from Subdar\'s service catalog, checked against {e(name)}\'s own pages: {srcs}. '
                f'Something changed? <a href="mailto:support@subdar.app?subject={e(name)}%20cancel%20steps">Tell us</a>.</p>')
    body += ['<div class="cta-inline">', '<h2>Find the subscriptions you forgot</h2>',
             '<p>Subdar reads 3 months of statements on your phone, lists every charge that repeats, and reminds you before each one. '
             'No bank login, nothing uploaded. Coming soon to Google Play.</p>',
             '<p><a class="btn btn-primary" href="mailto:support@subdar.app?subject=Tell%20me%20when%20Subdar%20launches">Email me at launch</a></p>',
             '</div>']

    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#fbfbfd" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0b0d12" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/img/favicon-48.png" sizes="48x48" type="image/png">
<link rel="icon" href="/img/icon.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="stylesheet" href="/style.css">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Subdar">
<meta property="og:url" content="{url}">
<meta property="og:title" content="How to cancel {e(name)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{BASE}/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{header}
<main id="main" class="doc wrap">
<p class="crumbs"><a href="/">Subdar</a> › <a href="/guides/">Guides</a> › <a href="/guides/cancel/">Cancel guides</a> › {e(name)}</p>
<h1>How to cancel {e(name)}</h1>
{chr(10).join(body)}
</main>
{footer}
</body>
</html>
'''


def hub(services, header, footer):
    url = f"{BASE}/guides/cancel/"
    groups = []
    for cat, label in CATEGORIES.items():
        items = sorted((s for s in services if s["category"] == cat), key=lambda s: s["name"].lower())
        if items:
            links = "\n".join(f'<li><a href="/guides/cancel/{s["id"].replace("_", "-")}">{e(s["name"])}</a></li>' for s in items)
            groups.append(f'<h2 id="{cat}">{e(label)}</h2>\n<ul class="cancel-list">\n{links}\n</ul>')
    ld = json.dumps({"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Subdar", "item": f"{BASE}/"},
            {"@type": "ListItem", "position": 2, "name": "Guides", "item": f"{BASE}/guides/"},
            {"@type": "ListItem", "position": 3, "name": "Cancel guides", "item": url}]},
        {"@type": "CollectionPage", "name": "How to cancel any subscription", "url": url,
         "about": "Step-by-step cancel guides for subscriptions", "inLanguage": "en"}]}, indent=1)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>How to Cancel a Subscription: {len(services)} Step-by-Step Guides</title>
<meta name="description" content="Steps and official cancel links for {len(services)} subscriptions, from streaming and music to gyms, phone plans and AI tools.">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#fbfbfd" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0b0d12" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/img/favicon-48.png" sizes="48x48" type="image/png">
<link rel="icon" href="/img/icon.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="stylesheet" href="/style.css">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Subdar">
<meta property="og:url" content="{url}">
<meta property="og:title" content="How to cancel any subscription">
<meta property="og:image" content="{BASE}/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{header}
<main id="main" class="doc wrap">
<p class="crumbs"><a href="/">Subdar</a> › <a href="/guides/">Guides</a> › Cancel guides</p>
<h1>How to cancel a subscription</h1>
<p class="lead">Steps and the official cancel link for {len(services)} services, checked against each service's own help pages. Pick yours below.</p>
<p>Paid through an app store? Cancel there instead: see <a href="/guides/cancel-google-play-subscription">how to cancel a Google Play subscription</a>.</p>
{chr(10).join(groups)}
</main>
{footer}
</body>
</html>
'''


def _selfcheck():
    cases = {r"NETFLIX": "NETFLIX", r"\bHEYGEN\b": "HEYGEN", r"^DISCOVERY ?(\+|PLUS\b)": "DISCOVERY+",
             r"^OURA( ?RING| HEALTH| MEMBERSHIP)?( OY)?$": "OURA", r"^CANVA( PTY( LTD)?)?$": "CANVA",
             r"^(APL )?APPLE MUSIC": "APPLE MUSIC", r"^XBOX|^MICROSOFT": "XBOX"}
    for pat, want in cases.items():
        assert descriptor([pat]) == want, (pat, descriptor([pat]))


def main():
    _selfcheck()
    ref = (SITE / "guides/index.html").read_text()
    header = re.search(r'<header class="site-header">.*?</header>', ref, re.S).group(0)
    footer = re.search(r'<footer class="site-footer">.*?</footer>', ref, re.S).group(0)
    services = []
    for f in sorted((CATALOG / "services").glob("*.json")):
        s = json.loads(f.read_text())
        if s.get("cancelUrl") and len(s.get("cancelSteps") or []) >= 3:
            services.append(s)
    assert services, f"no services with cancel steps in {CATALOG}"
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    by_cat = {}
    for s in services:
        by_cat.setdefault(s["category"], []).append(s)
    for s in services:
        peers = [r for r in by_cat[s["category"]] if r["id"] != s["id"]]
        i = peers and services.index(s) % len(peers)
        related = (peers[i:] + peers[:i])[:4] if peers else []  # rotate so links spread across the category
        (OUT / f'{s["id"].replace("_", "-")}.html').write_text(smart_html(page(s, related, header, footer)))
    (OUT / "index.html").write_text(smart_html(hub(services, header, footer)))
    print(len(services), "cancel guides written to", OUT)
    return services


if __name__ == "__main__":
    main()
