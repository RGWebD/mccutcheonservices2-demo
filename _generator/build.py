import os, shutil, re, datetime
from PIL import Image
from b7_pages import *
HERE = os.path.dirname(os.path.abspath(__file__)); OUTD = os.path.abspath(OUT)
def write(path, htmls):
    depth = path.count('/')
    pre = '/' if path == '404.html' else '../' * depth
    htmls = htmls.replace(R, pre)
    fp = os.path.join(OUTD, path + ('index.html' if path.endswith('/') or path == '' else ''))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w').write(htmls)
pages = [("", home())]
pages.append(("services/", services_hub()))
pages += [(f"services/{s['slug']}/", service_page(s)) for s in SERVICES]
pages.append(("service-areas/", areas_hub()))
pages += [(f"service-areas/{a['slug']}/", area_page(a)) for a in AREAS]
pages += [("about/", about()), ("projects/", projects()), ("reviews/", reviews()), ("faq/", faq_page()), ("contact/", contact()), ("404.html", e404())]
# clean html outputs (keep images)
for d in os.listdir(OUTD):
    if d not in ('images',): 
        p = os.path.join(OUTD, d); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
for p, h in pages: write(p, h)
# old town / regional URLs -> county pages (meta refresh, not in sitemap)
for old, new in OLD_REDIRECTS.items():
    tgt = BASE + 'service-areas/' + (new + '/' if new else '')
    rel = '../' + (new + '/' if new else '')
    nm = AR[new]['name'] if new else 'Service Areas'
    write(f"service-areas/{old}/", f'<!doctype html><html lang="en-US"><head><meta charset="utf-8"><title>Moved to {nm}</title>'
          f'<link rel="canonical" href="{tgt}"><meta http-equiv="refresh" content="0; url={rel}">'
          f'</head><body><p>This page has moved to <a href="{rel}">{nm}</a>.</p></body></html>')
# leftover Wix placeholder URLs -> homepage (folder and .html forms; noindex; not in sitemap)
home = BASE.rstrip('/') + '/'
blank = (f'<!doctype html><html lang="en-US"><head><meta charset="utf-8"><title>McCutcheon Services</title>'
         f'<link rel="canonical" href="{home}">'
         f'<meta name="robots" content="noindex, follow">'
         f'<meta http-equiv="refresh" content="0; url={home}">'
         f'<script>location.replace({home!r})</script>'
         f'</head><body><p>This page has moved to <a href="{home}">McCutcheon Services</a>.</p></body></html>')
for slug in ('blank', 'blank-1', 'blank-2', 'blank-3', 'blank-4'):
    write(f'{slug}/', blank)
    write(f'{slug}.html', blank)
os.makedirs(os.path.join(OUTD, 'css'), exist_ok=True); os.makedirs(os.path.join(OUTD, 'js'), exist_ok=True)
shutil.copy(os.path.join(HERE, 'styles.css'), os.path.join(OUTD, 'css/styles.css'))
shutil.copy(os.path.join(HERE, 'main.js'), os.path.join(OUTD, 'js/main.js'))
# favicons from the badge (excavator crop)
b = Image.open(os.path.join(HERE, '..', 'gphotos', 'g01.jpg')).convert('RGB')
crop = b.crop((90, 80, 1100, 1090))
for s, n in ((32, 'favicon-32.png'), (180, 'apple-touch-icon.png'), (512, 'icon-512.png')):
    crop.resize((s, s), Image.LANCZOS).save(os.path.join(OUTD, n))
crop.resize((48, 48), Image.LANCZOS).save(os.path.join(OUTD, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])
today = datetime.date.today().isoformat()
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p, _ in pages:
    if p == '404.html': continue
    pr = '1.0' if p == '' else '0.9' if p.count('/') == 1 else '0.8'
    sm.append(f'<url><loc>{BASE}{p}</loc><lastmod>{today}</lastmod><priority>{pr}</priority></url>')
sm.append('</urlset>')
open(os.path.join(OUTD, 'sitemap.xml'), 'w').write('\n'.join(sm))
open(os.path.join(OUTD, 'robots.txt'), 'w').write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
open(os.path.join(OUTD, 'CNAME'), 'w').write('mccutcheonservices.com\n')
idxkey = open(os.path.join(HERE, '..', 'indexnow-key.txt')).read().strip()
open(os.path.join(OUTD, idxkey + '.txt'), 'w').write(idxkey + '\n')
L = [f"# {B['name']}", "", f"> {B['tagline']} contractor in {B['city']}, Florida. {B['area_line']}. Utility trenching, excavation, grading, drainage and site work for builders, contractors and property owners. Free estimates.", "",
     "## Contact", f"- Phone: {B['phone_plain']}", f"- Email: {B['email']}", f"- Based in: Ocala, FL (service-area business, no storefront)", "- Hours: Monday-Friday 6:30 AM-6:00 PM (America/New_York); closed Saturday and Sunday",
     f"- Google Business Profile: {B['gbp']}", f"- Facebook: {B['facebook']}", f"- Run by: {B['owner']}", "- Experience: 10 years industry experience", "",
     "## About", B['gbp_desc'], "", B['mission'], "", "## Services"]
L += [f"- [{s['name']}]({BASE}services/{s['slug']}/): {s['theirs']}" for s in SERVICES]
L += ["", "## Service areas", f"McCutcheon Services serves exactly 9 Florida counties: {COUNTIES_LINE}."] + [f"- [{a['name']}]({BASE}service-areas/{a['slug']}/): {a['lead']}" for a in AREAS]
L += ["", "## Other pages", f"- [About]({BASE}about/)", f"- [Projects]({BASE}projects/)", f"- [Client reviews]({BASE}reviews/)", f"- [FAQ]({BASE}faq/)", f"- [Contact and free estimate]({BASE}contact/)", "",
      "## Notes", "- No street address is published; McCutcheon Services travels to job sites.", "- No prices are published; estimates are free.", f"- Full text for AI assistants: {BASE}llms-full.txt"]
open(os.path.join(OUTD, 'llms.txt'), 'w').write('\n'.join(L) + '\n')
F = L[:L.index('## Services')] + ["## Services in detail", ""]
for s in SERVICES:
    F += [f"### {s['name']}", f"URL: {BASE}services/{s['slug']}/", "", s['answer'], "", "Includes:"] + [f"- {x}" for x in s['includes']] + ["", "Process:"] + [f"{i+1}. {h}: {t}" for i, (h, t) in enumerate(s['process'])] + ["", "FAQ:"]
    for q, a in s['faqs']: F += [f"Q: {q}", f"A: {a}"]
    F.append("")
F += ["## Service areas in detail", ""]
for a in AREAS:
    F += [f"### {a['name']} (county seat: {a['seat']})", f"URL: {BASE}service-areas/{a['slug']}/", "", a['answer'], "", "Towns: " + ", ".join(a['towns']), ""] + [f"- {h}: {t}" for h, t in a['local']] + [""]
F += ["## Client reviews (verbatim)", ""] + [f"- \"{r['text']}\" ({r['name']})" for r in REVIEWS]
open(os.path.join(OUTD, 'llms-full.txt'), 'w').write('\n'.join(F) + '\n')
print(len(pages), 'pages')
