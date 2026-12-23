"""Builds CostaRicaExpatLife.com into ../site as plain static HTML.

No JavaScript anywhere: every word is in the HTML that crawlers and AI answer engines
download. Run:  python3 build/build.py
"""

import hashlib
import tracking
import os
import html
import json
import re
import shutil
from datetime import date
from pathlib import Path

from titles import short_title
from config import (LANG, NAV, SECTIONS, SITE_LIVE, SITE_NAME, SITE_TAGLINE, SITE_URL, KIT_FORM_ID,
                    GUIDE_PATH, GUIDE_NAME, GUIDE_BUY_URL, GUIDE_PRICE, LAST_CHECKED_HUMAN)
from content import PAGES, CHECKLIST, GUIDE_HOOKS

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
STATIC = ROOT / "build" / "static"
CSS_VERSION = hashlib.md5((STATIC / "style.css").read_bytes()).hexdigest()[:8]
PAGE_BY_PATH = {p["path"]: p for p in PAGES}
from booking import STAY  # Booking.com (CJ) boxes
for _path, _html in STAY.items():
    if _path in PAGE_BY_PATH:
        PAGE_BY_PATH[_path]["body"] += _html


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def human_date(iso):
    d = date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%B %Y')}"


import hashlib, urllib.parse
LIC_URL = {"CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/", "CC BY 2.5": "https://creativecommons.org/licenses/by/2.5/",
    "CC BY 3.0": "https://creativecommons.org/licenses/by/3.0/", "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/",
    "CC BY-SA 2.0": "https://creativecommons.org/licenses/by-sa/2.0/", "CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0/",
    "CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/", "CC BY-SA 2.5 ca": "https://creativecommons.org/licenses/by-sa/2.5/ca/", "CC0": "https://creativecommons.org/publicdomain/zero/1.0/"}


def commons_thumb(title, width=1280):
    name = title.replace(" ", "_")
    h = hashlib.md5(name.encode("utf-8")).hexdigest()
    q = urllib.parse.quote(name)
    suffix = ".jpg" if name.lower().endswith((".tif", ".tiff")) else ""
    return f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{width}px-{q}{suffix}"


