#!/usr/bin/env python3
"""Baut die öffentliche Website von vertriebsportal.ch nach public/.

    python3 site-src/build.py

Produkte, Preise und Einheiten kommen aus server/catalog.js (einzige Quelle).
Das Kundenportal (public/portal/) und hochgeladene Dateien (public/assets/mail,
Logos) werden nicht verändert.
"""
import hashlib
import html
import json
import pathlib
import re
import shutil
import subprocess
import sys

SRC = pathlib.Path(__file__).resolve().parent
REPO = SRC.parent
OUT = REPO / "public"
sys.path.insert(0, str(SRC))

from content.fokus import alle  # noqa: E402
from content.leistungen import LEISTUNGEN as L_ALT  # noqa: E402
from content.ratgeber import ARTIKEL as A_ALT, REGION  # noqa: E402
from content.extra import LEISTUNGEN_NEU, ARTIKEL_NEU  # noqa: E402
from content.produkte import KATEGORIEN, ERGAENZEND, KAMPAGNEN, PAKETE, PRODUKTE, BEISPIELE, GRUPPEN  # noqa: E402
from content.seo2027 import CLUSTER, CLUSTER_ALT, LEISTUNG_UPDATES, ARTIKEL_SEO, GLOSSAR  # noqa: E402

BRANCHEN = alle()
LEISTUNGEN = L_ALT[:1] + LEISTUNGEN_NEU + L_ALT[1:]
for _l in LEISTUNGEN:
    _u = LEISTUNG_UPDATES.get(_l["slug"], {})
    for _k in ("title", "desc", "h1"):
        if _k in _u:
            _l[_k] = _u[_k]
    _l["sections"] = list(_l["sections"]) + _u.get("sections_add", [])
    _l["faq"] = list(_l["faq"]) + _u.get("faq_add", [])
ARTIKEL = A_ALT + ARTIKEL_NEU + ARTIKEL_SEO
CL = {c["id"]: c for c in CLUSTER}
for _a in ARTIKEL:
    _a.setdefault("cluster", CLUSTER_ALT.get(_a["slug"], "strategie"))
    _a.setdefault("leistung", CL[_a["cluster"]]["leistung"])
    _a.setdefault("produkte", None)
    _a.setdefault("kurz", "")
GLOSSAR_PATH = "/ratgeber/marketing-glossar/"

SITE = "https://vertriebsportal.ch"
TODAY = "2026-12-13"
ORG_ID = SITE + "/#org"
WA = "https://wa.me/4237987733"
e = lambda s: html.escape(str(s), quote=True)
ICON = {"i-globe": "i-web", "i-image": "i-gfx"}
ico_id = lambda n: ICON.get(n, n)


def ico(name, cls="ico"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#{ico_id(name)}"/></svg>'


# ------------------------------------------------------------------ Katalog
def load_catalog():
    js = "const c=require(process.argv[1]);process.stdout.write(JSON.stringify({cat:c.CATEGORIES,br:c.PACKAGE_BRANCHEN}))"
    data = json.loads(subprocess.check_output(["node", "-e", js, str(REPO / "server" / "catalog.js")]))
    return data["cat"], data["br"]


CAT, PAKET_BRANCHEN = load_catalog()
for slug, p in PRODUKTE.items():
    srv = CAT[p["cat"]]["products"][p["pid"]]
    p.update(slug=slug, name=srv["name"], price=srv["price"], unit=srv["unit"], noDiscount=bool(srv.get("noDiscount")))
    if p.get("teile"):
        assert sum(x[1] for x in p["teile"]) == p["price"], f"Paketsumme stimmt nicht: {slug}"
P = PRODUKTE


def chf(n):
    n = float(n)
    s = f"{n:,.0f}".replace(",", "’") if n == int(n) else f"{n:,.2f}".replace(",", "’")
    return f"CHF {s}"


def unit_txt(p):
    u = p["unit"]
    return {"Pauschal": "pauschal", "Einmalig": "einmalig"}.get(u, u)


def price_html(p, cls="price"):
    return f'<span class="{cls} tnum">{chf(p["price"])} <small>{e(unit_txt(p))}</small></span>'


def purl(p):
    return f"/produkte/{p['slug']}/"


def add_btn(p, label="In den Warenkorb", cls="btn btn-primary", variant=""):
    return (f'<button type="button" class="{cls}" data-add data-cat="{p["cat"]}" data-id="{p["pid"]}" data-title="{e(p["name"])}" '
            f'data-price="{p["price"]}" data-unit="{e(p["unit"])}" data-nodiscount="{1 if p["noDiscount"] else 0}"'
            + (f' data-variant="{e(variant)}"' if variant else "") + f'>{e(label)}</button>')


# ------------------------------------------------------------------ Bausteine
def read(rel):
    return (SRC / rel).read_text(encoding="utf-8")


def ms(name):
    return read(f"partials/ms-{name}.html")


def phone(ex, color):
    lines = "".join(f"<span>{e(f)}</span>" for f in ex["funktionen"])
    return f'''<div class="phone" aria-hidden="true"><div class="phone-s" style="--pc:{color}"><div class="phone-top">Ihr Logo<i></i></div>
<div class="phone-hero"><b>{e(ex["titel"])} in Ihrer Region</b>Kurz erklärt, was Sie anbieten.<br><span class="phone-btn">Anfragen</span></div>
<div class="phone-list">{lines}</div></div></div>'''


def devices(ex, color, caption=True):
    cap = f'<p class="demo-cap">Demo-Vorlage «{e(ex["titel"])}», wird mit deinem Logo, deinen Texten und Bildern angepasst.</p>' if caption else ""
    return f'<figure style="margin:0"><div class="devices"><div class="browser">{ms(ex["ms"])}</div>{phone(ex, color)}</div>{cap}</figure>'


PREVIEW = {
    "websites": lambda: f'<div class="pv-web">{ms("hw")}</div>',
    "google-ads": lambda: '<div class="pv-ad" aria-hidden="true"><div class="u"><b>Anzeige</b>ihre-garage.ch</div><div class="t">Autogarage in Ihrer Region – Service-Termin online</div><div class="d">Service, Reifenwechsel und MFK-Vorbereitung. Termin in wenigen Klicks anfragen.</div></div>',
    "social-media": lambda: '<div class="pv-post" aria-hidden="true"><div class="h"><i></i><b>ihr.studio</b></div><div class="img">Neu: Termine online</div><div class="f">Gesponsert · Jetzt buchen</div></div>',
    "grafik": lambda: '<div class="pv-gfx" aria-hidden="true"><div class="a">Frühlings-Aktion</div><div class="b">Banner</div><div class="c">Story</div></div>',
    "seo": lambda: '<div class="pv-serp" aria-hidden="true"><div><div class="g">ihr-malergeschaeft.ch</div><div class="t">Maler in Ihrer Region – Offerte anfragen</div></div><div class="x"><div class="g">anbieter.ch</div><div class="t">Malerarbeiten Übersicht</div></div></div>',
    "video": lambda: '<div class="pv-vid" aria-hidden="true"><span>0:15 · Werbevideo</span><i></i></div>',
}


def crumbs_html(items):
    lis = "".join(f'<li aria-current="page">{e(n)}</li>' if i == len(items) - 1 else f'<li><a href="{u}">{e(n)}</a></li>'
                  for i, (n, u) in enumerate(items))
    return f'<nav class="crumbs" aria-label="Brotkrumen"><ol>{lis}</ol></nav>'


def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}


def strip(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()


def faq_ld(faq):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faq]}


def faq_html(faq, title="Häufige Fragen", intro=""):
    if not faq:
        return ""
    det = "".join(f'<details><summary>{e(q)}</summary><div class="fa"><p>{a}</p></div></details>' for q, a in faq)
    return f'''<section class="sec-s" aria-labelledby="faq-h"><div class="wrap split"><div><h2 id="faq-h">{e(title)}</h2>{intro}</div>
<div class="faq">{det}</div></div></section>'''


def page_hero(crumbs, h1, lead, side="", extra="", ctas=True):
    btns = '''<div class="cta-row"><a class="btn btn-primary" href="/produkte/" data-track="cta_click">Produkte entdecken</a>
<a class="btn btn-secondary" href="/anfrage/" data-track="cta_click">Individuelles Projekt anfragen</a></div>''' if ctas else ""
    grid = "ph-grid" if side else "ph-grid ph-grid--1"
    return f'''<section class="ph"><div class="wrap {grid}"><div>{crumbs_html(crumbs)}<h1>{e(h1)}</h1><p class="ph-lead">{e(lead)}</p>{extra}{btns}</div>{side}</div></section>'''


def rel_links(title, links, bg=False):
    a = "".join(f'<a href="{u}">{ico(i)}{e(n)}</a>' for n, u, i in links)
    return f'<section class="sec-s{" sec--bg" if bg else ""}"><div class="wrap"><h2>{e(title)}</h2><div class="rel">{a}</div></div></section>'


def final_cta(title="Jetzt dein Marketing starten", text="Wähle ein Produkt zum Festpreis oder beschreibe uns dein Vorhaben. Wir melden uns persönlich."):
    return f'''<section class="sec-s"><div class="wrap"><div class="final"><div><h2>{e(title)}</h2><p>{e(text)}</p></div>
<div class="cta-row"><a class="btn btn-primary" href="/produkte/" data-track="cta_click">Produkte entdecken</a>
<a class="btn btn-secondary" href="/anfrage/" data-track="cta_click">Individuelles Projekt anfragen</a></div></div></div></section>'''


def product_card(p, desc=None):
    return f'''<article class="card"><h3><a href="{purl(p)}" style="color:inherit;text-decoration:none">{e(p["name"])}</a></h3>
<p>{e(desc or p["nutzen"])}</p><div class="card-foot">{price_html(p)}<a class="link-arrow" href="{purl(p)}">Details</a></div></article>'''


def products_block(slugs, title="Passende Produkte", intro=""):
    cards = "".join(product_card(P[s]) for s in slugs)
    return f'''<section class="sec-s sec--bg"><div class="wrap"><div class="sec-head"><h2>{e(title)}</h2>{f"<p>{e(intro)}</p>" if intro else ""}</div>
<div class="grid g3">{cards}</div><p class="note">Alle Preise in CHF zzgl. MWST. Werbebudgets bei Google oder Meta sind nicht enthalten.</p></div></section>'''


