from b5_svc import *

def areas_hub():
    cards = ''.join(f'<a class="card" href="{area_url(a["slug"])}" data-r style="--d:{i%3}">{ic("pin","ico")}<span class="tag">{E(a["kind"])} · {E(a["county"])}</span><h3>{E(a["name"])}</h3><p>{E(a["lead"])}</p><span class="more">{E(a["name"])} page {ic("arrow")}</span></a>' for i, a in enumerate(AREAS))
    faqs = [("Where is McCutcheon Services located?", "McCutcheon Services, LLC. is based in Ocala, Florida, and works across Marion County and the surrounding counties."),
            ("Which towns in Marion County do you serve?", "Ocala, Silver Springs, Belleview, Dunnellon, McIntosh, Reddick and the unincorporated areas of Marion County."),
            ("Do you work outside Marion County?", "Yes. We serve Marion and surrounding counties. Call 352-843-3665 with your location to check availability.")]
    cr = [("Home",""),("Service Areas","service-areas/")]
    body = f'''<section class="phero"><div class="phero-bg">{img("driveway-sunset","100vw",lazy=False)}</div><div class="wrap">
{crumbs_html(cr)}<span class="kick o">Service areas</span><h1>Serving Marion and surrounding counties</h1>
<p class="lead">McCutcheon Services, LLC. is based in Ocala and digs, trenches, grades and clears across Marion County and beyond. Each area page covers what makes digging there different.</p></div></section>
<section class="sec dark on-dark"><div class="wrap split"><div data-r><span class="kick o">Marion County, FL</span><h2>Where we work</h2><p class="lead" style="color:#e4ddd8">Tap a town on the map or pick a page below.</p>
<div class="chips" style="margin-top:20px">{"".join(f'<a href="{area_url(a["slug"])}">{ic("pin")}{E(a["name"])}</a>' for a in AREAS)}</div></div><div data-r style="--d:1">{area_map()}</div></div></section>
<section class="sec dark2 on-dark"><div class="wrap"><div class="cards">{cards}</div></div></section>
<section class="sec gy"><div class="wrap two" style="align-items:start"><div data-r><span class="kick o">Service area FAQ</span><h2>Do you work in my area?</h2></div><div data-r>{faq_html(faqs)}</div></div></section>
{cta_band()}'''
    return page("service-areas/", "Service Areas: Ocala, Marion County & Surrounding Counties, FL",
                "McCutcheon Services, LLC. serves Ocala, Silver Springs, Belleview, Dunnellon, McIntosh, Reddick, all of Marion County and the surrounding counties with excavation and utility trenching.",
                body, cur="service-areas/", extra_ld=[crumbs_ld(cr), faq_ld(faqs)])