IMAGES = {}
for _line in open(os.path.join(os.path.dirname(__file__), "images.tsv"), encoding="utf-8"):
    _p = _line.rstrip("\n").split("\t")
    if len(_p) == 7:
        IMAGES[_p[0]] = {"title": _p[1], "license": _p[2], "artist": _p[3], "w": int(_p[4]), "h": int(_p[5]), "alt": _p[6],
                         "src": commons_thumb(_p[1], int(_p[4])), "card": commons_thumb(_p[1], 500), "big": commons_thumb(_p[1], 1920 if int(_p[4]) == 1280 else 960), "page": "https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(_p[1].replace(" ", "_"))}


def figure_html(img):
    lic = img["license"]
    lic_html = f'<a href="{LIC_URL[lic]}" rel="license noopener" target="_blank">{lic}</a>' if lic in LIC_URL else lic
    return (f'<figure class="hero-img"><img src="{img["src"]}" width="{img["w"]}" height="{img["h"]}" alt="{html.escape(img["alt"])}" '
            f'fetchpriority="high" decoding="async">'
            f'<figcaption>Photo: <a href="{img["page"]}" rel="noopener" target="_blank">{html.escape(img["artist"])}</a>, {lic_html}, via Wikimedia Commons</figcaption></figure>')


def sec_of(path):
    return path.strip("/").split("/")[0]


def card_img(path):
    i = IMAGES.get(path)
    return (f'<img src="{i["card"]}" width="500" height="{round(500 * i["h"] / i["w"])}" alt="" loading="lazy" decoding="async">') if i else ""


HERO_POS = {'/where-to-live/': '50% 4%', '/moving/': '50% 22%', '/getting-started/': '50% 45%', '/money/': '50% 60%'}  # keeps the subject in frame on wide screens


def photo_hero(path, kicker, h1, lead="", extra="", cls=""):
    i = IMAGES[path]
    lic = f'<a href="{LIC_URL[i["license"]]}" rel="license noopener" target="_blank">{i["license"]}</a>' if i["license"] in LIC_URL else i["license"]
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    return f"""
<section class="hero hero-photo {cls}">
  <img src="{i["src"]}" srcset="{i["src"]} 1280w, {i["big"]} 1920w" sizes="100vw" width="{i["w"]}" height="{i["h"]}" alt="{html.escape(i["alt"])}" style="object-position:{HERO_POS.get(path, '50% 50%')}" fetchpriority="high" decoding="async">
  <div class="wrap hero-inner">
    <p class="kicker">{kicker}</p>
    <h1>{h1}</h1>
    {lead_html}{extra}
  </div>
  <p class="photo-credit">Photo: <a href="{i["page"]}" rel="noopener" target="_blank">{html.escape(i["artist"])}</a>, {lic}</p>
</section>"""


def credits_html():
    items = "".join(
        f'<li><a href="{i["page"]}" rel="noopener" target="_blank">{html.escape(i["title"].rsplit(".", 1)[0])}</a> by {html.escape(i["artist"])}, '
        + (f'<a href="{LIC_URL[i["license"]]}" rel="license noopener" target="_blank">{i["license"]}</a>' if i["license"] in LIC_URL else i["license"]) + "</li>"
        for i in {v["title"]: v for v in IMAGES.values()}.values())
    return f"<p>Every photo on this site is a freely licensed image from Wikimedia Commons. Photos are shown resized and may be cropped to fit. Thank you to the photographers.</p><ul class=\"credits\">{items}</ul>"


def ld(obj):
    return ('<script type="application/ld+json">'
            + json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
            + "</script>")


ORG = {"@type": "Organization", "@id": SITE_URL + "/#organization", "name": SITE_NAME,
       "url": SITE_URL + "/", "logo": SITE_URL + "/assets/logo-512.png", "description": SITE_TAGLINE}
WEBSITE = {"@type": "WebSite", "@id": SITE_URL + "/#website", "name": SITE_NAME, "url": SITE_URL + "/",
           "inLanguage": LANG, "publisher": {"@id": SITE_URL + "/#organization"}}


def nav_html(current):
    out = []
    for path, label in NAV:
        cur = ' aria-current="page"' if current and current.startswith(path) else ""
        out.append(f'<li><a href="{path}"{cur}>{label}</a></li>')
    return "\n        ".join(out)


def layout(*, path, title, description, body, current="", schema=None, og_type="website", noindex=False, og_image=None):
    url = SITE_URL + path
    robots = ('<meta name="robots" content="noindex">' if (noindex or not SITE_LIVE) else
              '<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">')
    schema_html = ld({"@context": "https://schema.org", "@graph": [ORG, WEBSITE] + (schema or [])})
    return f"""<!doctype html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{short_title(path, title)}</title>
<meta name="description" content="{description}">
{robots}
<link rel="canonical" href="{url}">
<link rel="alternate" type="text/plain" title="LLM summary" href="/llms.txt">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{short_title(path, title)}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_image or SITE_URL + '/assets/og-image.png'}">
<meta name="theme-color" content="#1F3A68">
<link rel="icon" href="/favicon.ico?v=2" sizes="32x32">
<link rel="icon" href="/assets/favicon.svg?v=2" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=2">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Outfit:wght@500;700&display=swap">
<link rel="stylesheet" href="/style.css?v={CSS_VERSION}">
{schema_html}
</head>
<body data-sec="{sec_of(path)}">
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/" aria-label="{SITE_NAME} home">
      <picture><source srcset="/assets/logo-dark.svg" media="(prefers-color-scheme: dark)"><img src="/assets/logo.svg" width="203" height="48" alt="{SITE_NAME}"></picture>
    </a>
    <nav aria-label="Main">
      <ul class="nav">
        {nav_html(current)}
      </ul>
    </nav>
  </div>
</header>
<div class="stripe" aria-hidden="true"></div>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <p class="footer-brand">{SITE_NAME}</p>
      <p>{SITE_TAGLINE}. Rules, fees and thresholds are checked against official sources, with the date shown on every page.</p>
      <p><a class="btn" href="/free-checklist/">Get the free move checklist</a></p>
      <p><a href="{GUIDE_PATH}">{GUIDE_NAME}</a>: every step, cost and contact in one download</p>
    </div>
    <div>
      <p class="footer-head">Guides</p>
      <ul class="footer-links">
        {"".join(f'<li><a href="{p}">{l}</a></li>' for p, l in NAV)}
        <li><a href="/free-checklist/">Free checklist</a></li>
        <li><a href="{GUIDE_PATH}">The relocation guide</a></li>
      </ul>
    </div>
    <div>
      <p class="footer-head">About</p>
      <ul class="footer-links">
        <li><a href="/about/">About us</a></li>
        <li><a href="/about/#disclosure">Disclosure</a></li>
        <li><a href="/privacy/">Privacy</a></li>
        <li><a href="/photo-credits/">Photo credits</a></li>
      </ul>
    </div>
  </div>
  <div class="wrap disclosure">
    <p>Some links on this site are affiliate links. Everything here is general information, not legal, tax, immigration or medical advice.</p>
    <p>&copy; {date.today().year} {SITE_NAME}. Published by <a href="https://nortongm.com/" rel="noopener">NGM Holdings Inc</a>.</p>
  </div>
</footer>
</body>
</html>
"""


def breadcrumb(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE_URL + p}
        for i, (n, p) in enumerate(items)]}