LEISTUNG_PRODUKTE = {
    "website-erstellen-lassen": ["website-start", "landingpage", "seo-check"],
    "google-ads": ["google-ads-setup", "starter-kampagne", "wachstums-kampagne"],
    "social-media-werbung": ["social-media-ads-setup", "content-erstellung", "grafikdesign-paket"],
    "grafikdesign-video": ["grafikdesign-paket", "video-produktion", "content-erstellung"],
    "seo": ["seo-check", "landingpage", "marketing-beratung"],
    "marketing-beratung": ["marketing-beratung", "paket-sichtbar", "starter-kampagne"],
    "leadgenerierung": ["starter-kampagne", "wachstums-kampagne", "premium-kampagne"],
    "online-marketing": ["google-ads-setup", "social-media-ads-setup", "paket-sichtbar"],
}


# ------------------------------------------------------------------ Header / Footer / Gerüst
def header(active):
    cur = lambda k: ' aria-current="page"' if k == active else ""
    dd = "".join(f'<a href="/produkte/#{k["id"]}">{ico(k["icon"])}<span><b>{e(k["name"])}</b><small>{e(k["text"])}</small></span></a>' for k in KATEGORIEN)
    dd += f'<a href="/pakete/">{ico("i-layers")}<span><b>Pakete & Kampagnen</b><small>Kombinierte Leistungen mit Paketpreis oder fester Laufzeit.</small></span></a>'
    dd += f'<a href="/produkte/#ergaenzend">{ico("i-chat")}<span><b>Beratung & Content</b><small>Marketing-Beratung pro Stunde, Beiträge pro Stück.</small></span></a>'
    mob = "".join(f'<a href="/produkte/#{k["id"]}">{e(k["name"])}</a>' for k in KATEGORIEN)
    return f'''<header class="hdr"><div class="wrap hdr-in">
<a class="logo" href="/" aria-label="vertriebsportal.ch, zur Startseite"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#logo-l"/></svg><span>vertriebsportal<i>.ch</i></span></a>
<nav class="nav" aria-label="Hauptnavigation">
<div class="nav-dd"><button type="button" aria-expanded="false" aria-controls="dd-prod"{cur("produkte")}>Produkte<svg viewBox="0 0 24 24" class="ico" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></button>
<div class="dd" id="dd-prod">{dd}<div class="dd-foot"><a class="link-arrow" href="/produkte/">Alle Produkte ansehen</a><a href="/anfrage/">Individuelles Projekt anfragen</a></div></div></div>
<a href="/branchen/"{cur("branchen")}>Branchen</a>
<a href="/leistungen/"{cur("leistungen")}>Marketing &amp; Vertrieb</a>
<a href="/pakete/"{cur("pakete")}>Pakete</a>
<a href="/ratgeber/"{cur("ratgeber")}>Ratgeber</a>
</nav>
<div class="hdr-act">
<a class="hdr-login" href="/portal/">Kundenportal</a>
<a class="cart-btn" href="/portal/#warenkorb" aria-label="Warenkorb">{ico("i-cart")}<span class="cart-n" hidden>0</span></a>
<a class="btn btn-primary btn-s hdr-cta" href="/produkte/" data-track="cta_click">Produkte entdecken</a>
<button class="burger" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Menü">{ico("i-menu")}</button>
</div></div>
<nav class="mnav" id="mnav" aria-label="Mobile Navigation">
<a href="/produkte/">Produkte</a><div class="mnav-sub">{mob}<a href="/pakete/">Pakete &amp; Kampagnen</a></div>
<a href="/branchen/">Branchen</a><a href="/leistungen/">Marketing &amp; Vertrieb</a><a href="/ratgeber/">Ratgeber</a>
<a href="/anfrage/">Kontakt &amp; Projektanfrage</a><a href="/portal/">Kundenportal (Login)</a>
<a class="btn btn-primary" href="/produkte/">Produkte entdecken</a></nav>
</header>'''


def footer():
    lnk = lambda items: "".join(f'<a href="{u}">{e(n)}</a>' for n, u in items)
    leist = [(l["name"], f"/leistungen/{l['slug']}/") for l in LEISTUNGEN]
    br = [(b["name"], f"/branchen/{b['slug']}/") for b in BRANCHEN[:7]] + [("Alle Branchen", "/branchen/")]
    wissen = [("Produkte", "/produkte/"), ("Pakete & Kampagnen", "/pakete/"), ("Ratgeber", "/ratgeber/"),
              ("KI im Marketing", "/ratgeber/ki-marketing-kmu-schweiz/"), ("Leads kaufen oder generieren?", "/ratgeber/leads-kaufen-schweiz/"),
              ("Marketing-Glossar", "/ratgeber/marketing-glossar/"),
              ("Liechtenstein und Ostschweiz", "/webdesign-liechtenstein/"), ("Projektanfrage", "/anfrage/"),
              ("Kundenportal", "/portal/")]
    return f'''<footer class="ftr"><div class="wrap"><div class="ftr-top">
<div class="ftr-brand"><a class="logo" href="/"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#logo-l"/></svg><span>vertriebsportal<i>.ch</i></span></a>
<p>Dein Marketing. Einfach bestellt.<br>Websites, Online-Marketing und digitale Kundengewinnung für KMU in der Schweiz und Liechtenstein.</p></div>
<nav aria-label="Leistungen"><p class="ftr-h">Leistungen</p>{lnk(leist)}</nav>
<nav aria-label="Branchen"><p class="ftr-h">Branchen</p>{lnk(br)}</nav>
<nav aria-label="Shop und Wissen"><p class="ftr-h">Shop und Wissen</p>{lnk(wissen)}</nav>
<address><p class="ftr-h">Kontakt</p><span>Esche Consulting GmbH</span><span>Städtle 35, 9490 Vaduz</span><span>Fürstentum Liechtenstein</span>
<a href="tel:+4237987733">+423 798 77 33</a><a href="mailto:support@vertriebsportal.ch">support@vertriebsportal.ch</a><a href="{WA}" rel="noopener">WhatsApp</a></address>
</div><div class="ftr-bot"><span>© <span id="yr">2026</span> Esche Consulting GmbH, Vaduz. Alle Preise in CHF zzgl. MWST.</span>
<nav aria-label="Rechtliches"><a href="/impressum/">Impressum</a><a href="/datenschutz/">Datenschutz</a><a href="/rechtliche-hinweise/">Rechtliche Hinweise</a></nav></div></div></footer>
<a class="wa" href="{WA}?text=Hallo%20vertriebsportal.ch%2C%20ich%20habe%20eine%20Frage." rel="noopener" aria-label="Per WhatsApp schreiben">{ico("i-wa")}<span>WhatsApp</span></a>'''


def org_graph():
    return [
        {"@type": "Organization", "@id": ORG_ID, "name": "vertriebsportal.ch", "legalName": "Esche Consulting GmbH",
         "url": SITE + "/", "logo": SITE + "/assets/logo-512.png", "email": "support@vertriebsportal.ch", "telephone": "+423 798 77 33",
         "address": {"@type": "PostalAddress", "streetAddress": "Städtle 35", "postalCode": "9490", "addressLocality": "Vaduz", "addressCountry": "LI"},
         "areaServed": [{"@type": "Country", "name": "Schweiz"}, {"@type": "Country", "name": "Liechtenstein"}],
         "description": "Websites, Online-Marketing und digitale Kundengewinnung für KMU in der Schweiz und Liechtenstein, zu Festpreisen in CHF."},
        {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "vertriebsportal.ch", "inLanguage": "de-CH", "publisher": {"@id": ORG_ID}},
    ]


def ld(graph):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>"


PAGES = []


def shell(path, title, desc, body, graph=(), active="", og_type="website", noindex=False, mcta=""):
    url = SITE + path
    robots = '<meta name="robots" content="noindex, follow">' if noindex else '<meta name="robots" content="index, follow, max-image-preview:large">'
    mc = f'<div class="mcta">{mcta}</div>' if mcta else ""
    doc = f'''<!DOCTYPE html>
<html lang="de-CH">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#ffffff">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="de_CH">
<meta property="og:site_name" content="vertriebsportal.ch">
<meta property="og:title" content="{e(title.split(" | ")[0])}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/dm-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={ASSET_V}">
{ld(org_graph() + list(graph))}
</head>
<body{' class="has-mcta"' if mcta else ""}>
<a class="skip" href="#main">Zum Inhalt springen</a>
{SPRITE}
{header(active)}
<main id="main">
{body}
</main>
{footer()}
{mc}
<script src="/assets/site.js?v={ASSET_V}" defer></script>
</body>
</html>
'''
    PAGES.append((path, doc, noindex))
    return doc


MCTA = '<a class="btn btn-primary" href="/produkte/">Produkte entdecken</a><a class="btn btn-secondary" href="/anfrage/">Anfragen</a>'