def area_page(a):
    path = f"service-areas/{a['slug']}/"
    cr = [("Home",""),("Service Areas","service-areas/"),(a['name'], path)]
    nm_ = a['name']
    pop = ', '.join(SV[x]['name'].lower() for x in a['popular'][:-1]) + ' and ' + SV[a['popular'][-1]]['name'].lower()
    where = f"in {nm_}" if a['kind'] != 'Region' else "in the counties around Marion"
    faqs = [(f"Does McCutcheon Services work {where}?", a['answer']),
            (f"What services can you do {where}?", f"Every service we offer is available {where}, including {pop}. Each has its own page with details."),
            (f"How do I get a free estimate {where}?", f"Call {B['phone_plain']}, email {B['email']}, or send the estimate form with your location and project details. Estimates are free."),
            (f"Do I need to call 811 before digging {where}?", "Yes. Florida law (Chapter 556, Florida Statutes) requires the excavator to notify Sunshine 811 at least two full business days before digging. Private lines on your property usually aren't marked, so point out any you know about.")]
    local = ''.join(f'<div class="card" data-r style="--d:{i}"><h3>{E(h)}</h3><p>{E(t)}</p></div>' for i, (h, t) in enumerate(a['local']))
    pop_cards = ''.join(svc_card(SV[x], i) for i, x in enumerate(a['popular']))
    near = ''.join(f'<a href="{area_url(x)}">{ic("pin")}{E(AR[x]["name"])}</a>' for x in a['nearby'])
    counties = ''
    if a.get('counties'):
        counties = ('<section class="sec cr"><div class="wrap"><div class="sh" data-r><span class="kick o">Bordering Marion County</span><h2>Which counties surround Marion County?</h2>'
                    '<p>Marion County is bordered by seven counties. Call with your location to check availability.</p></div><div class="countyl">'
                    + ''.join(f'<div data-r><b>{E(c)}</b>{E(t)}</div>' for c, t in a['counties']) + '</div></div></section>')
    mapq = {"marion-county":"Marion+County,+FL","surrounding-counties":"Marion+County,+FL"}.get(a['slug'], nm_.replace(' ','+')+',+FL')
    mapz = {"marion-county":9,"surrounding-counties":8}.get(a['slug'], 12)
    h1 = f"Excavation &amp; Utility Trenching in {E(nm_)}, FL" if a['kind'] != 'Region' else "Excavation in the Counties Surrounding Marion"
    body = f'''<section class="phero"><div class="phero-bg">{img(a["img"],"100vw",lazy=False)}</div><div class="wrap">
{crumbs_html(cr)}<span class="kick o">{E(a["kind"])} · {E(a["county"])}</span><h1>{h1}</h1><p class="lead">{E(a["lead"])}</p>
<div class="ctas"><a class="btn" href="{R}contact/?area={E(nm_).replace(" ","%20")}#estimate">Free estimate {where} {ic("arrow")}</a><a class="btn ghost" href="{TEL}">{ic("phone")} {B["phone_plain"]}</a></div></div></section>
<section class="sec"><div class="wrap ans"><div><div class="qa" data-r><span class="tag">Quick answer</span><h2>Does McCutcheon Services work {where}?</h2><p>{E(a["answer"])}</p></div>
<div class="mapf" data-r style="margin-top:30px;height:320px"><iframe src="https://maps.google.com/maps?q={mapq}&amp;z={mapz}&amp;output=embed" title="Map of {E(nm_)}, Florida" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<p style="font-size:14px;color:var(--mut);margin-top:10px">Map of {E(nm_ if a["kind"]!="Region" else "Marion County and the surrounding area")}. We come to your job site.</p></div>
<aside class="side" data-r style="--d:1"><h3>{E(B["name"])}</h3><ul><li>{ic("phone")}<a href="{TEL}" style="color:#fff">{B["phone_plain"]}</a></li><li>{ic("mail")}<a href="{MAIL}" style="color:#fff;word-break:break-all">{B["email"]}</a></li><li>{ic("pin")}Based in Ocala, FL</li><li>{ic("clock")}{B["hours"]}</li></ul>
<a class="btn" href="{R}contact/?area={E(nm_).replace(" ","%20")}#estimate">Free estimate</a></aside></div></section>
<section class="sec dark on-dark"><div class="wrap"><div class="sh" data-r><span class="kick o">Local know-how</span><h2>What should you know about digging {where}?</h2></div><div class="cards">{local}</div></div></section>
{counties}
<section class="sec dark2 on-dark"><div class="wrap"><div class="sh" data-r><span class="kick o">Services {where}</span><h2>Services we offer {where}</h2></div><div class="cards">{pop_cards}</div>
<div class="ctas" style="margin-top:30px"><a class="btn" href="{R}services/">All {len(SERVICES)} services {ic("arrow")}</a></div></div></section>
<section class="sec or2"><div class="wrap"><div class="sh" data-r style="display:flex;justify-content:space-between;align-items:flex-end;gap:24px;max-width:none;flex-wrap:wrap"><div><span class="kick">Client reviews</span><h2>What our clients say</h2></div>{gbp_link()}</div>{review_cards()}</div></section>
<section class="sec"><div class="wrap two" style="align-items:start"><div data-r><span class="kick o">FAQ</span><h2>{E(nm_)} questions</h2><h3 style="margin-top:30px">Nearby areas</h3><div class="chips" style="margin-top:12px">{near}</div></div><div data-r>{faq_html(faqs)}</div></div></section>
{cta_band(h=f"Breaking ground {where}?", area=nm_ if a['kind']!='Region' else None)}'''
    svc_ld = {"@context":"https://schema.org","@type":"Service","name":f"Excavation and underground utility services {where}","serviceType":"Excavation contractor",
              "provider":{"@id":BASE+"#business"},"url":BASE+path,
              "areaServed":({"@type":"City","name":f"{nm_}, FL","containedInPlace":{"@type":"AdministrativeArea","name":"Marion County, FL"}} if a['kind'] in ('City','Town','Community')
                            else {"@type":"AdministrativeArea","name":"Marion County, FL"} if a['kind']=='County'
                            else [{"@type":"AdministrativeArea","name":f"{c}, FL"} for c, _ in a['counties']]),
              "hasOfferCatalog":{"@type":"OfferCatalog","name":f"Services {where}","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":SV[x]['name'],"url":BASE+f"services/{x}/"}} for x in a['popular']]}}
    biz = {"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","@id":BASE+"#business","name":B['name'],"url":BASE,"telephone":B['phone'],
           "address":{"@type":"PostalAddress","addressLocality":"Ocala","addressRegion":"FL","addressCountry":"US"},"sameAs":[B['gbp'],B['facebook']]}
    return page(path, a['title'], a['meta'], body, cur="service-areas/", extra_ld=[svc_ld, biz, crumbs_ld(cr), faq_ld(faqs)], og_img=f"images/{a['img']}.webp")
