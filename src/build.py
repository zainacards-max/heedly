"""Build the static Heedly site into ../docs (served by GitHub Pages).

Usage: python3 src/build.py
SITE_URL is the public address; change it here if a custom domain is added later.
"""
import html
import json
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(__file__))
from content import (HOME, HOME_META, GENERATOR, GEN_META, CONTACT, CONTACT_META,
                     GUIDES_INDEX, GUIDES_META, GUIDES, HREFLANG_GROUPS, P65_META, P65_TOOL,
                     GUIDE_DATES, PARTNERS, PARTNERS_META, HOME_FAQ)

SITE_URL = "https://zainacards-max.github.io/heedly/"
APP_URL = "https://apps.shopify.com/heedly-product-warnings"
SUPPORT_EMAIL = "heedly.support@gmail.com"
PRIVACY_URL = "https://heedly-ipg8.onrender.com/privacy"
UPDATED = "2026-12-24"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs")

# page path (relative to site root, "" = home) -> output file
PAGES = []


def campaign(page):
    """utm_campaign value for a page: home, guides, guide-<slug>, <tool-slug>."""
    if not page:
        return "home"
    parts = page.strip("/").split("/")
    return "guide-" + parts[1] if parts[0] == "guides" and len(parts) > 1 else parts[0]


def tag_app_links(fragment, page, placement):
    """Add UTM parameters to every link to the App Store listing, so Google
    Analytics on the listing can tell which page and which button sent the visit."""
    url = "%s?utm_source=heedly-site&amp;utm_medium=referral&amp;utm_campaign=%s&amp;utm_content=%s" % (
        APP_URL, campaign(page), placement)
    return fragment.replace('href="%s"' % APP_URL, 'href="%s" data-app-link="%s"' % (url, placement))


def json_ld(data):
    return '\n<script type="application/ld+json">%s</script>' % json.dumps(data, ensure_ascii=False)


ORG = {"@type": "Organization", "name": "Heedly", "url": SITE_URL}


def rel(from_path, to_path):
    """Relative URL from one page directory to another site path."""
    depth = from_path.count("/") if from_path else 0
    prefix = "../" * depth if depth else "./"
    return prefix + to_path


def rewrite_links(body, page):
    def target(old):
        if old.startswith("/#"):
            return rel(page, "") + old[1:]
        if old == "/":
            return rel(page, "")
        m = re.match(r"^/blogs/shopify-guides/([a-z0-9-]+)$", old)
        if m:
            return rel(page, "guides/" + m.group(1) + "/")
        if old == "/blogs/shopify-guides":
            return rel(page, "guides/")
        if old == "/pages/product-warning-generator":
            return rel(page, "product-warning-generator/")
        if old == "/pages/prop-65-warning-generator":
            return rel(page, "prop-65-warning-generator/")
        if old == "/pages/contact":
            return rel(page, "contact/")
        if old == "/pages/partners":
            return rel(page, "partners/")
        return old

    body = re.sub(r'href="(/[^"]*)"', lambda m: 'href="%s"' % target(m.group(1)), body)
    body = body.replace("APP_URL", APP_URL).replace("SUPPORT_EMAIL", SUPPORT_EMAIL)
    return body


def nav(page):
    r = lambda p: rel(page, p)
    return f"""<nav class="sv-region sv-nav" aria-label="Heedly"> <div class="sv-wrap"> <a class="sv-brand" href="{r('')}"><span class="sv-brand-mark" aria-hidden="true">H</span>Heedly</a> <div class="sv-nav-links"><a class="sv-desktop-nav" href="{r('product-warning-generator/')}">Free tool</a><a class="sv-desktop-nav" href="{r('guides/')}">Guides</a> <a class="sv-desktop-nav" href="{r('')}#heedly-demo">Try the demo</a> <a class="sv-desktop-nav" href="{r('')}#heedly-pricing">Pricing</a> <a class="sv-desktop-nav" href="{r('contact/')}">Contact</a> <a class="sv-btn" href="{APP_URL}">Install Heedly <span aria-hidden="true">↗</span></a> </div> </div> </nav>"""


