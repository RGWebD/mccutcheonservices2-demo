from b5_svc import *

def areas_hub():
    cards = ''.join(f'<a class="card" href="{area_url(a["slug"])}" data-r style="--d:{i%3}">{ic("pin","ico")}<span class="tag">{E(a["kind"])} · Seat: {E(a["seat"])}</span><h3>{E(a["name"])}</h3><p>{E(a["lead"])}</p><p style="font-size:14px;color:#bbb">{E(", ".join(a["towns"]))}</p><span class="more">{E(a["name"])} page {ic("arrow")}</span></a>' for i, a in enumerate(AREAS))
    faqs = [("Where is McCutcheon Services located?", "McCutcheon Services, LLC. is based in Ocala, Florida, and serves 9 counties: Marion, Alachua, Levy, Putnam, Flagler, Citrus, Sumter, Lake and Volusia."),
            ("Which counties do you serve?", "All 9: Levy, Alachua, Putnam, Flagler, Marion, Citrus, Sumter, Lake and Volusia. Each county has its own page with the towns we cover and local notes on the ground and water there."),
            ("Do you offer the same services in every county?", "Yes. Every service we offer, from utility trenching and excavation to grading, drainage and site work, is available in all 9 counties. Estimates are free everywhere we work.")]
    cr = [("Home",""),("Service Areas","service-areas/")]
    body = f'''<section class="phero"><div class="phero-bg">{img("driveway-sunset","100vw",lazy=False)}</div><div class="wrap">
{crumbs_html(cr)}<span class="kick o">Service areas</span><h1>Serving 9 Counties Across Central &amp; North Central Florida</h1>
<p class="lead">McCutcheon Services, LLC. is based in Ocala and digs, trenches, grades and clears in Levy, Alachua, Putnam, Flagler, Marion, Citrus, Sumter, Lake and Volusia counties. Each county page covers the towns we serve and what makes digging there different.</p></div></section>
<section class="sec dark on-dark"><div class="wrap split"><div data-r><span class="kick o">Gulf to Atlantic</span><h2>Where we work</h2><p class="lead" style="color:#e4ddd8">Tap a county on the map or pick a page below.</p>
<div class="chips" style="margin-top:20px">{"".join(f'<a href="{area_url(a["slug"])}">{ic("pin")}{E(a["name"])}</a>' for a in AREAS)}</div></div><div data-r style="--d:1">{area_map()}</div></div></section>
<section class="sec dark2 on-dark"><div class="wrap"><div class="cards">{cards}</div></div></section>
<section class="sec gy"><div class="wrap two" style="align-items:start"><div data-r><span class="kick o">Service area FAQ</span><h2>Do you work in my county?</h2></div><div data-r>{faq_html(faqs)}</div></div></section>
{cta_band()}'''
    il = {"@context":"https://schema.org","@type":"ItemList","name":"Service areas","itemListElement":[{"@type":"ListItem","position":i+1,"name":a['name']+", FL","url":BASE+f"service-areas/{a['slug']}/"} for i,a in enumerate(AREAS)]}
    return page("service-areas/", "Service Areas: 9 Florida Counties from Levy to Volusia | McCutcheon Services",
                "McCutcheon Services, LLC. serves Levy, Alachua, Putnam, Flagler, Marion, Citrus, Sumter, Lake and Volusia counties, FL with excavation, utility trenching, grading, drainage and site work.",
                body, cur="service-areas/", extra_ld=[crumbs_ld(cr), faq_ld(faqs), il])

