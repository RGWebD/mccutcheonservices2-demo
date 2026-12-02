from b3_parts import *

def svc_card(s, d=0, light=False):
    return (f'<a class="card" href="{svc_url(s["slug"])}" data-r style="--d:{d%3}">{ic(s["icon"],"ico")}<span class="tag">{E(dict((g[0],g[1]) for g in GROUPS)[s["group"]])}</span>'
            f'<h3>{E(s["name"])}</h3><p>{E(s["theirs"] if s["slug"] in ("utility-trenching","excavation","grading","drainage","site-preparation") else s["answer"].split(". ")[0] + ".")}</p><span class="more">Learn more {ic("arrow")}</span></a>')

HOME_FAQ = [
 ("What does McCutcheon Services do?", "McCutcheon Services, LLC. is an underground utility and excavation contractor in Ocala, Florida. We do utility trenching for water, sewer, electrical, gas and communication lines, plus excavation, grading, drainage and site work for property owners, builders and contractors."),
 ("What areas do you serve?", "We serve Ocala and all of Marion County, including Silver Springs, Belleview, Dunnellon, McIntosh and Reddick, and the surrounding counties."),
 ("Do you offer free estimates?", "Yes. Tell us about your project and McCutcheon Services will provide a free estimate. Call 352-843-3665 or email McCutcheonServicesLLC@gmail.com."),
 ("Do you take residential and commercial jobs?", "Yes. We work on residential and commercial projects, from a single backyard trench to site work for contractors."),
]