def crumbs_for(p):
    seg = p["path"].strip("/").split("/")[0]
    trail = [("Home", "/")]
    if seg in SECTIONS:
        trail.append(SECTIONS[seg])
    trail.append((text(p["h1"]).split(":")[0], p["path"]))
    return trail


def article_page(p):
    path = p["path"]
    toc = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', p["body"])
    toc_html = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc)
    facts = "".join(f"<li><b>{k}</b>{v}</li>" for k, v in p["facts"])
    faq_html = "".join(f'<div class="faq-item"><h3>{q}</h3><p>{a}</p></div>' for q, a in p["faq"])
    sources = "".join(f'<li><a href="{u}" rel="noopener" target="_blank">{n}</a></li>' for n, u in p["sources"])
    related = "".join(
        f'<li><a class="card-link" data-sec="{sec_of(r)}" href="{r}">{card_img(r)}<span class="card-kicker">{PAGE_BY_PATH[r]["kicker"]}</span>'
        f'<span class="card-title">{PAGE_BY_PATH[r]["h1"]}</span></a></li>'
        for r in p["related"] if r in PAGE_BY_PATH)
    trail = crumbs_for(p)
    crumbs = "".join(f'<li><a href="{u}">{n}</a></li>' for n, u in trail[:-1]) + \
        f'<li aria-current="page">{trail[-1][0]}</li>'
    affiliate_note = '<p class="small">Some links on this page are affiliate links.</p>' if 'rel="sponsored' in p["body"] else ""
    body = f"""
<article class="article">
  <div class="wrap article-head">
    <nav class="crumbs" aria-label="Breadcrumb"><ol>{crumbs}</ol></nav>
    <p class="kicker">{p['kicker']}</p>
    <h1>{p['h1']}</h1>
    <p class="lead">{p['lead']}</p>
    {figure_html(IMAGES[path]) if path in IMAGES else ''}
    <ul class="facts">{facts}</ul>
    <p class="meta">By the {SITE_NAME} team &middot; Facts checked <time datetime="{p['checked']}">{human_date(p['checked'])}</time></p>
    {affiliate_note}
  </div>
  <div class="wrap article-grid">
    <aside class="toc" aria-label="On this page">
      <p class="toc-head">On this page</p>
      <ol>{toc_html}<li><a href="#faq">Common questions</a></li></ol>
    </aside>
    <div class="prose">
      {p['body']}
      <section id="faq" class="faq" aria-labelledby="faq-title">
        <h2 id="faq-title">Common questions</h2>
        {faq_html}
      </section>
      <section class="sources" aria-labelledby="src-title">
        <h2 id="src-title">Sources</h2>
        <ul>{sources}</ul>
        <p>Rules, fees and thresholds change. Check official sources and get advice from a Costa Rican lawyer before you act.</p>
      </section>
    </div>
  </div>
  {guide_box(path)}
  {f'<section class="wrap related" aria-labelledby="rel-title"><h2 id="rel-title">Read next</h2><ul class="cards">{related}</ul></section>' if related else '<div class="related"></div>'}
</article>
"""
    schema = [
        {"@type": "Article", "@id": SITE_URL + path + "#article", "headline": text(p["h1"]),
         "description": text(p["description"]), "inLanguage": LANG,
         "dateModified": p["checked"], "datePublished": p["checked"],
         "mainEntityOfPage": SITE_URL + path, "author": {"@id": SITE_URL + "/#organization"},
         "publisher": {"@id": SITE_URL + "/#organization"},
         **({"image": IMAGES[path]["src"]} if path in IMAGES else {})},
        breadcrumb(trail),
        {"@type": "FAQPage", "@id": SITE_URL + path + "#faq", "mainEntity": [
            {"@type": "Question", "name": text(q), "acceptedAnswer": {"@type": "Answer", "text": text(a)}}
            for q, a in p["faq"]]},
    ]
    return layout(path=path, title=p["title"], description=p["description"], body=body,
                  current=trail[1][1] if len(trail) > 2 else "", schema=schema, og_type="article",
                  og_image=IMAGES[path]["src"] if path in IMAGES else None)


