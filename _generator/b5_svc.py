from b4_home import *
GN = {g[0]: g for g in GROUPS}
NM = {"drainage":"property drainage","site-preparation":"site preparation","french-drains":"a French drain","culverts-swales":"culverts, swales and storm lines","building-pads":"building pad prep","pond-excavation":"pond digging"}
NMJ = {"french-drains":"French drain","culverts-swales":"culvert and swale"}
def nm(s): return NM.get(s['slug'], s['name'].lower())

def services_hub():
    blocks = []
    for i, g in enumerate(GROUPS):
        ss = [s for s in SERVICES if s['group'] == g[0]]
        cards = ''.join(svc_card(s, k) for k, s in enumerate(ss))
        blocks.append(f'<div class="grp" id="{g[0]}"><div class="grp-h" data-r><b>0{i+1}</b><h3>{E(g[1])}</h3><p>{E(g[2])}</p></div><div class="cards">{cards}</div></div>')
    faqs = [("What services does McCutcheon Services offer?", "Utility trenching (water, sewer, electrical, gas and communication lines), excavation (foundations, basements, ponds and pads), rough and finish grading, drainage (French drains, culverts, swales and storm lines) and site work (clearing, demolition prep, hauling and full site preparation)."),
            ("Can one company handle all the dirt work on my project?", "Yes. Clearing, excavation, pads, grading, drainage and utility trenches can all be done by McCutcheon Services, so you're not coordinating several subcontractors for the dirt work."),
            HOME_FAQ[2]]
    body = f'''<section class="phero"><div class="phero-bg">{img("operator-field","100vw",lazy=False)}</div><div class="wrap">
{crumbs_html([("Home",""),("Services","services/")])}<span class="kick o">Services</span><h1>Our Excavation Services</h1>
<p class="lead">Underground utility trenching, excavation, grading, drainage and site work in Ocala and across Marion and surrounding counties. Pick a service to see what&rsquo;s included, how it works and what to ask.</p>
<div class="chips" style="margin-top:24px">{"".join(f'<a href="#{g[0]}">{E(g[1])}</a>' for g in GROUPS)}</div></div></section>
<section class="sec dark2 on-dark"><div class="wrap">{"".join(blocks)}</div></section>
<section class="sec gy"><div class="wrap two" style="align-items:start"><div data-r><span class="kick o">Services FAQ</span><h2>Quick answers about our services</h2></div><div data-r>{faq_html(faqs)}</div></div></section>
{cta_band()}'''
    lds = [crumbs_ld([("Home",""),("Services","services/")]), faq_ld(faqs),
           {"@context":"https://schema.org","@type":"ItemList","name":"Services","itemListElement":[{"@type":"ListItem","position":i+1,"name":s['name'],"url":BASE+f"services/{s['slug']}/"} for i,s in enumerate(SERVICES)]}]
    return page("services/", "Excavation, Utility Trenching, Grading & Drainage Services | Ocala, FL",
                f"All {len(SERVICES)} McCutcheon Services offerings in Ocala and Marion County: utility trenching, water, sewer and electrical trenches, excavation, ponds, pads, grading, drainage and site work.",
                body, cur="services/", extra_ld=lds)