def home():
    core = [SV[s] for s in ("utility-trenching","excavation","grading","drainage","site-preparation")]
    cards = ''.join(svc_card(s, i) for i, s in enumerate(core))
    cards += (f'<div class="card cta" data-r style="--d:2"><h3 style="font-size:30px">Ready to break ground?</h3><p>Tell us about your project and McCutcheon Services will provide a free estimate.</p>'
              f'<a class="btn dk" href="{R}contact/#estimate">Request a quote {ic("arrow")}</a></div>')
    mq = ''.join(f'<span>{E(s["name"])}<i></i></span>' for s in SERVICES)
    body = f'''
<section class="hero" aria-label="Introduction"><div class="hero-bg">{img("hero-palms","100vw",lazy=False)}</div>
<div class="wrap"><div>
<div class="xp"><b data-to="10">10</b><span>Years industry<br>experience</span></div>
<h1><span class="ln"><span>Quality work.</span></span><span class="ln"><span>Dependable service.</span></span></h1>
<p class="lead">Underground utility &amp; excavation in Ocala, Florida. Utility trenching, excavation, grading, drainage and site work for builders, contractors and property owners across Marion and surrounding counties.</p>
<div class="ctas"><a class="btn" href="{R}contact/#estimate">Get a free estimate {ic("arrow")}</a><a class="btn ghost" href="{TEL}">{ic("phone")} {B["phone_plain"]}</a></div>
<div class="trust"><span>{ic("check")}Free estimates</span><span>{ic("check")}Residential &amp; commercial</span><span>{ic("clock")}{B["hours"]}</span><span>{ic("pin")}Marion &amp; surrounding counties</span></div>
</div>
</div>
<div class="qbar" id="quote"><div class="qhd"><h2>Get a Quote</h2><p class="sub">Serving Marion and surrounding counties</p><p class="fnote">Opens your email app, filled in. Nothing is sent until you press send.</p></div>{quote_form("hq", compact=True)}</div>
</section>
<div class="mq" aria-hidden="true"><div class="mq-t">{mq}{mq}</div></div>

<section class="sec dark on-dark"><span class="bgword" aria-hidden="true">DIG IN</span><div class="wrap split">
<div class="stack" data-r><div class="frame tall">{img("trench-fence")}<span class="cap">{E(PHOTOS["trench-fence"][1])}</span></div><div class="f2 frame">{img("trailer","25vw")}</div></div>
<div data-r style="--d:1"><span class="kick o">Our mission</span><h2>About McCutcheon Services</h2>
<p class="lead">{E(B["mission"])}</p>
<p style="color:#d9d3cf">{E(B["gbp_desc"])}</p>
<div class="owner"><img src="{R}images/logo-badge.webp" alt="McCutcheon Services badge logo with excavator" loading="lazy" width="74" height="74"><div><b>{E(B["owner"])}</b><span>McCutcheon Services, LLC. · Ocala, FL</span></div></div>
<div class="ctas" style="margin-top:26px"><a class="btn" href="{R}about/">More about us {ic("arrow")}</a></div></div></div></section>

<section class="sec dark2 on-dark"><div class="wrap"><div class="sh" data-r><span class="kick o">Services</span><h2>Our Excavation Services</h2>
<p>Five core services, {len(SERVICES)} dedicated pages. Each one explains what&rsquo;s involved, how the job runs and what to ask.</p></div>
<div class="cards">{cards}</div>
<div class="ctas" style="margin-top:34px" data-r><a class="btn" href="{R}services/">See all {len(SERVICES)} services {ic("arrow")}</a></div></div></section>

<section class="sec or"><span class="bgword" aria-hidden="true">McCUTCHEON</span><div class="wrap">
<div class="stats" data-r>
<div class="stat"><b data-to="10">10</b><span>Years industry experience</span></div>
<div class="stat"><b data-to="{len(SERVICES)}">{len(SERVICES)}</b><span>Services, each with its own page</span></div>
<div class="stat"><b data-to="200" data-suf="ft">200ft</b><span>Utility trench on one client&rsquo;s property</span></div>
<div class="stat"><b>Free</b><span>Estimates on every project</span></div></div></div></section>

<section class="sec gy"><div class="wrap two" style="align-items:start">
<div data-r><span class="kick o">How a job runs</span><h2>From the first call to clean backfill</h2><p class="lead">Every job follows the same simple path, so you always know what&rsquo;s next and when we&rsquo;ll be there.</p>
<div class="frame" style="margin-top:30px">{img("trench-pipe")}<span class="cap">{E(PHOTOS["trench-pipe"][1])}</span></div></div>
<div class="proc">
<div class="step"><h3>Tell us about the project</h3><p>Call {B["phone_plain"]} or send the estimate form. Residential or commercial, big or small.</p></div>
<div class="step"><h3>Free estimate</h3><p>We go over the scope, the site and the schedule, and give you a free estimate.</p></div>
<div class="step"><h3>Locates before digging</h3><p>Public lines are marked through Sunshine 811 before any digging, and private lines you know about are flagged.</p></div>
<div class="step"><h3>We show up when scheduled</h3><p>The right equipment, on the day we said. Clients notice: &ldquo;showed up when he said he would.&rdquo;</p></div>
<div class="step"><h3>Dig, grade, drain, backfill</h3><p>The work is done to depth and to spec, then backfilled and cleaned up.</p></div>
</div></div></section>

<section class="sec cr"><div class="wrap">{locator()}</div></section>

<section class="sec or"><div class="wrap"><div class="sh" data-r><span class="kick">Projects</span><h2>Our Work</h2><p>Completed excavation, trenching, grading, drainage, and site work for builders, contractors, and property owners.</p></div>
{gallery(["operator-field","yard-wide","trench-sunset","driveway-sunset","dirt-grade","yard-machine"], {"operator-field":"w2","yard-wide":"w2","trench-sunset":"h2","driveway-sunset":"w2","dirt-grade":"h2","yard-machine":"w2"})}
<div class="ctas" style="margin-top:30px"><a class="btn dk" href="{R}projects/">See all project photos {ic("arrow")}</a></div></div></section>

<section class="sec or2"><div class="wrap"><div class="sh" data-r style="display:flex;justify-content:space-between;align-items:flex-end;gap:24px;max-width:none;flex-wrap:wrap"><div style="max-width:640px"><span class="kick">Client Reviews</span><h2>Read what our clients have to say</h2></div>{gbp_link()}</div>
{review_cards()}<div class="ctas" style="margin-top:30px"><a class="btn dk" href="{R}reviews/">All client reviews {ic("arrow")}</a></div></div></section>

<section class="sec dark on-dark"><div class="wrap split">
<div data-r><span class="kick o">Service areas</span><h2>Serving Marion and surrounding counties</h2><p class="lead" style="color:#e4ddd8">Based in Ocala. Every town below has its own page with local notes on soil, water and the kind of work it needs.</p>
<div class="chips" style="margin-top:22px">{"".join(f'<a href="{area_url(a["slug"])}">{ic("pin")}{E(a["name"])}</a>' for a in AREAS)}</div></div>
<div data-r style="--d:1">{area_map()}</div></div></section>

<section class="sec gy"><div class="wrap two" style="align-items:start"><div data-r><span class="kick o">Quick answers</span><h2>Questions people ask first</h2><p class="lead">Short, straight answers. There&rsquo;s a full FAQ, plus a FAQ on every service page.</p>
<div class="ctas"><a class="btn ln" href="{R}faq/">Full FAQ {ic("arrow")}</a></div></div><div data-r style="--d:1">{faq_html(HOME_FAQ)}</div></div></section>
{cta_band()}'''
    lds = [biz_ld(), {"@context":"https://schema.org","@type":"WebSite","@id":BASE+"#site","name":B['name'],"url":BASE,"publisher":{"@id":BASE+"#business"}}, faq_ld(HOME_FAQ)]
    return page("", "McCutcheon Services, LLC. | Underground Utility & Excavation in Ocala, FL",
                "Ocala, FL underground utility and excavation contractor: utility trenching, excavation, grading, drainage and site work across Marion and surrounding counties. Free estimates: 352-843-3665.",
                body, cur="", extra_ld=lds)