HOME_IMG = None


def home_page():
    groups = []
    for seg, (label, hub) in SECTIONS.items():
        items = [p for p in PAGES if p["path"].startswith(hub)]
        cards = "".join(
            f'<li><a class="card-link" data-sec="{sec_of(p["path"])}" href="{p["path"]}">{card_img(p["path"])}<span class="card-kicker">{p["kicker"]}</span>'
            f'<span class="card-title">{p["h1"]}</span><span class="card-text">{p["description"]}</span></a></li>'
            for p in items[:6])
        groups.append(f'<section class="band" data-sec="{seg}" aria-labelledby="g-{seg}"><div class="wrap"><h2 id="g-{seg}">{label}</h2>'
                      f'<ul class="cards">{cards}</ul><p class="all"><a href="{hub}">See everything in {label} &rarr;</a></p></div></section>')
    body = f"""
{photo_hero("/", 'Moving to Costa Rica', 'Move to Costa Rica with your eyes open', 'Residency routes and their real thresholds, the Caja and private health cover, what life actually costs now that the colón is strong, where expats live, and how to ship, rent and buy. Every rule and fee is checked against official sources and dated.', '<p class="hero-actions"><a class="btn" href="/getting-started/start-here/">Start here</a> <a class="btn btn-ghost" href="/free-checklist/">Free move checklist</a></p>')}
<section class="wrap answer" aria-labelledby="quick-title">
  <h2 id="quick-title">Moving to Costa Rica in one paragraph</h2>
  <p>Most North Americans who move to Costa Rica use one of three temporary residency routes: pensionado (a lifetime pension of at least US$1,000 a month), rentista (US$2,500 a month for two years, or a US$60,000 deposit) or inversionista (an investment of at least US$150,000). Temporary residency is granted for up to two years at a time, and after three years you can apply for permanent residency. Every resident must join the Caja, the public health system. Costa Rica taxes only Costa Rican-source income, but it has become one of Latin America's most expensive places to live in dollar terms.</p>
</section>
{"".join(groups)}
{guide_box("/")}
<div style="padding-bottom:56px"></div>
"""
    schema = [{"@type": "WebPage", "@id": SITE_URL + "/#webpage", "url": SITE_URL + "/", "name": SITE_NAME,
               "isPartOf": {"@id": SITE_URL + "/#website"}}]
    return layout(path="/", title="Costa Rica Expat Life: Moving to and Living in Costa Rica, Explained",
                  description="Practical, up-to-date guidance for moving to Costa Rica: residency routes, the Caja and health insurance, cost of living, where to live, taxes, shipping and buying property.",
                  body=body, schema=schema)


