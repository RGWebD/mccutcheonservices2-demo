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
        out.append(f'<button class="{L.get(k,"")}" data-full="{R}images/{k}.webp" data-cap="{E(cap)}" aria-label="Open photo: {E(cap)}"><figure style="margin:0;height:100%">{img(k,"(max-width:760px) 50vw, 25vw")}<figcaption>{E(cap)}</figcaption></figure></button>')
    return '<div class="gal mas">' + ''.join(out) + '</div>'

def review_cards(rs=REVIEWS, cls=''):
    return f'<div class="revs {cls}">' + ''.join(
        f'<blockquote class="rq" data-r style="--d:{i}"><p>{E(r["text"])}</p><footer>{E(r["name"])}<span>Client review</span></footer></blockquote>' for i, r in enumerate(rs)) + '</div>'

def gbp_link(txt="Find McCutcheon Services on Google"):
    return f'<a class="gbp" href="{B["gbp"]}" target="_blank" rel="noopener">{ic("google")}<span><b>{E(txt)}</b><br><small>Google Business Profile · Be the first to leave a Google review</small></span></a>'

# stylized Marion County map
PTS = {"ocala":(29.187,-82.140),"silver-springs":(29.216,-82.057),"belleview":(29.055,-82.062),"dunnellon":(29.049,-82.461),"mcintosh":(29.449,-82.220),"reddick":(29.369,-82.199)}
def proj(lat, lng):
    x = (lng + 82.56) / (82.56 - 81.62) * 860 + 70
    y = (29.55 - lat) / (29.55 - 28.95) * 560 + 40
    return round(x), round(y)
def area_map():
    outline = [(29.52,-82.53),(29.52,-81.74),(29.44,-81.66),(29.30,-81.64),(29.10,-81.68),(28.96,-81.66),(28.96,-82.30),(29.00,-82.46),(29.06,-82.53),(29.28,-82.54)]
    pts = ' '.join(f'{x},{y}' for x, y in (proj(*p) for p in outline))
    pins = []
    for k, (la, lo) in PTS.items():
        x, y = proj(la, lo); a = AR[k]
        hq = ' hq' if k == 'ocala' else ''
        dx = -20 if k in ('silver-springs',) else 20
        anchor = 'end' if k in ('silver-springs',) else 'start'
        dy = -18 if k == 'silver-springs' else 10
        pins.append(f'<g class="pin{hq}"><a href="{area_url(k)}"><circle class="pulse" cx="{x}" cy="{y}" r="18"></circle><circle class="p" cx="{x}" cy="{y}" r="12"></circle>'
                    f'<text x="{x+dx}" y="{y+dy}" text-anchor="{anchor}">{E(a["name"])}</text></a></g>')
    fx, fy = proj(29.20, -81.80)
    return (f'<div class="mapw" data-r><svg viewBox="0 0 1000 640" role="img" aria-label="Stylized map of Marion County, Florida showing Ocala, Silver Springs, Belleview, Dunnellon, McIntosh and Reddick">'
      f'<defs><pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><line x1="0" y1="0" x2="0" y2="10" stroke="#3f4a3a" stroke-width="3"/></pattern></defs>'
      f'<polygon points="{pts}" fill="#353535" stroke="#F08234" stroke-width="3" stroke-dasharray="10 6"/>'
      f'<ellipse cx="{fx}" cy="{fy}" rx="150" ry="150" fill="url(#hatch)" opacity=".8"/><text x="{fx}" y="{fy+4}" text-anchor="middle" fill="#9fae95" style="font:400 22px var(--f);letter-spacing:.12em">OCALA NATIONAL FOREST</text>'
      f'<text x="70" y="40" fill="#aaa" style="font:400 20px var(--f);letter-spacing:.2em">MARION COUNTY · FLORIDA</text>'
      + ''.join(pins) + '</svg><span class="note">Stylized, approximate positions, not to scale</span></div>')
