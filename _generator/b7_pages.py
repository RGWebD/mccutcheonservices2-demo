from b6_areas import *

def about():
    cr = [("Home",""),("About","about/")]
    vals = [("Integrity", "Straight talk on scope and a fair price. Clients call it \u201cfair\u201d and \u201ca fair price\u201d in their own words."),
            ("Professionalism", "Showing up when scheduled, working efficiently and leaving a clean site."),
            ("Hard work", "Getting the job done right, \u201ccompleting the job before the rain hit.\u201d"),
            ("Relationships", "Strong relationships with contractors and property owners, built one job at a time.")]
    v = ''.join(f'<div class="card" data-r style="--d:{i}"><h3>{E(h)}</h3><p>{E(t)}</p></div>' for i, (h, t) in enumerate(vals))
    faqs = [("Who runs McCutcheon Services?", "McCutcheon Services, LLC. is run by Mark McCutcheon. Clients mention Mark by name in their reviews for showing up when scheduled and doing skilled work."),
            ("How much experience does McCutcheon Services have?", "The team brings 10 years of industry experience to every excavation, trenching, grading, drainage and site work job."),
            ("What equipment do you use?", "A Kubota KX030-4 compact excavator with a dozer blade, hauled to the job on our flatbed equipment trailer. It's sized for residential yards and tight spaces while still handling long trenches and site work.")]
    body = f'''<section class="phero"><div class="phero-bg">{img("yard-machine","100vw",lazy=False)}</div><div class="wrap">{crumbs_html(cr)}<span class="kick o">Our mission</span><h1>About McCutcheon Services</h1>
<p class="lead">Underground utility &amp; excavation in Ocala, Florida, built on integrity, professionalism and hard work.</p></div></section>
<section class="sec"><div class="wrap split"><div data-r><span class="kick o">Who we are</span><h2>Dependable, high-quality excavation and site work</h2>
<p class="lead">{E(B["mission"])}</p><p>{E(B["gbp_desc"])}</p>
<p>McCutcheon Services, LLC. is run by <strong>{E(B["owner"])}</strong>, the name on our logo and the Mark our clients mention in their reviews. With 10 years of industry experience, the work is done the way you&rsquo;d want it done on your own property.</p>
<div class="ctas"><a class="btn" href="{R}contact/#estimate">Get a free estimate {ic("arrow")}</a><a class="btn ln" href="{TEL}">{ic("phone")} {B["phone_plain"]}</a></div></div>
<div data-r style="--d:1"><img class="badge-logo" src="{R}images/logo-badge.webp" alt="McCutcheon Services, LLC. badge logo: excavator, Underground Utility &amp; Excavation, water, sewer, electrical, drainage systems, utility trenching, Mark McCutcheon, 352-843-3665" loading="lazy" width="800" height="800"></div></div></section>
<section class="sec dark on-dark"><div class="wrap"><div class="sh" data-r><span class="kick o">What we stand for</span><h2>How we work</h2></div><div class="why">{v}</div></div></section>
<section class="sec gy"><div class="wrap split"><div class="frame" data-r>{img("operator-field")}<span class="cap">{E(PHOTOS["operator-field"][1])}</span></div>
<div data-r style="--d:1"><span class="kick o">Equipment</span><h2>The right equipment for every job</h2><p class="lead">A Kubota KX030-4 compact excavator with a dozer blade does the digging, trenching, loading and back-dragging. It travels on our flatbed trailer, so it gets to job sites across Marion and surrounding counties.</p>
<p>Compact equipment fits through gates, between palms and along fence lines on residential lots, and still handles long utility runs across open acreage.</p></div></div></section>
<section class="sec"><div class="wrap split"><div data-r><span class="kick o">Who we work for</span><h2>Builders, contractors and property owners</h2>
<ul class="checks" style="margin-top:16px"><li>{ic("check")}<span>Homeowners who need a trench, a drain, a pad or a yard regraded</span></li><li>{ic("check")}<span>Property owners clearing and prepping newly acquired land</span></li><li>{ic("check")}<span>Builders and general contractors who need dependable dirt work on schedule</span></li><li>{ic("check")}<span>Electricians, plumbers and other trades who need a trench dug and backfilled</span></li><li>{ic("check")}<span>Commercial and residential projects</span></li></ul></div>
<div data-r style="--d:1">{faq_html(faqs)}</div></div></section>
{cta_band()}'''
    person = {"@context":"https://schema.org","@type":"AboutPage","url":BASE+"about/","about":{"@id":BASE+"#business"},"mainEntity":{"@type":"Person","name":B['owner'],"worksFor":{"@id":BASE+"#business"}}}
    return page("about/", "About McCutcheon Services, LLC. | Ocala, FL Excavation Contractor",
                "McCutcheon Services, LLC. provides dependable, high-quality excavation and site work in Ocala, built on integrity, professionalism and hard work. 10 years industry experience.",
                body, cur="about/", extra_ld=[person, crumbs_ld(cr), faq_ld(faqs)])