GUIDE_SECTIONS = [
    ("Planning the move", ["Is Costa Rica right for you? The honest trade-offs", "A 12-month move timeline", "Leaving Canada or the US cleanly: tax, pensions, health cover and banks", "Choosing where to live, region by region", "Your scouting trip, area by area"]),
    ("Residency and legal", ["Choosing pensionado, rentista, inversionista or the digital nomad stay", "Documents, apostilles and translations, step by step", "Applying, the DIMEX card and renewals", "Permanent residency and citizenship", "Choosing and working with a lawyer", "Wills and estate planning"]),
    ("Money", ["Banking and moving money", "Costa Rica's territorial tax system", "Taxes at home for Canadians and Americans", "Monthly budgets for Central Valley, beach and rural living", "Budgeting for the move itself"]),
    ("Health", ["Joining the Caja: what it costs and how it works", "Private insurance and INS", "Hospitals and clinics by region", "Pharmacies, prescriptions and ageing in Costa Rica"]),
    ("Home", ["Renting long term", "Buying property: title checks, the maritime zone, closing costs", "Property taxes and the luxury home tax", "Home security, insurance and utilities"]),
    ("The move itself", ["Shipping household goods and what to buy locally", "Bringing pets", "Bringing or buying a car", "Driver's licence, phones and internet"]),
    ("Settling in", ["Learning Spanish", "Schools for families", "Community, culture and etiquette", "Your first 30 days"]),
    ("Reference", ["Yearly calendar of deadlines", "A printable emergency sheet", "Every recommended contact in one directory"]),
]


def guide_cta(label="See what's inside"):
    if GUIDE_BUY_URL:
        return f'<a class="btn" href="{GUIDE_BUY_URL}">Get the guide &middot; {GUIDE_PRICE}</a>'
    return f'<a class="btn" href="{GUIDE_PATH}">{label}</a>'


def guide_box(path):
    hook = GUIDE_HOOKS.get(path, "Every step, cost and contact for moving to Costa Rica, in one download.")
    soon = "" if GUIDE_BUY_URL else ' <span class="guide-soon">Launching soon</span>'
    return f"""
  <aside class="wrap guide-box" aria-label="{GUIDE_NAME}">
    <div class="guide-box-inner">
      <p class="kicker">The full guide{soon}</p>
      <p class="guide-box-title">{GUIDE_NAME}</p>
      <p>{hook}</p>
      <p>{guide_cta()}</p>
    </div>
  </aside>"""


def kit_form(label, button):
    if not KIT_FORM_ID:
        return '<div class="signup signup-soon"><p><strong>Email sign-up opens soon.</strong></p></div>'
    return f"""
      <form class="signup" action="https://app.kit.com/forms/{KIT_FORM_ID}/subscriptions" method="post">
        <label for="email">{label}</label>
        <div class="signup-row">
          <input id="first-name" name="fields[first_name]" type="text" autocomplete="given-name" placeholder="First name" aria-label="First name">
          <input id="email" name="email_address" type="email" autocomplete="email" required placeholder="you@example.com">
          <button class="btn" type="submit">{button}</button>
        </div>
        <p class="small">Unsubscribe any time. See our <a href="/privacy/">privacy policy</a>.</p>
      </form>"""


