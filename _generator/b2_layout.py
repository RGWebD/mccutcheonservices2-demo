from b1_core import *

NAV = [("Home",""),("Projects","projects/"),("About","about/"),("Client Reviews","reviews/"),("FAQ","faq/"),("Contact Us","contact/")]

def dd_services():
    cols = []
    for g in GROUPS:
        links = ''.join(f'<a href="{svc_url(s["slug"])}">{E(s["name"])}</a>' for s in SERVICES if s['group'] == g[0])
        cols.append(f'<div><h4>{E(g[1])}</h4>{links}</div>')
    return f'<div class="dd-panel svc" role="menu">{"".join(cols)}<a class="all" href="{R}services/">All services {ic("arrow")}</a></div>'

def dd_areas():
    links = ''.join(f'<a href="{area_url(a["slug"])}">{E(a["name"])}</a>' for a in AREAS)
    return f'<div class="dd-panel ar">{links}<a class="all" href="{R}service-areas/">All service areas {ic("arrow")}</a></div>'

def header(cur):
    def cl(u): return ' aria-current="page"' if cur == u else ''
    items = [f'<a href="{R}"{cl("")}>Home</a>',
             f'<div class="dd"><a href="{R}services/"{cl("services/")}>Services</a><button class="dd-btn" aria-expanded="false" aria-label="Show services">{ic("chev")}</button>{dd_services()}</div>',
             f'<div class="dd"><a href="{R}service-areas/"{cl("service-areas/")}>Service Areas</a><button class="dd-btn" aria-expanded="false" aria-label="Show service areas">{ic("chev")}</button>{dd_areas()}</div>']
    items += [f'<a href="{R}{u}"{cl(u)}>{n}</a>' for n, u in NAV[1:]]
    svc_sub = ''.join(f'<a href="{svc_url(s["slug"])}">{E(s["name"])}</a>' for s in SERVICES)
    ar_sub = ''.join(f'<a href="{area_url(a["slug"])}">{E(a["name"])}</a>' for a in AREAS)
    mob = (f'<nav class="mnav" id="mnav" aria-label="Mobile">'
           f'<a href="{R}">Home</a>'
           f'<button class="acc" aria-expanded="false" aria-controls="m-svc">Services {ic("chev")}</button><div class="sub" id="m-svc" hidden><a href="{R}services/">All services</a>{svc_sub}</div>'
           f'<button class="acc" aria-expanded="false" aria-controls="m-ar">Service Areas {ic("chev")}</button><div class="sub" id="m-ar" hidden><a href="{R}service-areas/">All service areas</a>{ar_sub}</div>'
           + ''.join(f'<a href="{R}{u}">{n}</a>' for n, u in NAV[1:]) +
           f'<div class="ctas"><a class="btn" href="{TEL}">{ic("phone")} Call {B["phone_plain"]}</a><a class="btn ghost" href="{R}contact/#estimate">Free estimate</a></div></nav>')
    return (f'<a class="skip" href="#main">Skip to content</a><div class="prog" aria-hidden="true"></div>'
            f'<header class="hd"><div class="wrap"><a class="logo" href="{R}" aria-label="{E(B["name"])} home">'
            f'<img src="{R}images/logo-header.webp" alt="{E(B["name"])} logo: orange excavator over the McCutcheon wordmark" width="260" height="160"></a>'
            f'<nav class="nav" aria-label="Main">{"".join(items)}</nav>'
            f'<a class="pill" href="{TEL}">{ic("phone")}{B["phone_plain"]}</a>'
            f'<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button></div></header>{mob}')