def projects():
    cr = [("Home",""),("Projects","projects/")]
    body = f'''<section class="phero"><div class="phero-bg">{img("hero-palms","100vw",lazy=False)}</div><div class="wrap">{crumbs_html(cr)}<span class="kick o">Projects</span><h1>Our Work</h1>
<p class="lead">Completed excavation, trenching, grading, drainage, and site work for builders, contractors, and property owners.</p></div></section>
<section class="sec or"><div class="wrap">{gallery(["operator-field","trench-sunset","trench-pipe","yard-machine","driveway-sunset","trench-fence","dirt-grade","trailer","yard-wide"], {"operator-field":"w2","trench-sunset":"h2","trench-pipe":"h2","driveway-sunset":"w2","trench-fence":"h2","yard-wide":"w2","trailer":"w2"})}<p style="margin-top:20px;font-size:15px">Tap any photo to open it full size. Use the arrow keys or swipe to move between photos.</p></div></section>
<section class="sec dark on-dark"><div class="wrap"><div class="sh" data-r><span class="kick o">See it by service</span><h2>Services in these photos</h2></div>
<div class="cards">{"".join(svc_card(SV[x], i) for i, x in enumerate(["utility-trenching","land-clearing","grading","driveway-grading","building-pads","site-preparation"]))}</div></div></section>
{cta_band()}'''
    gal_ld = {"@context":"https://schema.org","@type":"ImageGallery","name":"McCutcheon Services project photos","url":BASE+"projects/",
              "image":[{"@type":"ImageObject","contentUrl":BASE+f"images/{k}.webp","caption":PHOTOS[k][1],"description":PHOTOS[k][0]} for k in GAL]}
    return page("projects/", "Projects: Excavation, Trenching & Grading Photos | McCutcheon Services",
                "Photos of completed excavation, utility trenching, grading, drainage and site work by McCutcheon Services, LLC. in Ocala and Marion County, FL.",
                body, cur="projects/", extra_ld=[gal_ld, crumbs_ld(cr)])