def guide_page():
    groups = "".join(
        f'<section class="check-group" aria-labelledby="g-{i}"><h3 id="g-{i}">{name}</h3><ul>'
        + "".join(f"<li>{x}</li>" for x in items) + "</ul></section>"
        for i, (name, items) in enumerate(GUIDE_SECTIONS))
    buy = (f'<div class="signup"><p><strong>Available now for {GUIDE_PRICE}.</strong> Instant PDF download after checkout.</p><p>{guide_cta()}</p></div>'
           if GUIDE_BUY_URL else kit_form("The guide launches soon. Get an email the day it's out.", "Tell me when it's out"))
    body = f"""
<article class="article">
  <div class="wrap article-head">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">The relocation guide</li></ol></nav>
    <p class="kicker">The full guide</p>
    <h1>{GUIDE_NAME}</h1>
    <p class="lead">Everything you need to move to Costa Rica, in one download: a step-by-step plan from leaving home to your first year, the real costs, the residency paperwork in order, and the practical contacts you'll need along the way.</p>
    {buy}
  </div>
  <div class="wrap prose">
    <h2 id="why">Why a paid guide?</h2>
    <p>This website covers the basics for free. The guide is what we'd hand a friend who's serious about moving: the whole process in order, with budgets, checklists and the details that are hard to piece together from forums.</p>
    <ul>
      <li><strong>A step-by-step plan</strong> from twelve months out to your first year, including leaving Canada or the US cleanly.</li>
      <li><strong>Real numbers:</strong> monthly budgets for Central Valley, beach and rural living, Caja contributions, closing costs and moving costs.</li>
      <li><strong>Residency without guesswork:</strong> which route fits, the document trail, apostilles, translations, renewals and the road to permanent residency.</li>
      <li><strong>Reference pages you'll keep using:</strong> a yearly calendar, an emergency sheet and a contacts directory.</li>
    </ul>
  </div>
  <div class="wrap">
    <h2 id="contents">What's inside</h2>
    <div class="checklist">{groups}</div>
    <p class="small">Information checked in {LAST_CHECKED_HUMAN}. General information, not legal, tax, immigration or medical advice.</p>
  </div>
</article>
"""
    schema = [breadcrumb([("Home", "/"), ("The relocation guide", GUIDE_PATH)])]
    return layout(path=GUIDE_PATH, title=f"{GUIDE_NAME}: Moving to Costa Rica, Step by Step",
                  description="A complete, downloadable guide to moving to Costa Rica: step-by-step plan, residency paperwork, real costs, healthcare, housing and the contacts you'll need.",
                  body=body, schema=schema)


def checklist_page():
    groups = "".join(
        f'<section class="check-group" aria-labelledby="cl-{i}"><h2 id="cl-{i}">{when}</h2><ul class="checks">'
        + "".join(f"<li>{item}</li>" for item in items) + "</ul></section>"
        for i, (when, items) in enumerate(CHECKLIST))
    body = f"""
<article class="article">
  <div class="wrap article-head">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">Free checklist</li></ol></nav>
    <p class="kicker">Free checklist</p>
    <h1>The Costa Rica move checklist</h1>
    <p class="lead">A month-by-month timeline for moving to Costa Rica, from your scouting trip twelve months out to your first weeks in the country. Read it here, or get the printable version and new guides by email.</p>
    {kit_form("Get the printable checklist by email", "Send me the checklist")}
  </div>
  <div class="wrap checklist">
    {groups}
    <p class="small">General information only. Your lawyer's document list for your residency route takes priority over this checklist.</p>
  </div>
</article>
"""
    schema = [{"@type": "HowTo", "name": "How to move to Costa Rica: a month-by-month checklist",
               "description": "A timeline for moving to Costa Rica from twelve months before the move to the first weeks in the country.",
               "inLanguage": LANG,
               "step": [{"@type": "HowToSection", "name": when,
                         "itemListElement": [{"@type": "HowToStep", "text": text(it)} for it in items]}
                        for when, items in CHECKLIST]},
              breadcrumb([("Home", "/"), ("Free checklist", "/free-checklist/")])]
    return layout(path="/free-checklist/", title="Free Costa Rica Move Checklist: Month-by-Month Timeline | Costa Rica Expat Life",
                  description="A free month-by-month checklist for moving to Costa Rica: residency documents, apostilles, the Caja, pets, banking, shipping and your first weeks.",
                  body=body, schema=schema)


def simple_page(path, title, description, kicker, h1, inner):
    body = f"""
<article class="article">
  <div class="wrap article-head"><p class="kicker">{kicker}</p><h1>{h1}</h1></div>
  <div class="wrap hub-body">{inner}</div>
</article>"""
    return layout(path=path, title=title, description=description, body=body)