def footer():
    g = lambda grp: ''.join(f'<li><a href="{svc_url(s["slug"])}">{E(s["name"])}</a></li>' for s in SERVICES if s['group'] in grp)
    ar = ''.join(f'<li><a href="{area_url(a["slug"])}">{E(a["name"])}</a></li>' for a in AREAS)
    return (f'<footer class="ft"><div class="wrap">'
      f'<div><a class="lk" href="{R}"><img src="{R}images/logo-lockup.webp" alt="McCutcheon Services, LLC. logo with phone 352-843-3665" loading="lazy" width="300" height="200"></a>'
      f'<p style="margin-top:18px"><b>{E(B["name"])}</b><br>{E(B["tagline"])}<br>{E(B["city"])}, {B["region"]} · {E(B["area_line"])}</p>'
      f'<p class="big"><a href="{TEL}">{B["phone_plain"]}</a></p>'
      f'<p><a href="{MAIL}">{B["email"]}</a><br>Hours: {B["hours"]} <span class="obadge" data-open hidden></span></p>'
      f'<p><a href="{B["gbp"]}" rel="noopener" target="_blank">{ic("google","")} Find us on Google</a> · <a href="{B["facebook"]}" rel="noopener" target="_blank">Facebook</a></p></div>'
      f'<div><h4>Underground &amp; Excavation</h4><ul>{g(("underground","excavation"))}</ul></div>'
      f'<div><h4>Grading, Drainage &amp; Site Work</h4><ul>{g(("grading","drainage","sitework"))}</ul></div>'
      f'<div><h4>Service Areas</h4><ul>{ar}</ul><h4 style="margin-top:22px">Company</h4><ul>'
      + ''.join(f'<li><a href="{R}{u}">{n}</a></li>' for n, u in [("Services","services/")]+NAV[1:]) +
      f'</ul></div>'
      f'<div class="bot"><span>© <span data-year>2026</span> {E(B["name"])} All rights reserved.</span><span>Design preview by <a href="https://rgwebd.github.io/" rel="noopener">RGWebD</a></span></div>'
      f'</div></footer>'
      f'<div class="mbar"><a class="btn" href="{TEL}">{ic("phone")} Call</a><a class="btn dk" href="{R}contact/#estimate">Free estimate</a></div>'
      f'<aside class="pv" aria-label="Design preview notice"><span>Design preview · <a href="https://rgwebd.github.io/">RGWebD</a></span><button aria-label="Hide preview notice">×</button></aside>'
      f'<div class="tlb" hidden role="dialog" aria-modal="true" aria-label="Photo viewer"><button class="x" aria-label="Close">×</button><button class="pr" aria-label="Previous photo">‹</button><figure style="margin:0"><img alt=""></figure><button class="nx" aria-label="Next photo">›</button></div>'
      f'<script src="{R}js/main.js" defer></script>')

def cta_band(h="Ready to break ground?", p="Tell us about your project and McCutcheon Services will provide a free estimate.", svc=None, area=None):
    q = []
    if svc: q.append('service=' + svc.replace(' ', '%20').replace('&', '%26'))
    if area: q.append('area=' + area.replace(' ', '%20'))
    qs = ('?' + '&'.join(q)) if q else ''
    return (f'<section class="cta-band"><div class="wrap"><div data-r><h2>{E(h)}</h2><p>{E(p)}</p></div>'
            f'<div class="ctas" data-r style="--d:1"><a class="btn dk" href="{R}contact/{qs}#estimate">Get a free estimate {ic("arrow")}</a>'
            f'<a class="btn wt" href="{TEL}">{ic("phone")} {B["phone_plain"]}</a></div></div></section>')