def footer(page):
    r = lambda p: rel(page, p)
    return f"""<footer class="sv-region sv-footer"> <div class="sv-wrap"><div><a class="sv-brand" href="{r('')}"><span class="sv-brand-mark" aria-hidden="true">H</span>Heedly</a><p>Shopify merchant tools. Heedly: Product Warnings is developed by zaris.</p></div> <div class="sv-footer-links"><a href="{r('product-warning-generator/')}">Free warning generator</a><a href="{r('guides/')}">Merchant guides</a><a href="{r('partners/')}">For agencies</a><a href="{r('contact/')}">Contact</a><a href="{APP_URL}">Shopify App Store ↗</a><a href="{PRIVACY_URL}">Privacy policy</a><a href="#" data-consent-reopen>Cookie settings</a></div> </div> </footer>"""


def page_html(page, lang, title, description, main, scripts=(), alternates=None, ld=()):
    r = lambda p: rel(page, p)
    canonical = SITE_URL + page
    alt = ""
    if alternates:
        for code, path in alternates.items():
            alt += f'\n<link rel="alternate" hreflang="{code}" href="{SITE_URL + path}">'
        alt += f'\n<link rel="alternate" hreflang="x-default" href="{SITE_URL + alternates["en"]}">'
    js = "".join(f'\n<script src="{r("assets/" + s)}" defer></script>' for s in ("consent.js",) + tuple(scripts))
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{canonical}">{alt}
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="Heedly">
<meta property="og:image" content="{SITE_URL}assets/social-preview.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="A product notice with a required confirmation checkbox, shown by Heedly on a Shopify product page">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r('assets/favicon.svg')}" type="image/svg+xml">
<link rel="stylesheet" href="{r('assets/site.css')}">{js}{"".join(json_ld(d) for d in ld)}
</head>
<body>
<a class="sv-skip" href="#main">Skip to content</a>
{tag_app_links(nav(page), page, "nav")}
<main id="main">
{tag_app_links(rewrite_links(main, page), page, "cta")}
</main>
{tag_app_links(footer(page), page, "footer")}
</body>
</html>
"""


def write(page, content):
    path = os.path.join(OUT, page, "index.html") if page else os.path.join(OUT, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    PAGES.append(page)


def guide_date(slug):
    return GUIDE_DATES.get(slug, "2026-12-19")


def related(slug):
    """Three other English guides, for internal linking."""
    english = [s for s, g in GUIDES.items() if g[0] == "en" and s != slug]
    start = (list(GUIDES).index(slug) * 2) % len(english)
    picks = [english[(start + i) % len(english)] for i in range(3)]
    items = "".join('<li><a href="/blogs/shopify-guides/%s">%s</a></li>' % (s, html.escape(GUIDES[s][3])) for s in picks)
    return '<h2>Related guides</h2><ul>%s</ul>' % items


def guide_main(page, lang, h1, back, body, slug):
    extra = related(slug) if lang == "en" else ""
    return f"""<article class="sv-region sv-block" lang="{lang}"><div class="sv-wrap"><div class="sv-guide-reading"> <a class="sv-back-link" href="/blogs/shopify-guides">{back}</a> <h1>{html.escape(h1)}</h1> <p class="sv-guide-date">{guide_date(slug)} · Heedly</p> <div class="sv-guide-content">{body}{extra}</div> </div></div></article>"""


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "assets"))
    for name in os.listdir(os.path.join(ROOT, "assets")):
        shutil.copy(os.path.join(ROOT, "assets", name), os.path.join(OUT, "assets", name))

    home_ld = [
        {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Heedly: Product Warnings",
         "applicationCategory": "BusinessApplication", "operatingSystem": "Shopify", "url": SITE_URL,
         "description": HOME_META["description"], "publisher": ORG,
         "offers": [
             {"@type": "Offer", "name": "Free", "price": "0", "priceCurrency": "USD"},
             {"@type": "Offer", "name": "Pro", "price": "4.99", "priceCurrency": "USD"}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in HOME_FAQ]},
    ]
    write("", page_html("", "en", HOME_META["title"], HOME_META["description"], HOME, ["demo.js"], ld=home_ld))
    write("partners/", page_html("partners/", "en", PARTNERS_META["title"], PARTNERS_META["description"], PARTNERS))
    write("product-warning-generator/", page_html("product-warning-generator/", "en", GEN_META["title"],
          GEN_META["description"], GENERATOR, ["generator.js"]))
    write("prop-65-warning-generator/", page_html("prop-65-warning-generator/", "en", P65_META["title"],
          P65_META["description"], P65_TOOL, ["prop65.js"]))
    write("contact/", page_html("contact/", "en", CONTACT_META["title"], CONTACT_META["description"], CONTACT))
    write("guides/", page_html("guides/", "en", GUIDES_META["title"], GUIDES_META["description"], GUIDES_INDEX))

    groups = {}
    for g in HREFLANG_GROUPS:
        paths = {code: "guides/%s/" % s for code, s in g.items()}
        groups.update({s: paths for s in g.values()})
    for slug, (lang, title, desc, h1, back, body) in GUIDES.items():
        page = "guides/%s/" % slug
        alternates = groups.get(slug)
        article = {"@context": "https://schema.org", "@type": "Article", "headline": h1, "description": desc,
                   "inLanguage": lang, "datePublished": guide_date(slug), "dateModified": guide_date(slug),
                   "mainEntityOfPage": SITE_URL + page, "author": ORG, "publisher": ORG}
        crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Heedly", "item": SITE_URL},
            {"@type": "ListItem", "position": 2, "name": "Guides", "item": SITE_URL + "guides/"},
            {"@type": "ListItem", "position": 3, "name": h1, "item": SITE_URL + page}]}
        write(page, page_html(page, lang, title, desc, guide_main(page, lang, h1, back, body, slug),
                              alternates=alternates, ld=[article, crumbs]))

    # 404 page: GitHub Pages serves it from the site root for any depth, so use absolute links.
    notfound = page_html("", "en", "Page not found – Heedly", "This page does not exist.",
                         '<section class="sv-region sv-block"><div class="sv-wrap"><div class="sv-heading"><h1>Page not found</h1><p>This page does not exist or has moved.</p><div class="sv-actions"><a class="sv-btn" href="/">Go to the home page</a></div></div></div></section>')
    notfound = notfound.replace('href="./', 'href="/heedly/').replace('src="./', 'src="/heedly/').replace('href="/"', 'href="/heedly/"')
    with open(os.path.join(OUT, "404.html"), "w", encoding="utf-8") as f:
        f.write(notfound.replace('<link rel="canonical" href="%s">' % SITE_URL, '<meta name="robots" content="noindex">'))

    def lastmod(p):
        parts = p.strip("/").split("/")
        return guide_date(parts[1]) if parts[0] == "guides" and len(parts) > 1 else UPDATED
    urls = "".join(f"<url><loc>{SITE_URL + p}</loc><lastmod>{lastmod(p)}</lastmod></url>\n" for p in PAGES)
    # Plain-text summary for AI assistants and other text readers (llmstxt.org convention).
    lines = ["# Heedly: Product Warnings", "",
             "> Shopify app that shows targeted product notices on product pages. "
             "The Pro plan can require customers to confirm a notice before checkout, and repeats it on the cart page and in the cart drawer. "
             "Shopify checkout validation enforces it, including with Buy it now, and the accepted text and time are saved with the order. Free plan: "
             "informational notices. Pro: $4.99/month. Heedly does not guarantee legal compliance.", "",
             "## Main pages", "- [Home](%s)" % SITE_URL, "- [Shopify App Store listing](%s)" % APP_URL,
             "- [Free product warning generator](%sproduct-warning-generator/)" % SITE_URL,
             "- [Free Prop 65 warning generator](%sprop-65-warning-generator/)" % SITE_URL,
             "- [For agencies and developers](%spartners/)" % SITE_URL, "", "## Guides"]
    lines += ["- [%s](%sguides/%s/)" % (g[3], SITE_URL, slug) for slug, g in GUIDES.items()]
    with open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    # GitHub Pages project sites cannot serve /robots.txt at the domain root; this file
    # documents the sitemap and is used if the site later moves to its own domain.
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n" % SITE_URL)
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    # Google Search Console ownership file. Keep it, or verification is lost.
    with open(os.path.join(OUT, "googled7cea4303e3d9c39.html"), "w", encoding="utf-8") as f:
        f.write("google-site-verification: googled7cea4303e3d9c39.html")
    print("built", len(PAGES), "pages")


if __name__ == "__main__":
    main()