def reviews():
    cr = [("Home",""),("Client Reviews","reviews/")]
    body = f'''<section class="phero"><div class="phero-bg">{img("yard-wide","100vw",lazy=False)}</div><div class="wrap">{crumbs_html(cr)}<span class="kick o">Client Reviews</span><h1>What our clients say</h1>
<p class="lead">{E(B["reviews_intro"])}</p><div style="margin-top:26px">{gbp_link()}</div></div></section>
<section class="sec or2"><div class="wrap"><div class="sh" data-r style="display:flex;justify-content:space-between;align-items:flex-end;gap:24px;max-width:none;flex-wrap:wrap"><div><span class="kick">Read what our clients have to say</span><h2>About working with our team</h2></div>{gbp_link("Review us on Google")}</div>{review_cards()}</div></section>
<section class="sec"><div class="wrap split"><div data-r><span class="kick o">What clients notice</span><h2>Three things that come up every time</h2>
<ul class="checks" style="margin-top:16px"><li>{ic("check")}<span><b>Showing up.</b> &ldquo;Showed up when he said he would.&rdquo; &ldquo;Showed up when scheduled.&rdquo;</span></li>
<li>{ic("check")}<span><b>Skilled work.</b> &ldquo;Conscientious and skilled.&rdquo; &ldquo;A skilled job well done.&rdquo;</span></li>
<li>{ic("check")}<span><b>Fair pricing.</b> &ldquo;Professional, fair.&rdquo; &ldquo;At a fair price.&rdquo;</span></li></ul></div>
<div class="frame" data-r style="--d:1">{img("trench-sunset")}<span class="cap">{E(PHOTOS["trench-sunset"][1])}</span></div></div></section>
{cta_band(h="Worked with us?", p="We'd be grateful for a Google review. And if you're planning a project, the estimate is free.")}'''
    return page("reviews/", "Client Reviews | McCutcheon Services, LLC. Ocala, FL",
                "Read what clients say about McCutcheon Services: clearing, digging and a 200-foot utility trench, done by Mark on schedule and at a fair price.",
                body, cur="reviews/", extra_ld=[biz_ld(), crumbs_ld(cr)])

def faq_page():
    cr = [("Home",""),("FAQ","faq/")]
    seen = set(); allf = []
    sections = [("General", "general", HOME_FAQ + [("How do I get started?", f"Call {B['phone_plain']} or send the free estimate form on the Contact page with your project type, location and details.")])]
    sections.append(("Before you dig", "811", [("Do I need to call 811 before digging?", "Yes. Florida law (Chapter 556, Florida Statutes) requires the excavator to notify Sunshine 811 at least two full business days before digging so utility owners can mark their lines."),
        ("What do the paint colors in my yard mean?", "They follow the uniform color code: red is electric, yellow is gas and oil, orange is communication, blue is drinking water, green is sewer and storm drain, purple is reclaimed water and irrigation, white outlines the proposed dig area and pink is temporary survey marking."),
        ("Will 811 mark my sprinkler, well or septic lines?", "Usually not. Sunshine 811 notifies public utility owners. Private lines on your property, like irrigation, well lines, septic lines and lines to outbuildings, need to be pointed out before digging.")]))
    for g in GROUPS:
        qs = []
        for s in SERVICES:
            if s['group'] == g[0]:
                for q, a in s['faqs']:
                    if q not in seen: seen.add(q); qs.append((q, a))
        sections.append((g[1], g[0], qs))
    blocks = ''
    for t, i, qs in sections:
        allf += qs
        blocks += f'<div class="grp" id="faq-{i}" style="scroll-margin-top:100px"><div class="grp-h" data-r><h3>{E(t)}</h3><p>{len(qs)} questions</p></div>{faq_html(qs)}</div>'
    jump = ''.join(f'<a href="#faq-{i}">{E(t)}</a>' for t, i, _ in sections)
    body = f'''<section class="phero"><div class="phero-bg">{img("dirt-grade","100vw",lazy=False)}</div><div class="wrap">{crumbs_html(cr)}<span class="kick o">FAQ</span><h1>Excavation &amp; utility trenching questions, answered</h1>
<p class="lead">Short, direct answers about trenching, excavation, grading, drainage, site work and digging safely in Marion County.</p></div></section>
<section class="sec gy"><div class="wrap" style="max-width:980px"><div class="jump">{jump}</div>{blocks}</div></section>
{cta_band(h="Still have a question?", p="Call and ask. Estimates are free.")}'''
    return page("faq/", "FAQ: Excavation, Utility Trenching, Grading & Drainage | Ocala, FL",
                f"{len(allf)} answers about utility trenching, excavation, grading, drainage, site work and calling 811 before digging in Ocala and Marion County, FL.",
                body, cur="faq/", extra_ld=[crumbs_ld(cr), faq_ld(allf)])