def service_page(s):
    g = GN[s['group']]
    path = f"services/{s['slug']}/"
    cr = [("Home",""),("Services","services/"),(s['name'], path)]
    why = ''.join(f'<div class="card" data-r style="--d:{i}"><h3>{E(h)}</h3><p>{E(t)}</p></div>' for i, (h, t) in enumerate(s['why']))
    inc = ''.join(f'<li>{ic("check")}<span>{E(x)}</span></li>' for x in s['includes'])
    steps = ''.join(f'<div class="step"><h3>{E(h)}</h3><p>{E(t)}</p></div>' for h, t in s['process'])
    revs = [r for r in REVIEWS if s['slug'] in r['svc']]
    rev_html = ''
    if revs:
        rev_html = (f'<section class="sec or2"><div class="wrap"><div class="sh" data-r style="display:flex;justify-content:space-between;align-items:flex-end;gap:24px;max-width:none;flex-wrap:wrap">'
                    f'<div><span class="kick">Client reviews</span><h2>What clients say</h2></div>{gbp_link()}</div>{review_cards(revs[:3])}</div></section>')
    rel = ''.join(svc_card(SV[x], i) for i, x in enumerate(s['related']))
    areas = ''.join(f'<a href="{area_url(a["slug"])}">{ic("pin")}{E(a["name"])}</a>' for a in AREAS)
    sibs = [x for x in SERVICES if x['group'] == s['group'] and x['slug'] != s['slug']]
    sib_html = ''.join(f'<li>{ic("arrow")}<a href="{svc_url(x["slug"])}" style="color:#fff">{E(x["name"])}</a></li>' for x in sibs)
    hero_img = s['img']; body_img = s['img2'] if s['img2'] != hero_img else 'trailer'
    body = f'''<section class="phero"><div class="phero-bg">{img(hero_img,"100vw",lazy=False)}</div><div class="wrap">
{crumbs_html(cr)}<span class="kick o">{E(g[1])}</span><h1>{E(s["name"])} in Ocala &amp; Marion County, FL</h1>
<p class="theirs">{E(s["theirs"])}</p>
<div class="ctas"><a class="btn" href="{R}contact/?service={E(s["name"]).replace(" ","%20").replace("&amp;","%26")}#estimate">Get a free estimate {ic("arrow")}</a><a class="btn ghost" href="{TEL}">{ic("phone")} {B["phone_plain"]}</a></div></div></section>

<section class="sec"><div class="wrap ans">
<div><div class="qa" data-r><span class="tag">Quick answer</span><h2>What is {E(nm(s))}?</h2><p>{E(s["answer"])}</p></div>
<div class="incl"><div data-r><h2>What&rsquo;s included in {E(nm(s))}?</h2><ul class="checks" style="margin-top:20px">{inc}</ul></div>
<div class="frame{" tall" if body_img in PORTRAIT else ""}" data-r style="--d:1">{img(body_img,"(max-width:760px) 100vw, 30vw")}<span class="cap">{E(PHOTOS[body_img][1])}</span></div></div></div>
<aside class="side" data-r style="--d:1"><h3>{E(g[1])}</h3><p style="font-size:15px;color:#cfc9c4">{E(g[2])}</p><ul>{sib_html}</ul>
<a class="btn" href="{TEL}">{ic("phone")} Call {B["phone_plain"]}</a><a class="btn ghost" href="{R}contact/#estimate">Free estimate</a>
<p style="font-size:13px;color:#aaa;margin:14px 0 0">{E(B["area_line"])} · {B["hours"]}</p></aside></div></section>

<section class="sec dark on-dark"><div class="wrap"><div class="sh" data-r><span class="kick o">Why McCutcheon Services</span><h2>Why hire us for {E(nm(s))}?</h2></div><div class="why">{why}</div></div></section>

<section class="sec gy"><div class="wrap two" style="align-items:start"><div data-r><span class="kick o">The process</span><h2>How does a {E(NMJ.get(s["slug"], nm(s)))} job work?</h2>
<p class="lead">Step by step, from the first call to a clean site.</p></div><div class="proc">{steps}</div></div></section>
{rev_html}
<section class="sec"><div class="wrap two" style="align-items:start"><div data-r><span class="kick o">FAQ</span><h2>{E(s["name"])} questions</h2><p class="lead">Straight answers to what people ask before they hire.</p>
<a class="btn ln" href="{R}faq/">All FAQs {ic("arrow")}</a></div><div data-r>{faq_html(s["faqs"])}</div></div></section>

<section class="sec dark2 on-dark"><div class="wrap"><div class="sh" data-r><span class="kick o">Related services</span><h2>Often paired with {E(nm(s))}</h2></div><div class="cards" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">{rel}</div>
<div data-r style="margin-top:50px"><h3 style="color:#fff">Where we offer {E(nm(s))}</h3><div class="chips" style="margin-top:14px">{areas}</div></div></div></section>
{cta_band(h=f"Need {nm(s)}?", svc=s['name'])}'''
    svc_ld = {"@context":"https://schema.org","@type":"Service","@id":BASE+path+"#service","name":s['name'],"serviceType":s['name'],"description":s['answer'],
              "url":BASE+path,"provider":{"@id":BASE+"#business"},"category":g[1],
              "areaServed":[{"@type":"AdministrativeArea","name":"Marion County, FL"}]+[{"@type":"City","name":f"{a['name']}, FL"} for a in AREAS if a['kind'] in ('City','Town','Community')],
              "image":BASE+f"images/{hero_img}.webp",
              "isRelatedTo":[{"@type":"Service","name":SV[x]['name'],"url":BASE+f"services/{x}/"} for x in s['related']]}
    biz = {"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","@id":BASE+"#business","name":B['name'],"url":BASE,"telephone":B['phone'],
           "address":{"@type":"PostalAddress","addressLocality":"Ocala","addressRegion":"FL","addressCountry":"US"},"sameAs":[B['gbp'],B['facebook']]}
    return page(path, s['title'], s['meta'], body, cur="services/", extra_ld=[svc_ld, biz, crumbs_ld(cr), faq_ld(s['faqs'])], og_img=f"images/{hero_img}.webp")