# ------------------------------------------------------------------ Startseite
def home():
    hw = BEISPIELE[0]
    hero = f'''<section class="hero"><div class="wrap hero-grid"><div>
<span class="eyebrow">Marketing für KMU in der Schweiz und Liechtenstein</span>
<h1>Websites, Online-Marketing und Leadgenerierung für KMU</h1>
<p class="slogan">Dein Marketing. Einfach bestellt.</p>
<p class="hero-lead">Professionelle Websites, Google Ads, Social Media und digitale Kundengewinnung. Wähle die passenden Leistungen für dein Unternehmen und bestelle zum transparenten Festpreis.</p>
<p class="price-anchor"><b class="tnum">Deine neue Website ab CHF 350.–</b><span>einmalig, zzgl. MWST. Domain und Hosting separat.</span></p>
<div class="cta-row"><a class="btn btn-primary" href="/produkte/" data-track="cta_click" data-label="Hero Produkte">Produkte entdecken</a>
<a class="btn btn-secondary" href="/anfrage/" data-track="cta_click" data-label="Hero Anfrage">Individuelles Projekt anfragen</a>
<a class="link-arrow hero-more" href="#websites">Website-Beispiele ansehen</a></div>
<ul class="trust"><li>{ico("i-check")}Festpreise in CHF</li><li>{ico("i-check")}Bezahlung per Rechnung, keine Vorauszahlung</li><li>{ico("i-check")}Persönliche Betreuung aus Vaduz</li></ul>
</div>{devices(hw, "#9a5b1e")}</div></section>'''

    cards = ""
    for k in KATEGORIEN:
        rows = "".join(f'<li><a href="{purl(P[s])}">{e(P[s]["name"])}</a><span class="tnum">{chf(P[s]["price"])}</span></li>' for s in k["produkte"] if P[s]["kat"] == k["id"])
        cards += f'''<article class="card pcard"><div class="pv">{PREVIEW[k["id"]]()}</div><div class="pc-body">
<h3><a href="/produkte/#{k["id"]}" style="color:inherit;text-decoration:none">{e(k["name"])}</a></h3><p>{e(k["text"])}</p>
<ul class="pc-list">{rows}</ul><div class="card-foot" style="padding-top:12px"><a class="link-arrow" href="/produkte/#{k["id"]}" data-track="select_item" data-label="{e(k["name"])}">Produkte ansehen</a></div></div></article>'''
    ex_links = "".join(f'<a class="extra" href="{purl(P[s])}"><span><b>{e(P[s]["name"])}</b><small>{e(P[s]["nutzen"])}</small></span>{price_html(P[s])}</a>' for s in ERGAENZEND)
    ex_links += '<a class="extra" href="/leistungen/leadgenerierung/"><span><b>Kampagnen & Leadgenerierung</b><small>Kampagnen mit fester Laufzeit oder individuelles Projekt.</small></span><span class="price tnum">ab CHF 890</span></a>'
    katalog = f'''<section class="sec" id="produkte" data-list="Startseite Kategorien"><div class="wrap">
<div class="sec-head sec-head--row"><div><h2>Welches Marketing braucht dein Unternehmen?</h2><p>Wähle einzelne Produkte oder ein passendes Komplettpaket.</p></div>
<a class="link-arrow" href="/produkte/">Alle Produkte</a></div>
<div class="grid g3">{cards}</div><div class="extras">{ex_links}</div>
<p class="note">Alle Preise in CHF zzgl. MWST. Werbebudgets bei Google oder Meta zahlst du direkt an die Plattform.</p></div></section>'''

    bcards = "".join(f'''<a class="bcard" href="/branchen/{b["slug"]}/" style="--c:{b["c"]}"><span class="bi">{ico(b["icon"])}</span><span><b>{e(b["name"])}</b><small>{e(b["who"].split(",")[0])}</small></span></a>''' for b in BRANCHEN)
    branchen = f'''<section class="sec sec--bg" id="branchen"><div class="wrap">
<div class="sec-head sec-head--row"><div><h2>Marketinglösungen für deine Branche</h2><p>Branchenseiten mit typischen Herausforderungen, passenden Vorlagen und Preisen.</p></div>
<a class="link-arrow" href="/branchen/">Alle Branchen ansehen</a></div><div class="bgrid">{bcards}</div></div></section>'''

    pk0 = P["website-start"]
    color = {b["slug"]: b["c"] for b in BRANCHEN}
    tabs = "".join(f'<button type="button" role="tab" aria-selected="{"true" if g == "alle" else "false"}" tabindex="{0 if g == "alle" else -1}" data-filter="{g}">{e(n)}</button>' for g, n in GRUPPEN)
    excards = ""
    for ex in BEISPIELE:
        fl = "".join(f"<li>{e(f)}</li>" for f in ex["funktionen"])
        excards += f'''<article class="card excard" data-group="{ex["gruppe"]}"><div class="ex-pv">{ms(ex["ms"])}</div><div class="ex-b">
<span class="small mut">{e(ex["branche"])} · Demo-Vorlage</span><h3 style="margin-top:4px"><a href="/branchen/{ex["slug"]}/" style="color:inherit;text-decoration:none">{e(ex["titel"])}</a></h3><ul>{fl}</ul>
<div class="card-foot" style="padding-top:0"><span class="price tnum">ab {chf(pk0["price"])} <small>einmalig</small></span>{add_btn(pk0, "Diese Website auswählen", "btn btn-secondary btn-s", ex["vbranche"])}</div></div></article>'''
    beispiele = f'''<section class="sec" id="websites"><div class="wrap">
<div class="sec-head"><h2>So kann deine neue Website aussehen</h2><p>Demo-Vorlagen für typische Branchen. Wir passen sie mit deinem Logo, deinen Farben, Texten und Bildern an. Die gezeigten Firmennamen sind Platzhalter.</p></div>
<div class="tabs" role="tablist" aria-label="Beispiele nach Branche filtern" data-tabs>{tabs}</div>
<div class="grid g3 ex-grid">{excards}</div>
<div class="added" id="added-global" tabindex="-1"></div>
<p class="note">Preis gilt für den Website-Start 2027: einseitige Website auf Basis der Vorlage, einmalig, zzgl. MWST. Domain und Hosting separat. <a href="{purl(pk0)}">Was genau enthalten ist</a></p></div></section>'''

    pakete = f'''<section class="sec sec--bg" id="pakete"><div class="wrap">
<div class="sec-head sec-head--row"><div><h2>Dein Marketing als Paket</h2><p>Mehrere Bausteine zum Paketpreis. Den Paketpreis bezahlst du einmalig, die Branche wählst du bei der Bestellung.</p></div>
<a class="link-arrow" href="/pakete/">Pakete vergleichen</a></div>
{paket_cards()}{rabatt_rule()}</div></section>'''

    camp = "".join(camp_card(P[s]) for s in KAMPAGNEN)
    kampagnen = f'''<section class="sec" id="kampagnen"><div class="wrap">
<div class="sec-head"><h2>Mehr Anfragen durch digitales Marketing</h2><p>Leadgenerierung ist ein Ablauf, kein einzelnes Produkt. So greifen die Bausteine ineinander:</p></div>
{FLOW}
<div class="grid g3">{camp}</div>
<div class="rule">{ico("i-shield")}<p>Wir liefern Kampagnen fachgerecht und messbar, garantieren aber keine bestimmte Anzahl Anfragen. Wir verkaufen keine Leads, die Anfragen kommen direkt zu dir. Werbebudgets zahlst du direkt an die Plattformen.</p></div>
<div class="cta-row" style="margin-top:24px"><a class="btn btn-secondary" href="/anfrage/?ziel=leads" data-track="cta_click">Leadgenerierung anfragen</a><a class="link-arrow" href="/leistungen/leadgenerierung/">So funktioniert Leadgenerierung</a></div></div></section>'''

    faq = HOME_FAQ
    vertrauen = f'''<section class="sec sec--bg" id="ablauf"><div class="wrap">
<div class="sec-head"><h2>So einfach bestellst du</h2><p>Ohne Login stöbern, im Kundenportal bestellen und den Stand verfolgen.</p></div>
<ol class="steps"><li><h3>Produkt wählen</h3><p>Im Katalog vergleichen und in den Warenkorb legen. Der Warenkorb bleibt gespeichert.</p></li>
<li><h3>Angaben machen und bestellen</h3><p>Konto erstellen oder anmelden, Rechnungsadresse ergänzen, Bestellübersicht prüfen und verbindlich bestellen.</p></li>
<li><h3>Umsetzung im Portal verfolgen</h3><p>Offerte und Rechnung kommen als PDF per E-Mail. Den Stand siehst du unter «Meine Aufträge».</p></li></ol>
</div></section>
<section class="sec-s"><div class="wrap split"><div><h2>Wer hinter vertriebsportal.ch steht</h2>
<p class="mut">vertriebsportal.ch ist ein Angebot der Esche Consulting GmbH mit Sitz in Vaduz. Wir arbeiten für Unternehmen in der Schweiz und in Liechtenstein, per Telefon, Video und über das Kundenportal.</p>
<div class="op"><dl><dt>Betreiberin</dt><dd>Esche Consulting GmbH</dd><dt>Sitz</dt><dd>Städtle 35, 9490 Vaduz, Liechtenstein</dd>
<dt>Register</dt><dd>Handelsregister FL, FL-0002.747.099-3</dd><dt>Telefon</dt><dd><a href="tel:+4237987733">+423 798 77 33</a></dd>
<dt>E-Mail</dt><dd><a href="mailto:support@vertriebsportal.ch">support@vertriebsportal.ch</a></dd></dl></div>
<p class="note">Kundenreferenzen zeigen wir, sobald Kunden einer Veröffentlichung zugestimmt haben. Die Website-Beispiele oben sind Demo-Vorlagen.</p></div>
<div id="faq"><h2>Häufige Fragen</h2><div class="faq">{"".join(f'<details><summary>{e(q)}</summary><div class="fa"><p>{a}</p></div></details>' for q, a in faq)}</div></div></div></section>'''

    rat = "".join(f'''<a class="card rcard" href="/ratgeber/{a["slug"]}/"><span class="tag">{a["minutes"]} Min. Lesezeit</span><h3>{e(a["h1"])}</h3><p>{e(a["lead"])}</p><span class="link-arrow" style="margin-top:auto">Lesen</span></a>'''
                  for a in [ARTIKEL[1], ARTIKEL_SEO[0], ARTIKEL_SEO[3]])
    ratgeber = f'''<section class="sec-s sec--bg"><div class="wrap"><div class="sec-head sec-head--row"><div><h2>Ratgeber für KMU-Marketing</h2></div>
<a class="link-arrow" href="/ratgeber/">Alle Artikel</a></div><div class="grid g3">{rat}</div></div></section>'''

    body = hero + katalog + branchen + beispiele + pakete + kampagnen + vertrauen + final_cta() + ratgeber
    catalog_ld = {"@type": "OfferCatalog", "name": "Marketing-Produkte", "itemListElement": [
        {"@type": "Offer", "priceCurrency": "CHF", "price": str(p["price"]), "url": SITE + purl(p),
         "itemOffered": {"@type": "Service", "name": p["name"]}} for p in P.values()]}
    graph = [faq_ld(faq), {"@type": "WebPage", "@id": SITE + "/#webpage", "url": SITE + "/", "name": "Marketing & Webdesign für KMU Schweiz",
                           "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": ORG_ID}, "mainEntity": catalog_ld}]
    shell("/", "Marketing Schweiz für KMU: Websites, Ads & Leads | vertriebsportal.ch",
          "Marketing für Schweizer KMU: Websites ab CHF 350, Google Ads, Social Media, SEO und Leadgenerierung zum Festpreis in CHF. Digitales Marketing einfach online bestellen.",
          body, graph, mcta=MCTA)


