import json, html, os, re, shutil
from data_biz import BASE, BIZ, REVIEWS, PHOTOS, PORTRAIT
from data_svc1 import GROUPS, SERVICES
from data_svc2 import SERVICES2
from data_svc3 import SERVICES3
from data_areas import AREAS, COUNTIES_LINE, OLD_REDIRECTS
SERVICES = SERVICES + SERVICES2 + SERVICES3
SV = {s['slug']: s for s in SERVICES}
AR = {a['slug']: a for a in AREAS}
OUT = os.path.join(os.path.dirname(__file__), '..', 'site')
E = html.escape
B = BIZ
TEL = f"tel:{B['tel']}"
MAIL = f"mailto:{B['email']}"
OPEN = '<span class="obadge" data-open hidden></span>'
R = '@@/'  # replaced with the relative root prefix per page

ICONS = {
 'phone':'<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z" fill="currentColor"/>',
 'mail':'<path d="M3 5h18v14H3z" fill="none" stroke="currentColor" stroke-width="2"/><path d="m3 6 9 7 9-7" fill="none" stroke="currentColor" stroke-width="2"/>',
 'pin':'<path d="M12 22s7-7.1 7-12.5A7 7 0 0 0 5 9.5C5 14.9 12 22 12 22z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="9.5" r="2.5" fill="currentColor"/>',
 'clock':'<circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 7v5l3 2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
 'check':'<circle cx="12" cy="12" r="10" fill="currentColor" opacity=".18"/><path d="m7 12.5 3.2 3.2L17 9" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>',
 'arrow':'<path d="M4 12h15m-6-6 6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
 'chev':'<path d="m5 8 7 7 7-7" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"/>',
 'fb':'<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v2H7v4h3v8h4v-8h3l1-4h-4V8z" fill="currentColor"/>',
 'star':'<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z" fill="currentColor"/>',
 'trench':'<path d="M3 14h6v6h6v-6h6" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 4v10" stroke="currentColor" stroke-width="2" stroke-dasharray="2 2"/><circle cx="12" cy="17" r="2" fill="currentColor"/>',
 'drop':'<path d="M12 3s6 6.8 6 11a6 6 0 0 1-12 0c0-4.2 6-11 6-11z" fill="none" stroke="currentColor" stroke-width="2"/>',
 'pipe':'<path d="M3 8h8a4 4 0 0 1 4 4v9M3 13h7a1 1 0 0 1 1 1v7" fill="none" stroke="currentColor" stroke-width="2"/><path d="M2 6v9M13 21h8" stroke="currentColor" stroke-width="2"/>',
 'bolt':'<path d="M13 2 4 14h7l-1 8 9-12h-7z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
 'bucket':'<path d="M3 20h18M5 20l2-7h10l2 7" fill="none" stroke="currentColor" stroke-width="2"/><path d="M9 13V7l6-3 4 4-3 2" fill="none" stroke="currentColor" stroke-width="2"/>',
 'found':'<path d="M3 21h18M5 21V11h14v10M8 11V6h8v5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M5 16h14" stroke="currentColor" stroke-width="2" stroke-dasharray="3 2"/>',
 'pond':'<path d="M2 15c2.5-2 4.5-2 7 0s4.5 2 7 0 4.5-2 6 0M4 19c2-1.5 4-1.5 6 0s4 1.5 6 0" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8 10c1-3 3-5 4-6 1 1 3 3 4 6" fill="none" stroke="currentColor" stroke-width="2"/>',
 'pad':'<path d="m2 16 10-5 10 5-10 5z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 3v6m-3-3 3-3 3 3" fill="none" stroke="currentColor" stroke-width="2"/>',
 'grade':'<path d="M2 18c4 0 6-8 10-8s6 8 10 8" fill="none" stroke="currentColor" stroke-width="2"/><path d="M2 21h20" stroke="currentColor" stroke-width="2"/>',
 'road':'<path d="M8 21 10 3M16 21 14 3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 5v2m0 4v2m0 4v2" stroke="currentColor" stroke-width="2"/>',
 'drain':'<path d="M4 4h16v6H4zM7 10v4m5-4v8m5-8v4" fill="none" stroke="currentColor" stroke-width="2"/><path d="M5 21h14" stroke="currentColor" stroke-width="2"/>',
 'french':'<path d="M3 4v13h18V4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="13" r="2.5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="6.5" cy="8" r="1" fill="currentColor"/><circle cx="10" cy="7" r="1" fill="currentColor"/><circle cx="15" cy="8" r="1" fill="currentColor"/><circle cx="18" cy="11" r="1" fill="currentColor"/><circle cx="7" cy="12" r="1" fill="currentColor"/>',
 'culvert':'<path d="M2 10h20M2 20h20" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="15" r="4" fill="none" stroke="currentColor" stroke-width="2"/><path d="M5 6h14" stroke="currentColor" stroke-width="2" stroke-dasharray="3 2"/>',
 'tree':'<path d="M12 22v-6M7 16h10L12 3z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="m4 21 3-3" stroke="currentColor" stroke-width="2"/>',
 'site':'<path d="M3 20h18M6 20v-6l4-3 4 3v6" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16 9h5v4h-5zM18 13v7" fill="none" stroke="currentColor" stroke-width="2"/>',
 'google':'<path d="M21.8 12.2c0-.7-.1-1.4-.2-2H12v3.8h5.5a4.7 4.7 0 0 1-2 3.1v2.6h3.3c1.9-1.8 3-4.4 3-7.5z" fill="#4285F4"/><path d="M12 22c2.7 0 5-.9 6.7-2.4l-3.3-2.6c-.9.6-2 1-3.4 1-2.6 0-4.8-1.8-5.6-4.1H3v2.6A10 10 0 0 0 12 22z" fill="#34A853"/><path d="M6.4 13.9a6 6 0 0 1 0-3.8V7.5H3a10 10 0 0 0 0 9z" fill="#FBBC05"/><path d="M12 5.9c1.5 0 2.8.5 3.8 1.5l2.9-2.9A10 10 0 0 0 3 7.5l3.4 2.6C7.2 7.7 9.4 5.9 12 5.9z" fill="#EA4335"/>',
}
def ic(n, cls=''):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICONS[n]}</svg>'