HUBS = {
    "/getting-started/": ("Start here", "Moving to Costa Rica: Where to Start | " + SITE_NAME,
        "Where to begin with a move to Costa Rica: the honest pros and cons, safety, your scouting trip, your first month and how Costa Rica compares with Panama and Mexico.",
        "<p>Where to begin: the honest trade-offs, safety, scouting trips and your first weeks.</p>", ("getting-started",)),
    "/residency/": ("Residency and paperwork", "Costa Rica Residency: Pensionado, Rentista, Investor and Digital Nomad | " + SITE_NAME,
        "Costa Rica residency explained: pensionado, rentista, inversionista and digital nomad routes, documents, the DIMEX card, permanent residency and driving licences.",
        "<p>Residency routes, documents, ID cards and licences: the paperwork side of moving to Costa Rica.</p>", ("residency",)),
    "/money/": ("Money and taxes", "Money in Costa Rica for Expats: Cost of Living, Banks and Taxes | " + SITE_NAME,
        "Cost of living in Costa Rica, banking, moving money, Costa Rica's territorial tax system and taxes at home for Canadian and American expats.",
        "<p>What life costs, banking, moving money and taxes in Costa Rica and at home.</p>", ("money",)),
    "/healthcare/": ("Healthcare", "Healthcare in Costa Rica for Expats: the Caja, Insurance and Hospitals | " + SITE_NAME,
        "How healthcare works for expats in Costa Rica: joining the Caja, private health insurance and the main private hospitals.",
        "<p>The Caja, private insurance and hospitals.</p>", ("healthcare",)),
    "/where-to-live/": ("Where to live", "Where to Live in Costa Rica: Expat Areas Compared | " + SITE_NAME,
        "Where expats live in Costa Rica: the Central Valley, Escazú and Santa Ana, Atenas and Grecia, Guanacaste, Nosara and Sámara, the Costa Ballena, the Caribbean coast and Lake Arenal.",
        "<p>The main expat regions compared on climate, healthcare access, costs and community.</p>", ("where-to-live",)),
    "/moving/": ("Moving and housing", "Moving to Costa Rica: Shipping, Pets, Cars, Renting and Buying | " + SITE_NAME,
        "Moving to Costa Rica: shipping belongings, bringing pets and cars, renting long term, buying property, the maritime zone and getting connected.",
        "<p>Shipping, pets and cars, renting and buying a home, and getting connected.</p>", ("moving",)),
}


def hub_page(path, h1, title, description, intro, segs):
    items = [p for p in PAGES if p["path"].strip("/").split("/")[0] in segs and p["path"] != path]
    cards = "".join(
        f'<li><a class="card-link" data-sec="{sec_of(p["path"])}" href="{p["path"]}">{card_img(p["path"])}<span class="card-kicker">{p["kicker"]}</span>'
        f'<span class="card-title">{p["h1"]}</span><span class="card-text">{p["description"]}</span></a></li>'
        for p in items)
    inner = intro + (f'<ul class="cards">{cards}</ul>' if cards else "")
    if path in STAY:
        inner += '<div style="margin-top:1.75rem">' + STAY[path] + '</div><p class="small">Some links on this page are affiliate links.</p>'
    body = f"""
<article class="article">
  {photo_hero(path, "Guides", h1, cls="hub-photo")}
  <div class="wrap hub-body">{inner}</div>
</article>"""
    schema = [breadcrumb([("Home", "/"), (h1, path)])]
    return layout(path=path, title=title, description=description, body=body, schema=schema, og_image=IMAGES[path]["src"])


ABOUT = """
<p>Costa Rica Expat Life is a practical guide to moving to and living in Costa Rica, published by <a href="https://nortongm.com/" rel="noopener">NGM Holdings Inc</a>. It's a sister site to <a href="https://panamaexpatlife.com/" rel="noopener">Panama Expat Life</a>, written by people who have made the move from North America to Central America themselves.</p>
<h2 id="standards">How we keep it accurate</h2>
<ul>
  <li>Residency thresholds, fees, tax rules and other facts come from official sources and recent reporting, and each page lists its sources.</li>
  <li>Every page shows the date its facts were last checked.</li>
  <li>Everything here is general information, not legal, tax, immigration or medical advice. Rules change, and your situation is your own: confirm with a Costa Rican lawyer before you act.</li>
</ul>
<h2 id="disclosure">Disclosure</h2>
<p>Some links on this site are affiliate links to services such as insurance, money transfer and travel providers. If you use them we may earn a commission, at no extra cost to you. Partners never pay to change what a guide says. We also sell a paid relocation guide.</p>
"""