FLOW = '''<ol class="flow"><li><b>Website oder Landingpage</b><p>Ein klares Angebot und ein einfacher Weg zur Anfrage.</p></li>
<li><b>Werbung</b><p>Google Ads und Social Ads bringen passende Besucher.</p></li>
<li><b>Tracking</b><p>Messen, welcher Kanal Anfragen bringt.</p></li>
<li><b>Qualifizierte Anfrage</b><p>Formularfragen zeigen, wer wirklich passt.</p></li>
<li><b>Follow-up und Vertrieb</b><p>Schnell nachfassen, per E-Mail-Funnel und Rückruf.</p></li></ol>'''

HOME_FAQ = [
    ("Wie läuft eine Bestellung ab?", "Du wählst Produkte im Katalog, legst sie in den Warenkorb und schliesst die Bestellung im Kundenportal ab. Danach erhältst du Offerte und Rechnung als PDF per E-Mail und siehst den Stand unter «Meine Aufträge»."),
    ("Was ist im Preis enthalten?", "Jede Produktseite zeigt, was enthalten ist und was nicht. Alle Preise verstehen sich in CHF zuzüglich MWST. Werbebudgets bei Google oder Meta, Domain und Hosting sind nicht enthalten, sofern nicht anders angegeben."),
    ("Wie bezahle ich?", "Per Rechnung nach deiner verbindlichen Bestellung. Eine Vorauszahlung oder ein Guthaben brauchst du nicht."),
    ("Gibt es einen Rabatt?", "Bei deiner ersten Bestellung erhältst du 20% Neukundenrabatt. Ausgenommen ist der Website-Start 2027, der bereits ein Aktionspreis ist. Der Rabatt wird automatisch in der Bestellübersicht berechnet."),
    ("Kann ich Korrekturen anbringen?", "Ja. Du prüfst Entwürfe und meldest Änderungswünsche. Spätere neue Wünsche, die über den vereinbarten Umfang hinausgehen, offerieren wir separat."),
    ("Wer kümmert sich um Hosting und Domain?", "Die Domain läuft auf deinen Namen. Beim Hosting beraten wir dich und richten es auf Wunsch gegen Offerte ein. Nach der Übergabe bist du für den Betrieb verantwortlich, sofern keine Betreuung vereinbart ist."),
    ("Garantiert ihr Anfragen oder Rankings?", "Nein. Wir liefern fachgerecht und messbar. Wie viele Anfragen, Aufträge oder welche Google-Platzierungen entstehen, hängt von Angebot, Markt, Budget und Plattformen ab. Details stehen in den <a href=\"/rechtliche-hinweise/\">rechtlichen Hinweisen</a>."),
    ("Für wen ist das Angebot?", "Ausschliesslich für Unternehmen, Selbständige und Organisationen in der Schweiz und in Liechtenstein."),
]


def paket_cards():
    out = ""
    for s in PAKETE:
        p = P[s]
        neu = round(p["price"] * 0.8)
        parts = "".join(f'<li><span>{e(n)}</span><span class="tnum">{chf(v)}</span></li>' for n, v in p["teile"])
        badge = '<span class="pk-badge">Unsere Empfehlung</span>' if p.get("empfohlen") else ""
        out += f'''<article class="card pk{" pk--rec" if p.get("empfohlen") else ""}">{badge}<h3><a href="{purl(p)}" style="color:inherit;text-decoration:none">{e(p["name"].replace("Paket ", ""))}</a></h3>
<p>{e(p["nutzen"])}</p><div class="pk-price tnum"><b>{chf(p["price"])}</b></div><p class="pk-new tnum">{chf(neu)} bei deiner ersten Bestellung (−20%)</p>
<ul class="parts">{parts}</ul><a class="btn {"btn-primary" if p.get("empfohlen") else "btn-secondary"} btn-block" href="{purl(p)}" data-track="select_item" data-label="{e(p["name"])}">Paket wählen</a></article>'''
    return f'<div class="grid g3">{out}</div>'


def rabatt_rule():
    return f'''<div class="rule">{ico("i-tag")}<p><b>So funktioniert der Neukundenrabatt:</b> Auf deine erste Bestellung erhältst du einmalig 20%, automatisch in der Bestellübersicht berechnet. Ausgenommen ist der Website-Start 2027 (Aktionspreis). Alle Preise in CHF zzgl. MWST, Werbebudgets, Domain und Hosting separat.</p></div>'''


def camp_card(p):
    incl = "".join(f"<li>{e(x)}</li>" for x in p["enthalten"])
    return f'''<article class="card"><span class="tag" style="align-self:flex-start;margin-bottom:12px">{e(p["laufzeit"])}</span>
<h3><a href="{purl(p)}" style="color:inherit;text-decoration:none">{e(p["name"])}</a></h3><p>{e(p["nutzen"])}</p><ul class="checks" style="font-size:15.5px;margin-bottom:12px">{incl}</ul>
<div class="card-foot">{price_html(p)}<a class="btn btn-secondary btn-s" href="{purl(p)}" data-track="select_item" data-label="{e(p["name"])}">Kampagne auswählen</a></div></article>'''


# ------------------------------------------------------------------ Produkte
def produkte_pages():
    sub = "".join(f'<a href="#{k["id"]}">{e(k["name"])}</a>' for k in KATEGORIEN) + '<a href="#ergaenzend">Beratung & Content</a><a href="#kampagnen">Kampagnen</a><a href="#pakete">Pakete</a>'

    def row(p):
        return f'''<div class="prow" data-buy><div><h3><a href="{purl(p)}">{e(p["name"])}</a>{' <span class="tag tag--warn">Aktion 2027</span>' if p.get("aktion") else ""}</h3><p>{e(p["nutzen"])}</p></div>
{price_html(p)}<div class="pr-act"><a class="btn btn-secondary btn-s" href="{purl(p)}">Details</a>{add_btn(p, "In den Warenkorb", "btn btn-primary btn-s") if not (p["cat"] == "paket") else f'<a class="btn btn-primary btn-s" href="{purl(p)}">Branche wählen</a>'}</div>
<div class="added" style="grid-column:1/-1"></div></div>'''
    cats = ""
    for k in KATEGORIEN:
        cats += f'''<section class="cat" id="{k["id"]}"><div class="cat-head"><span class="bi">{ico(k["icon"])}</span><div><h2>{e(k["name"])}</h2><p>{e(k["text"])} <a href="/leistungen/{k["leistung"]}/">Mehr zur Leistung</a></p></div></div>
{"".join(row(P[s]) for s in k["produkte"] if P[s]["kat"] == k["id"])}</section>'''
    cats += f'''<section class="cat" id="ergaenzend"><div class="cat-head"><span class="bi">{ico("i-chat")}</span><div><h2>Beratung & Content</h2><p>Ergänzende Leistungen, abgerechnet pro Stunde oder pro Beitrag.</p></div></div>
{row(P["marketing-beratung"])}{row(P["content-erstellung"])}</section>
<section class="cat" id="kampagnen"><div class="cat-head"><span class="bi">{ico("i-camp")}</span><div><h2>Kampagnen</h2><p>Mit fester Laufzeit und festem Preis. Werbebudget separat. <a href="/leistungen/leadgenerierung/">Mehr zur Leadgenerierung</a></p></div></div>
{"".join(row(P[s]) for s in KAMPAGNEN)}</section>
<section class="cat" id="pakete"><div class="cat-head"><span class="bi">{ico("i-layers")}</span><div><h2>Pakete</h2><p>Mehrere Bausteine zum Paketpreis, passend zu deiner Branche. <a href="/pakete/">Pakete vergleichen</a></p></div></div>
{"".join(row(P[s]) for s in PAKETE)}</section>'''
    body = (page_hero([("Startseite", "/"), ("Produkte", "/produkte/")], "Marketing-Produkte zum Festpreis",
                      "Websites, Google Ads, Social Media, Grafik, SEO und Video. Ohne Login vergleichen, in den Warenkorb legen und im Kundenportal bestellen.",
                      extra='<p class="ph-meta">Alle Preise in CHF zzgl. MWST · 20% Neukundenrabatt auf die erste Bestellung (nicht auf den Website-Start) · Werbebudgets separat</p>', ctas=False)
            + f'<nav class="subnav" aria-label="Kategorien"><div class="wrap">{sub}</div></nav>'
            + f'<div class="wrap" data-list="Produktkatalog">{cats}</div>'
            + '<section class="sec-s"><div class="wrap"><div class="rule">' + ico("i-chat") + '<p>Nichts Passendes dabei oder ein grösseres Vorhaben? <a href="/anfrage/">Beschreibe dein Projekt</a>, du erhältst eine Offerte.</p></div></div></section>')
    items = [{"@type": "ListItem", "position": i + 1, "url": SITE + purl(p), "name": p["name"]} for i, p in enumerate(P.values())]
    shell("/produkte/", "Marketing-Produkte für KMU zum Festpreis | vertriebsportal.ch",
          "Alle Marketing-Produkte mit Preisen in CHF: Website ab CHF 350, Landingpage, Google Ads Setup, Social Media Ads, Grafik, SEO, Video, Kampagnen und Pakete.",
          body, [crumbs_ld([("Startseite", "/"), ("Produkte", "/produkte/")]), {"@type": "ItemList", "itemListElement": items}], "produkte")

    kat_name = {k["id"]: k["name"] for k in KATEGORIEN}
    kat_name.update(kampagnen="Kampagnen", pakete="Pakete", beratung="Beratung & Content")
    for p in P.values():
        path = purl(p)
        cr = [("Startseite", "/"), ("Produkte", "/produkte/"), (p["name"], path)]
        if p["cat"] == "paket":
            opts = "".join(f"<option>{e(b)}</option>" for b in PAKET_BRANCHEN)
            sel = f'''<div class="field"><label for="branche">Deine Branche <span class="req" aria-hidden="true">*</span></label>
<select id="branche" name="branche" required aria-describedby="branche-err"><option value="">Bitte wählen</option>{opts}</select><span class="err" id="branche-err" hidden>Bitte wähle deine Branche.</span></div>'''
        elif p.get("qty"):
            sel = f'<div class="field"><label for="qty">{e(p["qty_label"])}</label><div class="qty"><input id="qty" name="qty" type="number" min="1" max="99" value="1" inputmode="numeric"></div></div>'
        else:
            sel = ""
        disc = "Kein zusätzlicher Neukundenrabatt (Aktionspreis)." if p["noDiscount"] else f"Bei deiner ersten Bestellung: {chf(round(p['price'] * 0.8))} (−20%)."
        buy = f'''<aside class="buy" id="kaufen" data-buy data-view-item="{p["pid"]}" data-price="{p["price"]}" data-name="{e(p["name"])}" aria-label="Bestellen">
<div class="buy-price tnum"><b>{chf(p["price"])}</b><span>{e(unit_txt(p))}, zzgl. MWST</span></div>
<p class="buy-sub">{e(disc)}</p>{sel}{add_btn(p, "In den Warenkorb", "btn btn-primary btn-block")}
<div class="added" tabindex="-1"></div>
<ul class="buy-notes"><li>Bestellung erst nach Prüfung der Bestellübersicht im Kundenportal verbindlich</li><li>Bezahlung per Rechnung, keine Vorauszahlung</li>
{"<li>Werbebudget zahlst du direkt an die Plattform</li>" if p["cat"] == "kampagne" or "Ads" in p["name"] else ""}<li><a href="/anfrage/?produkt={e(p["name"])}">Fragen zum Produkt? Anfrage senden</a></li></ul></aside>'''
        extra = f'<p class="ph-who">{e(kat_name.get(p["kat"], ""))}{" · Laufzeit " + e(p["laufzeit"]) if p.get("laufzeit") else ""}{" · Aktion 2027" if p.get("aktion") else ""}</p>'
        parts = ""
        if p.get("teile"):
            parts = "<h3>Zusammensetzung des Paketpreises</h3><ul class='plist'>" + "".join(f"<li><span>{e(n)}</span><span class='price tnum'>{chf(v)}</span></li>" for n, v in p["teile"]) + f"<li><span><b>Paketpreis</b></span><span class='price tnum'>{chf(p['price'])}</span></li></ul>"
        incl = "".join(f"<li>{e(x)}</li>" for x in p["enthalten"])
        nicht = "".join(f"<li>{e(x)}</li>" for x in p["nicht"])
        vd = "".join(f"<li>{e(x)}</li>" for x in p["von_dir"])
        leist = next((k["leistung"] for k in KATEGORIEN if k["id"] == p["kat"]), "leadgenerierung" if p["kat"] == "kampagnen" else ("marketing-beratung" if p["kat"] == "beratung" else "online-marketing"))
        lname = next(l["name"] for l in LEISTUNGEN if l["slug"] == leist)
        sib = [s for s in P if s != p["slug"] and (P[s]["kat"] == p["kat"] or s in LEISTUNG_PRODUKTE.get(leist, []))][:3]
        if len(sib) < 3:
            sib += [s for s in ("landingpage", "google-ads-setup", "grafikdesign-paket", "paket-sichtbar") if s != p["slug"] and s not in sib][:3 - len(sib)]
        body = (page_hero(cr, p["name"], p["lead"], buy, extra, ctas=False)
                + f'''<section class="sec-s"><div class="wrap grid g2" style="gap:48px">
<div><h2>Das ist enthalten</h2><ul class="checks">{incl}</ul>{parts}</div>
<div><h2>Nicht enthalten</h2><ul class="checks checks--no">{nicht}</ul>
<h2 style="margin-top:32px">Was wir von dir brauchen</h2><ul class="checks">{vd}</ul></div></div></section>
<section class="sec-s sec--bg"><div class="wrap"><h2>So geht es weiter</h2><ol class="steps">
<li><h3>In den Warenkorb</h3><p>Der Warenkorb bleibt gespeichert, auch wenn du dich erst anmelden oder registrieren musst.</p></li>
<li><h3>Bestellung abschliessen</h3><p>Im Kundenportal prüfst du Preise, MWST und Rabatt und bestellst verbindlich.</p></li>
<li><h3>Umsetzung</h3><p>Wir melden uns, klären die Details und setzen um. Den Stand siehst du im Portal.</p></li></ol>
<p class="note">Mehr zum Thema: <a href="/leistungen/{leist}/">{e(lname)}</a></p></div></section>'''
                + faq_html(p["faq"], "Fragen zum Produkt")
                + products_block(sib, "Passt dazu") + final_cta())
        offer = {"@type": "Offer", "price": str(p["price"]), "priceCurrency": "CHF", "url": SITE + path, "availability": "https://schema.org/InStock",
                 "priceSpecification": {"@type": "UnitPriceSpecification", "price": str(p["price"]), "priceCurrency": "CHF", "valueAddedTaxIncluded": False}}
        graph = [crumbs_ld(cr), {"@type": "Service", "name": p["name"], "description": p["nutzen"], "provider": {"@id": ORG_ID},
                                 "areaServed": ["CH", "LI"], "url": SITE + path, "offers": offer}]
        if p["faq"]:
            graph.append(faq_ld(p["faq"]))
        mc = '<a class="btn btn-primary" href="#kaufen">Bestellen · ' + chf(p["price"]) + '</a>'
        shell(path, f"{p['name']} – {chf(p['price'])} {unit_txt(p)} | vertriebsportal.ch",
              f"{p['nutzen']} {chf(p['price'])} {unit_txt(p)}, zzgl. MWST. Für KMU in der Schweiz und Liechtenstein, online bestellen.",
              body, graph, "produkte", mcta=mc)