def contact():
    cr = [("Home",""),("Contact Us","contact/")]
    body = f'''<section class="phero"><div class="phero-bg">{img("trailer","100vw",lazy=False)}</div><div class="wrap">{crumbs_html(cr)}<span class="kick o">Contact us</span><h1>Let&rsquo;s Talk About Your Project</h1>
<p class="lead">McCutcheon Services, LLC. is ready to help with your excavation and site work needs. Serving Marion and surrounding counties, we provide dependable service for builders, contractors, and property owners.</p>
<div class="ctas"><a class="btn" href="{TEL}">{ic("phone")} Call {B["phone_plain"]}</a><a class="btn ghost" href="{MAIL}">{ic("mail")} Email us</a></div></div></section>
<section class="sec cr" id="estimate" style="scroll-margin-top:70px"><div class="wrap split" style="align-items:start">
<div class="ccard" data-r><h2 style="font-size:38px">Request a free estimate</h2><p>Tell us about your project and McCutcheon Services will provide a free estimate.</p>{quote_form("cq")}</div>
<div class="cinfo" data-r style="--d:1">
<div class="ci">{ic("phone")}<div><b>Call</b><a href="{TEL}" style="font-size:24px">{B["phone_plain"]}</a></div></div>
<div class="ci">{ic("mail")}<div><b>Email</b><a href="{MAIL}" style="word-break:break-all">{B["email"]}</a></div></div>
<div class="ci">{ic("pin")}<div><b>Based in</b>Ocala, Florida · {E(B["area_line"])}<br><a href="{R}service-areas/">See all service areas</a></div></div>
<div class="ci">{ic("clock")}<div><b>Hours</b>{B["hours"]}, every day</div></div>
<div class="ci">{ic("google")}<div><b>Google Business Profile</b><a href="{B["gbp"]}" target="_blank" rel="noopener">McCutcheon Services, LLC. on Google Maps</a></div></div>
<div class="ci">{ic("fb")}<div><b>Facebook</b><a href="{B["facebook"]}" target="_blank" rel="noopener">McCutcheon Services on Facebook</a></div></div>
<div class="mapf"><iframe src="https://maps.google.com/maps?cid={B["cid"]}&amp;z=11&amp;output=embed" title="Map: McCutcheon Services, LLC., Ocala, FL service area" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<p style="font-size:14px;color:var(--mut);margin:0">We come to you. McCutcheon Services is a service-area business, so the map shows our Ocala base area, not a storefront.</p>
</div></div></section>
<section class="sec"><div class="wrap">
<div class="sh" data-r><span class="kick o">We can help with</span><h2>Excavation, utility trenching, grading, drainage solutions and site work</h2></div>
<div class="chips">{"".join(f'<a href="{svc_url(s["slug"])}">{E(s["name"])}</a>' for s in SERVICES)}</div></div></section>'''
    cp = {"@context":"https://schema.org","@type":"ContactPage","url":BASE+"contact/","about":{"@id":BASE+"#business"}}
    return page("contact/", "Contact McCutcheon Services | Free Estimates | (352) 843-3665",
                "Contact McCutcheon Services, LLC. in Ocala, FL for a free estimate on excavation, utility trenching, grading, drainage and site work. Call 352-843-3665.",
                body, cur="contact/", extra_ld=[biz_ld(), cp, crumbs_ld(cr)])

def e404():
    body = f'''<section class="e404"><div><b>404</b><h1 style="font-size:clamp(32px,5vw,56px)">Nothing dug up here.</h1><p class="lead">That page doesn&rsquo;t exist. Try one of these instead.</p>
<div class="ctas" style="justify-content:center;margin-top:20px"><a class="btn" href="{R}">Home</a><a class="btn ghost" href="{R}services/">Services</a><a class="btn ghost" href="{R}service-areas/">Service areas</a><a class="btn ghost" href="{TEL}">Call {B["phone_plain"]}</a></div></div></section>'''
    return page("404.html", "Page not found | McCutcheon Services, LLC.", "This page doesn't exist. Find McCutcheon Services' excavation and utility trenching pages here.", body, cur='404')