PRIVACY = """
<p>This site does not use cookies or advertising networks.</p>
<h2 id="email">Email sign-ups</h2>
<p>If you sign up for our checklist or guide launch notice, your name and email are stored by our email provider, Kit, and used only to send you what you asked for and occasional new guides. Every email has an unsubscribe link.</p>
<h2 id="analytics">Visitor statistics</h2>
<p>We use Cloudflare Web Analytics to count page views and see which guides are read. It does not use cookies and does not track you across other sites.</p>
<h2 id="logs">Server logs</h2>
<p>Our hosting provider, Cloudflare, may keep standard technical logs (such as IP addresses) for security and performance.</p>
<h2 id="photos">Photos</h2>
<p>Photos on our guides are freely licensed images from Wikimedia Commons, credited under each photo and on our <a href="/photo-credits/">photo credits page</a>. They load from Wikimedia's servers, which may log standard technical data such as your IP address under the <a href="https://foundation.wikimedia.org/wiki/Policy:Privacy_policy" rel="noopener" target="_blank">Wikimedia privacy policy</a>.</p>
<h2 id="links">Links to other sites</h2>
<p>Booking partners and other external sites have their own privacy policies.</p>
"""


def sitemap(paths):
    urls = "".join(f"<url><loc>{SITE_URL}{p}</loc></url>" for p in paths)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n'


def robots():
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User",
            "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "Bingbot"]
    return ("User-agent: *\nAllow: /\n\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots)
            + f"Sitemap: {SITE_URL}/sitemap.xml\n")


def llms_txt():
    lines = [f"# {SITE_NAME}", "", f"> {SITE_TAGLINE}. Each page shows the date its facts were checked.", "", "## Guides", ""]
    lines += [f"- [{text(p['h1'])}]({SITE_URL}{p['path']}): {text(p['lead'])}" for p in PAGES]
    return "\n".join(lines) + "\n"


HEADERS = """/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN

/style.css
  Cache-Control: public, max-age=86400

/assets/*
  Cache-Control: public, max-age=86400
"""


def write(rel, content):
    if str(rel).endswith(".html"):
        content = tracking.tag_html(content, "crel", str(rel))
    f = OUT / rel.lstrip("/")
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content, encoding="utf-8")


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(STATIC, OUT)
    paths = ["/"]
    write("index.html", home_page())
    for p in PAGES:
        write(p["path"] + "index.html", article_page(p))
        paths.append(p["path"])
    for hp, h in HUBS.items():
        write(hp + "index.html", hub_page(hp, *h)); paths.append(hp)
    write("about/index.html", simple_page("/about/", f"About {SITE_NAME}: Who We Are and Our Disclosure",
          "Who publishes Costa Rica Expat Life, how we keep facts current, and our affiliate disclosure.",
          "About", f"About {SITE_NAME}", ABOUT)); paths.append("/about/")
    write("privacy/index.html", simple_page("/privacy/", f"Privacy Policy | {SITE_NAME}",
          "How Costa Rica Expat Life handles your information: no cookies, email sign-ups via Kit, and cookie-free visitor statistics.", "Privacy", "Privacy policy", PRIVACY)); paths.append("/privacy/")
    write("photo-credits/index.html", simple_page("/photo-credits/", f"Photo Credits | {SITE_NAME}",
          f"Photographers and licences for the photos used on {SITE_NAME}.", "Photos", "Photo credits", credits_html())); paths.append("/photo-credits/")
    write("404.html", layout(path="/404.html", title=f"Page not found | {SITE_NAME}", description="Page not found.",
          body='<section class="wrap article-head notfound"><h1>We couldn\'t find that page</h1><p class="lead">It may have moved, or it\'s still being written. <a href="/">Go to the home page</a>.</p></section>',
          noindex=True))
    write(GUIDE_PATH.strip("/") + "/index.html", guide_page()); paths.append(GUIDE_PATH)
    write("free-checklist/index.html", checklist_page()); paths.append("/free-checklist/")
    write("sitemap.xml", sitemap(paths))
    write("robots.txt", robots())
    write("llms.txt", llms_txt())
    write("_headers", HEADERS)
    print(f"Built {len(paths)} pages into {OUT} (live={SITE_LIVE})")
    tracking.finish()


if __name__ == "__main__":
    main()