def pakete_page():
    rows = [("Website-Vorlage für deine Branche", [1, 1, 1]), ("Grafikdesign-Paket", [1, 1, 1]), ("Google Ads Setup", [0, 1, 0]),
            ("Social Media Ads Setup", [0, 1, 0]), ("SEO-Check & Optimierung", [0, 0, 1]), ("Wachstums-Kampagne (8 Wochen)", [0, 0, 1])]
    th = "".join(f"<th scope='col'>{e(P[s]['name'].replace('Paket ', ''))}</th>" for s in PAKETE)
    tr = "".join("<tr><th scope='row'>" + e(n) + "</th>" + "".join("<td class='y'>✓<span class='sr'>enthalten</span></td>" if v else "<td class='n'>–<span class='sr'>nicht enthalten</span></td>" for v in vs) + "</tr>" for n, vs in rows)
    tr += "<tr><th scope='row'>Preis</th>" + "".join(f"<td class='tnum'><b>{chf(P[s]['price'])}</b></td>" for s in PAKETE) + "</tr>"
    tr += "<tr><th scope='row'>Erste Bestellung (−20%)</th>" + "".join(f"<td class='tnum'>{chf(round(P[s]['price'] * 0.8))}</td>" for s in PAKETE) + "</tr>"
    ws = P["website-start"]
    body = (page_hero([("Startseite", "/"), ("Pakete", "/pakete/")], "Marketing-Pakete und Kampagnen",
                      "Kombiniere Website, Grafik und Werbung zum Paketpreis, oder wähle eine Kampagne mit fester Laufzeit. Alle Preise transparent in CHF.", ctas=False)
            + f'<section class="sec-s"><div class="wrap">{paket_cards()}{rabatt_rule()}</div></section>'
            + f'<section class="sec-s sec--bg"><div class="wrap"><h2>Pakete im Vergleich</h2><div class="tbl-wrap"><table class="cmp"><thead><tr><th scope="col">Leistung</th>{th}</tr></thead><tbody>{tr}</tbody></table></div></div></section>'
            + f'''<section class="sec-s"><div class="wrap"><div class="sec-head"><h2>Kampagnen mit fester Laufzeit</h2><p>Für mehr Anfragen über einen klar definierten Zeitraum. Werbebudget separat.</p></div>{FLOW}<div class="grid g3">{"".join(camp_card(P[s]) for s in KAMPAGNEN)}</div></div></section>
<section class="sec-s sec--bg"><div class="wrap split"><div><span class="tag tag--warn">Aktion 2027</span><h2 style="margin-top:12px">{e(ws["name"])}</h2><p class="mut">{e(ws["lead"])}</p></div>
<div class="card"><div class="price tnum" style="font-size:28px">{chf(ws["price"])} <small>einmalig, zzgl. MWST</small></div><ul class="checks" style="margin:16px 0">{"".join(f"<li>{e(x)}</li>" for x in ws["enthalten"])}</ul>
<a class="btn btn-primary" href="{purl(ws)}">Website-Start ansehen</a></div></div></section>''' + final_cta())
    shell("/pakete/", "Marketing-Pakete und Kampagnen für KMU | vertriebsportal.ch",
          "Marketing-Pakete ab CHF 1’240 und Kampagnen ab CHF 890 für KMU: Website, Grafik, Google Ads, Social Ads und SEO kombiniert. Preise in CHF, 20% Neukundenrabatt.",
          body, [crumbs_ld([("Startseite", "/"), ("Pakete", "/pakete/")])], "pakete")