CUR = ' aria-current="page"'
def area_page(a):
    path = f"service-areas/{a['slug']}/"
    cr = [("Home",""),("Service Areas","service-areas/"),(a['name'], path)]
    nm_ = a['name']
    pop = ', '.join(SV[x]['name'].lower() for x in a['popular'][:-1]) + ' and ' + SV[a['popular'][-1]]['name'].lower()
    where = f"in {nm_}"
    faqs = [(f"Does McCutcheon Services work {where}?", a['answer']),
            (f"What services can you do {where}?", f"Every service we offer is available {where}, including {pop}. Each has its own page with details."),
            (f"How do I get a free estimate {where}?", f"Call {B['phone_plain']}, email {B['email']}, or send the estimate form with your location and project details. Estimates are free."),
            (f"Do I need to call 811 before digging {where}?", "Yes. Florida law (Chapter 556, Florida Statutes) requires the excavator to notify Sunshine 811 at least two full business days before digging. Private lines on your property usually aren't marked, so point out any you know about.")]
    local = ''.join(f'<div class="card" data-r style="--d:{i}"><h3>{E(h)}</h3><p>{E(t)}</p></div>' for i, (h, t) in enumerate(a['local']))
    pop_cards = ''.join(svc_card(SV[x], i) for i, x in enumerate(a['popular']))
    near = ''.join(f'<a href="{area_url(x)}">{ic("pin")}{E(AR[x]["name"])}</a>' for x in a['nearby'])
    towns = ''.join(f'<li>{ic("check")}<span>{E(t)}</span></li>' for t in a['towns'])
    counties = (f'<section class="sec cr"><div class="wrap two" style="align-items:start"><div data-r><span class="kick o">Communities</span><h2>Which towns do you serve in {E(nm_)}?</h2>'
                f'<p class="lead">We work across all of {E(nm_)}, in town and out in the county, including:</p><ul class="checks" style="margin-top:20px">{towns}</ul>'
                f'<p style="margin-top:18px">County seat: {E(a["seat"])}. Not on the list? If your job is in {E(nm_)}, we cover it.</p></div>'
                f'<div data-r style="--d:1"><h3>All 9 counties we serve</h3><div class="chips" style="margin-top:14px">'
                + ''.join(f'<a href="{area_url(x["slug"])}"{CUR if x["slug"]==a["slug"] else ""}>{ic("pin")}{E(x["name"])}</a>' for x in AREAS) + '</div></div></div></section>')
    mapq = nm_.replace(' ','+')+',+FL'
    mapz = 9
    h1 = f"Excavation &amp; Utility Trenching in {E(nm_)}, FL"
    body = f'''<section class="phero"><div class="phero-bg">{img(a["img"],"100vw",lazy=False)}</div><div class="wrap">
{crumbs_html(cr)}<span class="kick o">{E(a["kind"])} · Seat: {E(a["seat"])}</span><h1>{h1}</h1><p class="lead">{E(a["lead"])}</p>
<div class="ctas"><a class="btn" href="{R}contact/?area={E(nm_).replace(" ","%20")}#estimate">Free estimate {where} {ic("arrow")}</a><a class="btn ghost" href="{TEL}">{ic("phone")} {B["phone_plain"]}</a></div></div></section>
<section class="sec"><div class="wrap ans"><div><div class="qa" data-r><span class="tag">Quick answer</span><h2>Does McCutcheon Services work {where}?</h2><p>{E(a["answer"])}</p></div>
<div class="mapf" data-r style="margin-top:30px;height:320px"><iframe src="https://maps.google.com/maps?q={mapq}&amp;z={mapz}&amp;output=embed" title="Map of {E(nm_)}, Florida" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<p style="font-size:14px;color:var(--mut);margin-top:10px">Map of {E(nm_)}, Florida. We come to your job site anywhere in the county.</p></div>
<aside class="side" data-r style="--d:1"><h3>{E(B["name"])}</h3><ul><li>{ic("phone")}<a href="{TEL}" style="color:#fff">{B["phone_plain"]}</a></li><li>{ic("mail")}<a href="{MAIL}" style="color:#fff;word-break:break-all">{B["email"]}</a></li><li>{ic("pin")}Based in Ocala, FL</li><li>{ic("clock")}{B["hours"]} {OPEN}</li></ul>
<a class="btn" href="{R}contact/?area={E(nm_).replace(" ","%20")}#estimate">Free estimate</a></aside></div></section>
<section class="sec dark on-dark"><div class="wrap"><div class="sh" data-r><span class="kick o">Local know-how</span><h2>What should you know about digging {where}?</h2></div><div class="cards">{local}</div></div></section>
{counties}
<section class="sec dark2 on-dark"><div class="wrap"><div class="sh" data-r><span class="kick o">Services {where}</span><h2>Services we offer {where}</h2></div><div class="cards">{pop_cards}</div>
<div class="ctas" style="margin-top:30px"><a class="btn" href="{R}services/">All {len(SERVICES)} services {ic("arrow")}</a></div></div></section>
<section class="sec or2"><div class="wrap"><div class="sh" data-r style="display:flex;justify-content:space-between;align-items:flex-end;gap:24px;max-width:none;flex-wrap:wrap"><div><span class="kick">Client reviews</span><h2>What our clients say</h2></div>{gbp_link()}</div>{review_cards()}</div></section>
<section class="sec"><div class="wrap two" style="align-items:start"><div data-r><span class="kick o">FAQ</span><h2>{E(nm_)} questions</h2><h3 style="margin-top:30px">Neighboring counties we serve</h3><div class="chips" style="margin-top:12px">{near}</div></div><div data-r>{faq_html(faqs)}</div></div></section>
{cta_band(h=f"Breaking ground {where}?", area=nm_)}'''
    svc_ld = {"@context":"https://schema.org","@type":"Service","name":f"Excavation and underground utility services {where}","serviceType":"Excavation contractor",
              "provider":{"@id":BASE+"#business"},"url":BASE+path,
              "areaServed":{"@type":"AdministrativeArea","name":f"{nm_}, FL","containsPlace":[{"@type":"City","name":f"{t}, FL"} for t in a['towns']]},
              "hasOfferCatalog":{"@type":"OfferCatalog","name":f"Services {where}","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":SV[x]['name'],"url":BASE+f"services/{x}/"}} for x in a['popular']]}}
    biz = {"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","@id":BASE+"#business","name":B['name'],"url":BASE,"telephone":B['phone'],
           "address":{"@type":"PostalAddress","addressLocality":"Ocala","addressRegion":"FL","addressCountry":"US"},"sameAs":[B['gbp'],B['facebook']]}
    return page(path, a['title'], a['meta'], body, cur="service-areas/", extra_ld=[svc_ld, biz, crumbs_ld(cr), faq_ld(faqs)], og_img=f"images/{a['img']}.webp")