def quote_form(fid="q", compact=False):
    opts = ''.join(f'<option>{E(s["name"])}</option>' for s in SERVICES) + '<option>Something else</option>'
    seg = (f'<div class="fl full"><span class="lb" id="{fid}-t">Choose one of the following</span><div class="seg" role="radiogroup" aria-labelledby="{fid}-t">'
           f'<label><input type="radio" name="type" value="Residential" checked><span>Residential</span></label>'
           f'<label><input type="radio" name="type" value="Commercial"><span>Commercial</span></label></div></div>')
    names = (f'<div class="fl"><label for="{fid}-fn">First name *</label><input id="{fid}-fn" name="fn" autocomplete="given-name" required></div>'
             f'<div class="fl"><label for="{fid}-ln">Last name</label><input id="{fid}-ln" name="ln" autocomplete="family-name"></div>')
    contact = (f'<div class="fl"><label for="{fid}-ph">Phone *</label><input id="{fid}-ph" name="ph" type="tel" autocomplete="tel" required></div>'
               f'<div class="fl"><label for="{fid}-em">Email (optional, for replies)</label><input id="{fid}-em" name="em" type="email" autocomplete="email"></div>')
    svc = f'<div class="fl"><label for="{fid}-sv">Service needed</label><select id="{fid}-sv" name="service"><option value="">Choose a service</option>{opts}</select></div>'
    loc = f'<div class="fl"><label for="{fid}-lo">Project location</label><input id="{fid}-lo" name="loc" placeholder="City or county" list="{fid}-al"><datalist id="{fid}-al">' + ''.join(f'<option value="{E(a["name"])}">' for a in AREAS) + '</datalist></div>'
    msg = f'<div class="fl full"><label for="{fid}-ms">Tell us about your project</label><textarea id="{fid}-ms" name="msg" placeholder="What needs digging, grading or draining, and roughly how big is it?"></textarea></div>'
    stamp = '<input type="hidden" name="Submitted (Florida time)" value="">'
    hp = '<div class="hpot" aria-hidden="true"><label>Leave this empty<input type="text" name="_honey" tabindex="-1" autocomplete="off"></label></div>'
    status = '<div class="fstat" role="status" aria-live="polite" hidden></div>'
    act = f'https://formsubmit.co/{B["email"]}'
    if compact:
        fn1 = f'<div class="fl"><label for="{fid}-fn">First name *</label><input id="{fid}-fn" name="fn" autocomplete="given-name" required></div>'
        ph1 = f'<div class="fl"><label for="{fid}-ph">Phone *</label><input id="{fid}-ph" name="ph" type="tel" autocomplete="tel" required></div>'
        em1 = f'<div class="fl"><label for="{fid}-em">Email (optional)</label><input id="{fid}-em" name="em" type="email" autocomplete="email"></div>'
        return (f'<form data-quote action="{act}" method="POST" novalidate class="qrow">{stamp}{seg}{fn1}{ph1}{em1}{svc}{loc}{hp}'
                f'<div class="fl"><span class="lb" aria-hidden="true">&nbsp;</span><button class="btn" type="submit">{ic("mail")} Send request</button></div>{status}</form>')
    return (f'<form data-quote action="{act}" method="POST" novalidate>{stamp}<div class="fgrid">{seg}{names}{contact}{svc}{loc}{msg}</div>{hp}'
            f'<button class="btn" type="submit">{ic("mail")} Send my estimate request</button>{status}</form>')

def page(path, title, desc, body, cur='', extra_ld=(), og_img='images/og-badge.jpg', robots='noindex, nofollow'):
    url = BASE + path
    lds = ''.join(ld(x) for x in extra_ld)
    head = (f'<!doctype html><html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
      f'<title>{E(title)}</title><meta name="description" content="{E(desc)}">'
      f'<!-- Design preview: remove noindex at launch --><meta name="robots" content="{robots}">'
      f'<link rel="canonical" href="{url}"><meta name="theme-color" content="#F08234">'
      f'<meta property="og:type" content="website"><meta property="og:site_name" content="{E(B["name"])}"><meta property="og:title" content="{E(title)}">'
      f'<meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}{og_img}">'
      f'<meta property="og:locale" content="en_US"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}">'
      f'<meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{BASE}{og_img}">'
      f'<meta name="geo.region" content="US-FL"><meta name="geo.placename" content="Ocala, Florida">'
      f'<link rel="icon" href="{R}favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="{R}favicon-32.png"><link rel="apple-touch-icon" href="{R}apple-touch-icon.png">'
      f'<link rel="preload" as="image" href="{R}images/logo-header.webp"><link rel="stylesheet" href="{R}css/styles.css">'
      f'<link rel="alternate" type="text/plain" title="LLM summary" href="{R}llms.txt">'
      f'{lds}</head><body>')
    intro = ''
    if path == '':
        intro = (f'<div class="mcboot" hidden aria-hidden="true"><div class="mcboot-in"><svg class="mcboot-mark" viewBox="0 0 400 200">'
                 f'<path class="mbm1" pathLength="1" d="M40 160 L80 40 L320 40 L360 160 Z"/><path class="mbm2" pathLength="1" d="M60 175 L340 175"/>'
                 f'<path class="mbm3" pathLength="1" d="M180 100 l40 0 M200 80 l0 40"/></svg>'
                 f'<img class="mcboot-logo" src="{R}images/logo-header.webp" width="520" height="321" alt="">'
                 f'<p class="mcboot-t">MARKING THE DIG SITE\u2026</p><p class="mcboot-s">Click or press any key to skip</p></div></div>')
    return head + intro + header(cur) + f'<main id="main">{body}</main>' + footer() + '</body></html>'