def anfrage_page():
    br = "".join(f"<option>{e(b)}</option>" for b in PAKET_BRANCHEN)
    ziele = [("website", "Neue Website"), ("leads", "Mehr Anfragen / Leads"), ("marketing", "Marketing & Werbung"), ("vertrieb", "Vertrieb digitalisieren")]
    chips = "".join(f'<label><input type="checkbox" name="ziel" value="{v}">{e(n)}</label>' for v, n in ziele)
    budgets = "".join(f"<option>{b}</option>" for b in ["unter CHF 1’000", "CHF 1’000 – 2’500", "CHF 2’500 – 5’000", "CHF 5’000 – 10’000", "über CHF 10’000", "Noch offen"])
    form = f'''<div class="form-card"><div class="msg msg--ok" id="anfrage-ok" tabindex="-1" hidden><b>Danke, deine Anfrage ist bei uns eingegangen.</b><br>Wir melden uns in der Regel innert eines Arbeitstages persönlich bei dir.</div>
<form id="anfrage-form" novalidate><div class="msg msg--err" id="anfrage-err" tabindex="-1" role="alert" hidden></div>
<div class="frow"><div class="field"><label for="f-firma">Unternehmen <span class="req" aria-hidden="true">*</span></label><input id="f-firma" name="firma" autocomplete="organization" data-required maxlength="120" aria-describedby="f-firma-err"><span class="err" id="f-firma-err" hidden>Bitte gib dein Unternehmen an.</span></div>
<div class="field"><label for="f-name">Name <span class="req" aria-hidden="true">*</span></label><input id="f-name" name="name" autocomplete="name" data-required maxlength="120" aria-describedby="f-name-err"><span class="err" id="f-name-err" hidden>Bitte gib deinen Namen an.</span></div></div>
<div class="frow"><div class="field"><label for="f-email">Geschäftliche E-Mail <span class="req" aria-hidden="true">*</span></label><input id="f-email" name="email" type="email" autocomplete="email" data-required maxlength="160" aria-describedby="f-email-err"><span class="err" id="f-email-err" hidden>Bitte gib eine gültige E-Mail-Adresse an.</span></div>
<div class="field"><label for="f-tel">Telefon <span class="hint">(optional)</span></label><input id="f-tel" name="telefon" type="tel" autocomplete="tel" maxlength="40"></div></div>
<div class="frow"><div class="field"><label for="f-branche">Branche</label><select id="f-branche" name="branche"><option value="">Bitte wählen</option>{br}</select></div>
<div class="field"><label for="f-int">Interesse an Leistung <span class="hint">(optional)</span></label><input id="f-int" name="interesse" maxlength="120" placeholder="z. B. Website, Google Ads, Kampagne"></div></div>
<fieldset class="field" style="border:0;padding:0;margin:0 0 16px"><legend class="lbl" style="margin-bottom:6px">Dein Ziel</legend><div class="chips">{chips}</div></fieldset>
<div class="field"><label for="f-budget">Budgetrahmen <span class="hint">(optional)</span></label><select id="f-budget" name="budget"><option value="">Keine Angabe</option>{budgets}</select></div>
<div class="field"><label for="f-text">Beschreibung <span class="hint">(optional)</span></label><textarea id="f-text" name="beschreibung" maxlength="3000" placeholder="Was möchtest du erreichen? Gibt es eine bestehende Website?"></textarea></div>
<div class="hp" aria-hidden="true"><label for="f-web">Website</label><input id="f-web" name="website" tabindex="-1" autocomplete="off"></div>
<p class="small mut">Wir verwenden deine Angaben nur, um deine Anfrage zu beantworten. Mehr dazu in der <a href="/datenschutz/">Datenschutzerklärung</a>. Keine Werbe-E-Mails ohne deine Zustimmung.</p>
<button class="btn btn-primary" type="submit">Anfrage senden</button></form></div>'''
    side = '''<div class="side-box"><h2>Was danach passiert</h2><ul><li>Wir lesen deine Anfrage persönlich.</li><li>Wir melden uns per E-Mail oder Telefon und klären offene Punkte.</li><li>Du erhältst eine Offerte. Verbindlich wird es erst, wenn du zustimmst.</li></ul>
<h2 style="margin-top:24px">Direkter Kontakt</h2><p class="mut" style="margin:0">Esche Consulting GmbH<br>Städtle 35, 9490 Vaduz<br><a href="tel:+4237987733">+423 798 77 33</a><br><a href="mailto:support@vertriebsportal.ch">support@vertriebsportal.ch</a></p></div>'''
    body = (page_hero([("Startseite", "/"), ("Projektanfrage", "/anfrage/")], "Individuelles Projekt anfragen",
                      "Website, Marketing, Neukundengewinnung oder Vertrieb: Beschreibe kurz dein Vorhaben. Pflicht sind nur Unternehmen, Name und E-Mail.", ctas=False)
            + f'<section class="sec-s"><div class="wrap split split--form">{form}{side}</div></section>')
    shell("/anfrage/", "Projektanfrage für Website und Marketing | vertriebsportal.ch",
          "Individuelles Projekt für Website, Online-Marketing, Leadgenerierung oder Vertrieb anfragen. Unverbindlich, persönliche Antwort, Offerte in CHF.",
          body, [crumbs_ld([("Startseite", "/"), ("Projektanfrage", "/anfrage/")])], "")


# ------------------------------------------------------------------ Branchen
def branchen_pages():
    ex_by = {x["slug"]: x for x in BEISPIELE}
    for b in BRANCHEN:
        path = f"/branchen/{b['slug']}/"
        cr = [("Startseite", "/"), ("Branchen", "/branchen/"), (b["name"], path)]
        ex = ex_by.get(b["slug"]) or (BEISPIELE[0] | {"ms": b["ms"], "titel": b["name"]} if b.get("ms") else None)
        if b["slug"] == "handwerk":
            ex = BEISPIELE[0]
        side = devices(ex, b["c"]) if ex else ""
        pains = "".join(f'<li><h3>{e(t)}</h3><p>{e(p)}</p></li>' for t, p in b["pains"])
        lmap = {l["slug"]: l for l in LEISTUNGEN}
        builds = "".join(f'''<article class="card"><span class="bi" style="width:44px;height:44px;border-radius:6px;display:flex;align-items:center;justify-content:center;background:color-mix(in srgb,{b["c"]} 11%,#fff);color:{b["c"]};margin-bottom:16px">{ico(i)}</span>
<h3>{e(t)}</h3><p>{e(p)}</p>{f'<a class="link-arrow" style="margin-top:auto" href="/leistungen/{l}/">{e(lmap[l]["name"])}</a>' if l else ""}</article>''' for i, t, p, l in b["builds"])
        slugs = []
        for _, _, _, l in b["builds"]:
            for s in LEISTUNG_PRODUKTE.get(l or "", [])[:1]:
                if s not in slugs:
                    slugs.append(s)
        if "website-start" not in slugs:
            slugs.insert(0, "website-start")
        slugs = slugs[:3]
        vb = {"praxis": "Praxis"}.get(b["slug"]) or (ex["vbranche"] if ex and ex.get("vbranche") else None) or next((x for x in PAKET_BRANCHEN if x.split()[0] in b["name"]), "Andere Branche")
        pk0 = P["website-start"]
        offer = f'''<section class="sec-s"><div class="wrap split"><div><span class="tag tag--warn">Aktion 2027</span><h2 style="margin-top:12px">Website für {e(b["name"])} ab {chf(pk0["price"])}</h2>
<p class="mut">Einseitige Website auf Basis {"unserer Vorlage für " + e(b["name"]) if b.get("ms") else "einer passenden Branchen-Vorlage"}, angepasst mit deinem Logo, deinen Farben, Texten und Kontaktdaten. Einmalig, ohne Abo, zzgl. MWST. Domain und Hosting separat.</p></div>
<div class="card" data-buy><div class="price tnum" style="font-size:26px">{chf(pk0["price"])} <small>einmalig</small></div><ul class="checks" style="margin:12px 0 16px">{"".join(f"<li>{e(x)}</li>" for x in pk0["enthalten"][:4])}</ul>
<div class="cta-row">{add_btn(pk0, "Diese Website auswählen", "btn btn-primary", vb)}<a class="btn btn-secondary" href="{purl(pk0)}">Details</a></div><div class="added" tabindex="-1"></div></div></div></section>'''
        others = [x for x in BRANCHEN if x["slug"] != b["slug"]]
        year = ""
        if b.get("year"):
            lis = "".join(f'<li><b>{e(q)}</b><h3>{e(t)}</h3><p>{e(p)}</p></li>' for q, t, p in b["year"])
            year = f'''<section class="sec-s"><div class="wrap"><div class="sec-head"><h2>Dein Marketing-Jahr 2027</h2><p>Jede Branche hat ihre Saison. Mehr dazu im <a href="/ratgeber/marketing-kalender-2027/">Marketing-Kalender 2027</a>.</p></div><ol class="year">{lis}</ol></div></section>'''
        body = (page_hero(cr, b["h1"], b["lead"], side, f'<p class="ph-who">Für {e(b["who"])}</p>')
                + f'<section class="sec-s"><div class="wrap"><h2>Worauf es ankommt</h2><ul class="pains" style="--c:{b["c"]}">{pains}</ul></div></section>'
                + f'<section class="sec-s sec--bg"><div class="wrap"><div class="sec-head"><h2>Was wir für dich umsetzen</h2><p>Du bestellst zum Festpreis oder beschreibst dein Vorhaben und erhältst eine Offerte.</p></div><div class="grid g4">{builds}</div></div></section>'
                + offer + year + products_block(slugs, "Passende Produkte mit Preis")
                + faq_html(b["faq"], f"Fragen aus der Branche {b['name']}")
                + rel_links("Weitere Branchen", [(x["name"], f"/branchen/{x['slug']}/", x["icon"]) for x in others], True)
                + final_cta())
        graph = [crumbs_ld(cr), faq_ld(b["faq"]), {"@type": "Service", "name": b["h1"], "serviceType": "Website und Online-Marketing",
                                                    "description": b["desc"], "provider": {"@id": ORG_ID}, "url": SITE + path, "areaServed": ["CH", "LI"],
                                                    "audience": {"@type": "BusinessAudience", "name": b["who"]}}]
        shell(path, b["title"], b["desc"], body, graph, "branchen", mcta=MCTA)

    cards = "".join(f'''<a class="card" href="/branchen/{b["slug"]}/" style="--c:{b["c"]}"><span class="bi" style="width:44px;height:44px;border-radius:6px;display:flex;align-items:center;justify-content:center;background:color-mix(in srgb,{b["c"]} 11%,#fff);color:{b["c"]};margin-bottom:16px">{ico(b["icon"])}</span>
<h2 style="font-size:21px">{e(b["name"])}</h2><p>{e(b["who"])}</p><span class="link-arrow" style="margin-top:auto">Lösungen ansehen</span></a>''' for b in BRANCHEN)
    body = (page_hero([("Startseite", "/"), ("Branchen", "/branchen/")], "Marketinglösungen für deine Branche",
                      "Jede Branche hat eigene Kunden, Saisons und Regeln. Wähle deine Branche und sieh, welche Websites, Kampagnen und Grafiken zu dir passen.")
            + f'<section class="sec-s"><div class="wrap"><div class="grid g3">{cards}</div><p class="note">Deine Branche ist nicht dabei? <a href="/anfrage/">Beschreibe dein Projekt</a>, du erhältst eine Offerte.</p></div></section>' + final_cta())
    shell("/branchen/", "Marketing und Website nach Branche | vertriebsportal.ch",
          "Websites, Kampagnen und Grafiken für Handwerk, Malerbetriebe, Coiffeur, Gastronomie, Kosmetik, Autohandel, Autogaragen, Praxen, Immobilien und mehr.",
          body, [crumbs_ld([("Startseite", "/"), ("Branchen", "/branchen/")])], "branchen")