IMG_DIM = {
    "dirt-grade": (960, 448),
    "driveway-sunset": (960, 448),
    "hero-palms": (960, 720),
    "operator-field": (960, 720),
    "trailer": (960, 720),
    "trench-fence": (788, 960),
    "trench-pipe": (448, 960),
    "trench-sunset": (720, 960),
    "yard-machine": (960, 720),
    "yard-wide": (960, 720),
}

def img(key, sizes='(max-width:760px) 100vw, 50vw', lazy=True, cls='', alt=None):
    a = E(alt or PHOTOS[key][0])
    l = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    w, h = IMG_DIM.get(key, (None, None))
    dim = f' width="{w}" height="{h}"' if w else ''
    return (f'<img class="{cls}" src="{R}images/{key}-m.webp" srcset="{R}images/{key}-m.webp 960w, {R}images/{key}.webp 1700w" '
            f'sizes="{sizes}" alt="{a}"{dim}{l}>')

def svc_url(s): return f"{R}services/{s}/"
def area_url(a): return f"{R}service-areas/{a}/"

def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace('</', '<\\/') + '</script>'

def biz_ld():
    area = [{"@type": "AdministrativeArea", "name": f"{a['name']}, FL", "url": BASE + f"service-areas/{a['slug']}/"} for a in AREAS]
    return {
      "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": BASE + "#business",
      "name": B['name'], "alternateName": B['short'], "description": B['gbp_desc'], "slogan": "Quality work. Dependable service.",
      "url": BASE, "telephone": B['phone'], "email": B['email'],
      "image": [BASE + "images/og-badge.jpg", BASE + "images/hero-palms.webp"], "logo": BASE + "images/og-badge.jpg",
      "address": {"@type": "PostalAddress", "addressLocality": B['city'], "addressRegion": B['region'], "addressCountry": "US"},
      "areaServed": area,
      "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "06:30", "closes": "18:00"}],
      "sameAs": [B['gbp'], B['facebook']], "hasMap": B['gbp'],
      "knowsAbout": [s['name'] for s in SERVICES],
      "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Underground utility & excavation services",
        "itemListElement": [{"@type": "OfferCatalog", "name": g[1], "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s['name'], "url": BASE + f"services/{s['slug']}/"}} for s in SERVICES if s['group'] == g[0]]} for g in GROUPS]},
      "review": [{"@type": "Review", "author": {"@type": "Person", "name": r['name']}, "reviewBody": r['text']} for r in REVIEWS],
    }

def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(items)]}

def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def crumbs_html(items):
    li = []
    for i, (n, u) in enumerate(items):
        if i == len(items) - 1: li.append(f'<li aria-current="page">{E(n)}</li>')
        else: li.append(f'<li><a href="{R}{u}">{E(n)}</a></li>')
    return '<nav aria-label="Breadcrumb"><ol class="crumbs">' + ''.join(li) + '</ol></nav>'

def faq_html(faqs):
    return '<div class="faq">' + ''.join(f'<details><summary>{E(q)}</summary><div class="a"><p>{E(a)}</p></div></details>' for q, a in faqs) + '</div>'
