from b2_layout import *

LOCATE = [  # APWA uniform color code used by Sunshine 811 locators
 ("#E4002B","Red","Electric","Electric power lines, cables, conduit and lighting cables."),
 ("#FFD100","Yellow","Gas & oil","Gas, oil, steam, petroleum or other gaseous materials."),
 ("#FF8200","Orange","Communication","Communication, alarm or signal lines, cables or conduit (phone, cable TV, fiber)."),
 ("#0057B8","Blue","Potable water","Drinking water lines."),
 ("#00843D","Green","Sewer & drain","Sewer and storm drain lines."),
 ("#7D3F98","Purple","Reclaimed water","Reclaimed water, irrigation and slurry lines."),
 ("#F4F4F4","White","Proposed dig","Proposed excavation: the dig area is outlined in white before the locate."),
 ("#F7A1C1","Pink","Survey","Temporary survey markings."),
]
def locator(h2="What do the 811 paint colors in my yard mean?"):
    tabs = ''.join(f'<button role="tab" aria-selected="false" tabindex="-1" data-c="{c}" data-n="{n} · {w}" data-t="{w}" data-p="{E(p)}"><i style="--c:{c}"></i>{n}</button>' for c, n, w, p in LOCATE)
    return (f'<div class="loc" data-loc><div data-r><span class="kick o">Before we dig</span><h2>{E(h2)}</h2>'
      f'<p class="lead">Florida law (Chapter 556, Florida Statutes) requires the excavator to notify Sunshine 811 at least two full business days before digging. Utility owners then mark their buried lines with paint and flags in a standard color code. Tap a color to see what it marks.</p>'
      f'<div class="lchips" role="tablist" aria-label="Utility marking colors">{tabs}</div>'
      f'<p style="font-size:15px;color:var(--mut)">Private lines on your side of the meter, like irrigation, well, septic and lines to outbuildings, usually aren\u2019t marked. Point them out before work starts.</p></div>'
      f'<div class="lpanel" role="tabpanel" aria-live="polite" data-r style="--d:1"><span class="flag" aria-hidden="true"></span><span class="lw"></span><h3 style="font-size:34px;margin-top:10px"></h3><p></p>'
      f'<p style="font-size:14px;color:#bbb;margin-top:22px">Uniform color code (APWA) used by Sunshine 811 locators in Florida.</p></div></div>')

GAL = ["hero-palms","operator-field","trench-pipe","driveway-sunset","dirt-grade","trailer","yard-machine","trench-sunset","trench-fence","yard-wide"]
LAY = {"operator-field":"w2","trench-pipe":"h2","driveway-sunset":"w2","trench-sunset":"h2","yard-wide":"w2"}
def gallery(keys=GAL, lay=None):
    L = lay or LAY
    out = []
    for k in keys:
        alt, cap = PHOTOS[k]
        out.append(f'<button class="{L.get(k,"")}" data-full="{R}images/{k}.webp" aria-label="Open photo: {E(alt)}">{img(k,"(max-width:760px) 50vw, 25vw")}</button>')
    return '<div class="gal mas">' + ''.join(out) + '</div>'

def review_cards(rs=REVIEWS, cls=''):
    return f'<div class="revs {cls}">' + ''.join(
        f'<blockquote class="rq" data-r style="--d:{i}"><p>{E(r["text"])}</p><footer>{E(r["name"])}<span>Client review</span></footer></blockquote>' for i, r in enumerate(rs)) + '</div>'

def gbp_link(txt="Find McCutcheon Services on Google"):
    return f'<a class="gbp" href="{B["gbp"]}" target="_blank" rel="noopener">{ic("google")}<span><b>{E(txt)}</b><br><small>Google Business Profile · Be the first to leave a Google review</small></span></a>'

# stylized 9-county service map (pins at approximate county centers)
PTS = {"levy-county":(29.28,-82.78),"alachua-county":(29.67,-82.36),"putnam-county":(29.61,-81.74),"flagler-county":(29.47,-81.29),
       "marion-county":(29.21,-82.06),"citrus-county":(28.85,-82.52),"sumter-county":(28.70,-82.08),"lake-county":(28.76,-81.71),"volusia-county":(29.06,-81.15)}
def proj(lat, lng):
    x = (lng + 83.0) / (83.0 - 80.95) * 820 + 90
    y = (29.85 - lat) / (29.85 - 28.55) * 520 + 60
    return round(x), round(y)
def area_map():
    pins, links = [], []
    order = list(PTS)
    for k in order:
        la, lo = PTS[k]; x, y = proj(la, lo); a = AR[k]
        if k != 'marion-county':
            hx, hy = proj(*PTS['marion-county'])
            links.append(f'<line x1="{hx}" y1="{hy}" x2="{x}" y2="{y}" stroke="#F08234" stroke-opacity=".35" stroke-width="2" stroke-dasharray="6 6"/>')
        hq = ' hq' if k == 'marion-county' else ''
        nm = a["name"].replace(" County", "")
        pins.append(f'<g class="pin{hq}"><a href="{area_url(k)}"><circle class="pulse" cx="{x}" cy="{y}" r="18"></circle><circle class="p" cx="{x}" cy="{y}" r="12"></circle>'
                    f'<text x="{x}" y="{y+40}" text-anchor="middle">{E(nm)}</text></a></g>')
    return (f'<div class="mapw" data-r><svg viewBox="0 0 1000 640" role="img" aria-label="Stylized map of the 9 Florida counties McCutcheon Services serves: Levy, Alachua, Putnam, Flagler, Marion, Citrus, Sumter, Lake and Volusia">'
      f'<rect x="20" y="20" width="960" height="600" rx="18" fill="#353535" stroke="#F08234" stroke-width="3" stroke-dasharray="10 6"/>'
      f'<text x="60" y="70" fill="#aaa" style="font:400 20px var(--f);letter-spacing:.2em">9 COUNTIES · CENTRAL &amp; NORTH CENTRAL FLORIDA</text>'
      f'<text x="60" y="590" fill="#8a9" style="font:400 16px var(--f);letter-spacing:.2em">&#8592; GULF</text><text x="940" y="590" text-anchor="end" fill="#8a9" style="font:400 16px var(--f);letter-spacing:.2em">ATLANTIC &#8594;</text>'
      + ''.join(links) + ''.join(pins) + '</svg><span class="note">Stylized, approximate county positions, not to scale · Home base: Ocala, Marion County</span></div>')