# ------------------------------------------------------------------ Leistungen
def ratgeber_block(arts, title="Ratgeber zum Thema"):
    if not arts:
        return ""
    cards = "".join(f'''<a class="card" href="/ratgeber/{a["slug"]}/"><span class="tag" style="align-self:flex-start;margin-bottom:12px">{a["minutes"]} Min. Lesezeit</span><h3>{e(a["h1"])}</h3><span class="link-arrow" style="margin-top:auto">Lesen</span></a>''' for a in arts[:6])
    return f'<section class="sec-s sec--bg"><div class="wrap"><div class="sec-head"><h2>{e(title)}</h2></div><div class="grid g3">{cards}</div></div></section>'


def leistungen_pages():
    for l in LEISTUNGEN:
        path = f"/leistungen/{l['slug']}/"
        cr = [("Startseite", "/"), ("Marketing & Vertrieb", "/leistungen/"), (l["name"], path)]
        incl = "".join(f"<li>{e(x)}</li>" for x in l["incl"])
        prices = "".join(f'<li><span><b>{e(n)}</b><small>{e(d)}</small></span><span class="price tnum">{e(p)}</span></li>' for n, d, p in l["prices"])
        secs = "".join(f"<h3>{e(t)}</h3><p>{p}</p>" for t, p in l["sections"])
        others = [x for x in LEISTUNGEN if x["slug"] != l["slug"]]
        cta_extra = ""
        if l["slug"] == "leadgenerierung":
            cta_extra = '<div class="cta-row"><a class="btn btn-primary" href="/anfrage/?ziel=leads" data-track="cta_click">Leadgenerierung anfragen</a><a class="btn btn-secondary" href="/produkte/#kampagnen">Kampagnen ansehen</a></div>'
        body = (page_hero(cr, l["h1"], l["lead"], "", cta_extra, ctas=not cta_extra)
                + f'''<section class="sec-s"><div class="wrap grid g2" style="gap:48px">
<div><h2>Das ist enthalten</h2><ul class="checks">{incl}</ul></div>
<div><h2>Preise</h2><ul class="plist">{prices}</ul><p class="note">Alle Preise in CHF zzgl. MWST. Werbebudgets bei Google oder Meta sind nicht enthalten. Bei der ersten Bestellung erhältst du 20% Rabatt (nicht auf den Website-Start).</p></div>
</div></section>
<section class="sec-s sec--bg"><div class="wrap"><div class="prose"><h2>Gut zu wissen</h2>{secs}<p class="note">Stand: Dezember 2026 · Verantwortlich: Esche Consulting GmbH, Vaduz</p></div></div></section>'''
                + products_block(LEISTUNG_PRODUKTE.get(l["slug"], [])[:3], "Direkt bestellen")
                + faq_html(l["faq"])
                + ratgeber_block([a for a in ARTIKEL if a["leistung"] == l["slug"] or CL[a["cluster"]]["leistung"] == l["slug"]])
                + rel_links("Für deine Branche", [(b["name"], f"/branchen/{b['slug']}/", b["icon"]) for b in BRANCHEN])
                + rel_links("Weitere Leistungen", [(x["name"], f"/leistungen/{x['slug']}/", x["icon"]) for x in others], True)
                + final_cta())
        offers = [{"@type": "Offer", "name": n, "description": d, "priceCurrency": "CHF", "price": re.sub(r"[^\d]", "", p)}
                  for n, d, p in l["prices"] if re.search(r"\d", p) and not p.startswith("ab")]
        graph = [crumbs_ld(cr), faq_ld(l["faq"]), {"@type": "Service", "name": l["name"], "description": l["desc"], "provider": {"@id": ORG_ID},
                                                    "url": SITE + path, "areaServed": ["CH", "LI"], "offers": offers}]
        shell(path, l["title"], l["desc"], body, graph, "leistungen")

    cards = "".join(f'''<a class="card" href="/leistungen/{l["slug"]}/"><span class="tag" style="align-self:flex-start;margin-bottom:12px">{e(l["short"])}</span><h2 style="font-size:21px">{e(l["name"])}</h2><p>{e(l["lead"])}</p><span class="link-arrow" style="margin-top:auto">Mehr erfahren</span></a>''' for l in LEISTUNGEN)
    body = (page_hero([("Startseite", "/"), ("Marketing & Vertrieb", "/leistungen/")], "Marketing und Vertrieb für KMU",
                      "Von der Website über Google Ads und Social Media bis zur Leadgenerierung: Leistungen zum Festpreis oder als individuelles Projekt.")
            + f'<section class="sec-s"><div class="wrap"><div class="grid g3">{cards}</div></div></section>'
            + f'<section class="sec-s sec--bg"><div class="wrap"><div class="sec-head"><h2>Wie Marketing und Vertrieb zusammenspielen</h2><p>Gute Werbung bringt Interessenten. Ein geordnetes Nachfassen macht daraus Aufträge.</p></div>{FLOW}</div></section>'
            + final_cta())
    shell("/leistungen/", "Online-Marketing und Leadgenerierung für KMU | vertriebsportal.ch",
          "Leistungen für KMU in der Schweiz und Liechtenstein: Website erstellen lassen, Google Ads, Social Media Werbung, SEO, Grafik, Beratung und Leadgenerierung zu Festpreisen.",
          body, [crumbs_ld([("Startseite", "/"), ("Marketing & Vertrieb", "/leistungen/")])], "leistungen")


# ------------------------------------------------------------------ Ratgeber, Region, Recht
def ratgeber_pages():
    for a in ARTIKEL:
        path = f"/ratgeber/{a['slug']}/"
        cr = [("Startseite", "/"), ("Ratgeber", "/ratgeber/"), (a["h1"], path)]
        heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', a["body"])
        toc = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in heads)
        others = [x for x in ARTIKEL if x["slug"] != a["slug"] and x["cluster"] == a["cluster"]]
        others += [x for x in ARTIKEL if x["slug"] != a["slug"] and x not in others][:max(0, 6 - len(others))]
        lz = next(x for x in LEISTUNGEN if x["slug"] == a["leistung"])
        cl = CL[a["cluster"]]
        kurz = f'<aside class="kurz" aria-label="Kurz gesagt"><p class="kurz-h">Kurz gesagt</p><p>{e(a["kurz"])}</p></aside>' if a["kurz"] else ""
        hub = (f'<aside class="hub-box"><div><span class="small mut">Passende Leistung</span><p class="hub-t">{e(lz["name"])}</p>'
               f'<p class="mut" style="margin:0">{e(lz["short"])}</p></div><a class="btn btn-secondary btn-s" href="/leistungen/{lz["slug"]}/">Zur Leistung</a></aside>')
        meta = f'<p class="ph-who"><a href="/ratgeber/#{cl["id"]}">{e(cl["name"])}</a> · {a["minutes"]} Minuten Lesezeit · Aktualisiert: Dezember 2026 · Redaktion vertriebsportal.ch</p>'
        body = (page_hero(cr, a["h1"], a["lead"], "", meta, ctas=False)
                + f'<section class="sec-s"><div class="wrap"><article class="prose">{kurz}<nav class="toc" aria-label="Inhalt"><p>Inhalt</p><ol>{toc}</ol></nav>{a["body"]}{hub}</article></div></section>'
                + faq_html(a["faq"])
                + (products_block(a["produkte"], "Passende Produkte zum Festpreis") if a["produkte"] else "")
                + rel_links("Weiterlesen", [(x["h1"], f"/ratgeber/{x['slug']}/", x["icon"]) for x in others[:6]] + [("Marketing-Glossar", GLOSSAR_PATH, "i-doc")], True)
                + final_cta())
        graph = [crumbs_ld(cr), faq_ld(a["faq"]), {"@type": "Article", "headline": a["h1"], "description": a["desc"], "inLanguage": "de-CH",
                                                    "datePublished": "2026-12-07" if a in A_ALT else ("2026-12-13" if a in ARTIKEL_NEU else TODAY), "dateModified": TODAY,
                                                    "articleSection": cl["name"],
                                                    "mainEntityOfPage": SITE + path, "image": SITE + "/og-image.png", "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}}]
        shell(path, a["title"], a["desc"], body, graph, "ratgeber", "article")
    jump = "".join(f'<a href="#{c["id"]}">{e(c["name"])}</a>' for c in CLUSTER) + f'<a href="{GLOSSAR_PATH}">Glossar</a>'
    secs = ""
    for i, c in enumerate(CLUSTER):
        arts = [a for a in ARTIKEL if a["cluster"] == c["id"]]
        lz = next(x for x in LEISTUNGEN if x["slug"] == c["leistung"])
        cards = "".join(f'''<a class="card" href="/ratgeber/{a["slug"]}/"><span class="tag" style="align-self:flex-start;margin-bottom:12px">{a["minutes"]} Min. Lesezeit</span><h3>{e(a["h1"])}</h3><p>{e(a["lead"])}</p><span class="link-arrow" style="margin-top:auto">Lesen</span></a>''' for a in arts)
        secs += f'''<section class="sec-s{" sec--bg" if i % 2 else ""}" id="{c["id"]}"><div class="wrap"><div class="sec-head sec-head--row"><div><h2>{e(c["name"])}</h2><p>{e(c["text"])}</p></div>
<a class="link-arrow" href="/leistungen/{lz["slug"]}/">{e(lz["name"])}</a></div><div class="grid g3">{cards}</div></div></section>'''
    body = (page_hero([("Startseite", "/"), ("Ratgeber", "/ratgeber/")], "Ratgeber für Marketing, Websites und Leads in der Schweiz",
                      "Praktisches Wissen für KMU: Website-Kosten, Google Ads, Sichtbarkeit bei Google und in KI-Antworten, Leadgenerierung, Vertrieb und KI im Marketing.", ctas=False)
            + f'<nav class="subnav" aria-label="Themen"><div class="wrap">{jump}</div></nav>' + secs
            + rel_links("Begriffe nachschlagen", [("Marketing-Glossar: CPC, Lead, SEO und mehr", GLOSSAR_PATH, "i-doc")]) + final_cta())
    items = [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/ratgeber/{a['slug']}/", "name": a["h1"]} for i, a in enumerate(ARTIKEL)]
    shell("/ratgeber/", "Ratgeber Marketing, Websites & Leads Schweiz | vertriebsportal.ch",
          "Ratgeber für KMU in der Schweiz: Website-Kosten, Google Ads, Sichtbarkeit bei Google und in KI-Antworten, Leads, Vertrieb digitalisieren und KI im Marketing.",
          body, [crumbs_ld([("Startseite", "/"), ("Ratgeber", "/ratgeber/")]), {"@type": "ItemList", "itemListElement": items}], "ratgeber")

    # Glossar
    cr = [("Startseite", "/"), ("Ratgeber", "/ratgeber/"), ("Marketing-Glossar", GLOSSAR_PATH)]
    slugify = lambda t: re.sub(r"[^a-z0-9]+", "-", t.lower().replace("ä", "ae").replace("ö", "oe").replace("ü", "ue")).strip("-")
    dl = "".join(f'<div class="gl" id="{slugify(t)}"><dt>{e(t)}</dt><dd>{e(d)}</dd></div>' for t, d in sorted(GLOSSAR, key=lambda x: x[0].lower()))
    body = (page_hero(cr, "Marketing-Glossar für KMU", "Die wichtigsten Begriffe aus Online-Marketing, Werbung, SEO und Leadgenerierung, kurz und verständlich erklärt.", ctas=False)
            + f'<section class="sec-s"><div class="wrap"><div class="prose"><dl class="glossar">{dl}</dl></div></div></section>'
            + rel_links("Vertiefen", [(a["h1"], f"/ratgeber/{a['slug']}/", a["icon"]) for a in ARTIKEL_SEO[:6]], True) + final_cta())
    terms = {"@type": "DefinedTermSet", "name": "Marketing-Glossar für KMU", "url": SITE + GLOSSAR_PATH,
             "hasDefinedTerm": [{"@type": "DefinedTerm", "name": t, "description": d, "url": f"{SITE}{GLOSSAR_PATH}#{slugify(t)}"} for t, d in GLOSSAR]}
    shell(GLOSSAR_PATH, "Marketing-Glossar: Begriffe einfach erklärt | vertriebsportal.ch",
          "Marketing-Glossar für KMU: Lead, Conversion, CPC, CPL, SEO, SEA, Landingpage, Retargeting, KI-Übersicht und weitere Begriffe kurz und verständlich erklärt.",
          body, [crumbs_ld(cr), terms], "ratgeber")

    r = REGION
    path = f"/{r['slug']}/"
    cr = [("Startseite", "/"), ("Liechtenstein und Ostschweiz", path)]
    body = (page_hero(cr, r["h1"], r["lead"])
            + f'<section class="sec-s"><div class="wrap"><div class="prose">{r["body"]}</div></div></section>'
            + faq_html(r["faq"])
            + rel_links("Für deine Branche", [(b["name"], f"/branchen/{b['slug']}/", b["icon"]) for b in BRANCHEN], True) + final_cta())
    shell(path, r["title"], r["desc"], body, [crumbs_ld(cr), faq_ld(r["faq"])])


def legal_pages():
    src = read("partials/legal.html")
    lnk = {"dlg-rh": "/rechtliche-hinweise/", "dlg-dsg": "/datenschutz/", "dlg-imp": "/impressum/"}
    for did, slug, title, desc in [
        ("dlg-imp", "impressum", "Impressum", "Impressum von vertriebsportal.ch, einem Angebot der Esche Consulting GmbH, Städtle 35, 9490 Vaduz, Liechtenstein."),
        ("dlg-dsg", "datenschutz", "Datenschutz", "Datenschutzerklärung von vertriebsportal.ch: welche Daten wir für Website, Projektanfragen, Kundenportal und Aufträge bearbeiten."),
        ("dlg-rh", "rechtliche-hinweise", "Rechtliche Hinweise", "Rechtliche Hinweise und Bedingungen für Leistungen von vertriebsportal.ch (Esche Consulting GmbH): nur für Unternehmen, keine Erfolgsgarantie."),
    ]:
        m = re.search(rf'<dialog class="dlg" id="{did}".*?</button>\s*<h2[^>]*>.*?</h2>(.*?)</form>', src, re.S)
        inner = m.group(1)
        inner = re.sub(r'<button type="button" class="lnk" data-open="(dlg-\w+)">(.*?)</button>', lambda x: f'<a href="{lnk[x.group(1)]}">{x.group(2)}</a>', inner)
        if did == "dlg-dsg":
            inner = inner.replace("Schriften sind in die Seite eingebettet.", "Schriften liefern wir von unserem eigenen Server aus, es werden keine Schriften von Drittanbietern geladen.")
            inner = inner.replace("<h3>5. Empfänger", '''<h3>4a. Projektanfrage-Formular und Warenkorb</h3>
<p>Wenn du das Formular «Projektanfrage» nutzt, bearbeiten wir Unternehmen, Name, E-Mail-Adresse und die freiwilligen Angaben (Telefon, Branche, Ziel, Budgetrahmen, Beschreibung), um deine Anfrage zu beantworten und eine Offerte zu erstellen (Art. 6 Abs. 1 lit. b und f DSGVO). Zum Schutz vor Missbrauch speichern wir einen verschlüsselten Kurzwert (Hash) deiner IP-Adresse für höchstens 30 Tage. Anfragen löschen wir, wenn kein Auftrag zustande kommt, spätestens nach zwölf Monaten. Produkte, die du in den Warenkorb legst, speichert dein Browser lokal (localStorage), damit sie nach der Anmeldung im Kundenportal noch da sind. Diese Angaben verlassen deinen Browser erst, wenn du eine Bestellung abschickst.</p>
<h3>5. Empfänger''')
        body = page_hero([("Startseite", "/"), (title, f"/{slug}/")], title, "Esche Consulting GmbH, Städtle 35, 9490 Vaduz, Fürstentum Liechtenstein", ctas=False) + \
            f'<section class="sec-s"><div class="wrap"><div class="prose">{inner}</div></div></section>'
        shell(f"/{slug}/", f"{title} | vertriebsportal.ch", desc, body, [crumbs_ld([("Startseite", "/"), (title, f"/{slug}/")])])


def page_404():
    body = page_hero([("Startseite", "/"), ("Seite nicht gefunden", "/404.html")], "Diese Seite gibt es nicht",
                     "Vielleicht hat sich die Adresse geändert. Hier geht es weiter:", ctas=False) + \
        rel_links("Beliebte Seiten", [("Startseite", "/", "i-web"), ("Produkte", "/produkte/", "i-cart"), ("Branchen", "/branchen/", "i-layers"),
                                      ("Marketing & Vertrieb", "/leistungen/", "i-target"), ("Ratgeber", "/ratgeber/", "i-doc"), ("Projektanfrage", "/anfrage/", "i-chat")])
    shell("/404.html", "Seite nicht gefunden | vertriebsportal.ch", "Diese Seite gibt es nicht.", body, noindex=True)


# ------------------------------------------------------------------ Ausgabe
SPRITE = ""
ASSET_V = ""


def main():
    global SPRITE, ASSET_V
    SPRITE = read("partials/sprite.html")
    css = read("assets/site.css") + "\n:root{--font-ui:var(--font);--font-display:var(--font)}\n" + read("partials/minisite.css")
    js = read("assets/site.js")
    ASSET_V = hashlib.sha1((css + js).encode()).hexdigest()[:8]

    # alte, generierte Dateien entfernen (Portal, Logos, Mail-Bilder und Favicons bleiben)
    for d in ["branchen", "leistungen", "ratgeber", "webdesign-liechtenstein", "produkte", "pakete", "anfrage", "impressum", "datenschutz", "rechtliche-hinweise"]:
        shutil.rmtree(OUT / d, ignore_errors=True)
    for f in ["assets/vp.css", "assets/vp.js"]:
        (OUT / f).unlink(missing_ok=True)
    (OUT / "assets" / "fonts").mkdir(parents=True, exist_ok=True)
    for f in (SRC / "assets" / "fonts").glob("*"):
        shutil.copy(f, OUT / "assets" / "fonts" / f.name)
    (OUT / "assets" / "site.css").write_text(css, encoding="utf-8")
    (OUT / "assets" / "site.js").write_text(js, encoding="utf-8")

    home(); produkte_pages(); pakete_page(); anfrage_page(); branchen_pages(); leistungen_pages(); ratgeber_pages(); legal_pages(); page_404()
    urls = []
    for path, doc, noindex in PAGES:
        target = OUT / "404.html" if path == "/404.html" else OUT / path.strip("/") / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(doc, encoding="utf-8")
        if not noindex:
            urls.append(path)
    prio = lambda u: "1.0" if u == "/" else ("0.9" if u in ("/produkte/", "/pakete/") else ("0.8" if u.count("/") == 2 else "0.7"))
    sm = "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{prio(u)}</priority></url>\n" for u in urls)
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + sm + "</urlset>\n", encoding="utf-8")
    llms = ["# vertriebsportal.ch", "",
            "> Websites, Online-Marketing und digitale Kundengewinnung für KMU in der Schweiz und Liechtenstein, zu Festpreisen in CHF. Ein Angebot der Esche Consulting GmbH, Vaduz. Keine Leads zum Kauf, keine Erfolgsgarantie.", "",
            "## Produkte und Preise (CHF, zzgl. MWST)"]
    llms += [f"- [{p['name']}]({SITE}{purl(p)}): {chf(p['price'])} {unit_txt(p)}. {p['nutzen']}" for p in P.values()]
    llms += ["", "## Leistungen"] + [f"- [{l['name']}]({SITE}/leistungen/{l['slug']}/): {l['desc']}" for l in LEISTUNGEN]
    llms += ["", "## Branchen"] + [f"- [{b['name']}]({SITE}/branchen/{b['slug']}/)" for b in BRANCHEN]
    llms += ["", "## Ratgeber"] + [f"- [{a['h1']}]({SITE}/ratgeber/{a['slug']}/): {a['desc']}" for a in ARTIKEL]
    llms += ["", "## Kontakt", "- Esche Consulting GmbH, Städtle 35, 9490 Vaduz, Liechtenstein", "- +423 798 77 33, support@vertriebsportal.ch", f"- Projektanfrage: {SITE}/anfrage/", ""]
    (OUT / "llms.txt").write_text("\n".join(llms), encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /api/\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    print(f"{len(PAGES)} Seiten ({len(urls)} in der Sitemap), Assets v{ASSET_V}")


if __name__ == "__main__":
    main()
