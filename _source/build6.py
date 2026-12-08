#!/usr/bin/env python3
"""Ocean Paradise — concept 6: editorial residence style (structure & motion modelled on era-residence.com), OPR content."""
import os, html
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'build.py'), encoding='utf-8').read()
exec(src.split('# ------------------------------------------------------------------ chrome')[0])
OUT = os.path.join(HERE, '..')
E = html.escape
WA = 'https://wa.me/255774440990'
OLD = 'https://oceanparadisezanzibar.com/'
MYRES = 'https://oceanparadiseresort.securedreservations.com/'
LOGO = '<img src="assets/img/opr-logo-colour.png" alt="Ocean Paradise Resort &amp; Spa Zanzibar" width="180" height="70">'
EMB = '<img src="assets/img/opr-emblem.png" alt="">'
EMBW = '<img src="assets/img/opr-emblem-white.png" alt="">'

MENU = [('Stay','rooms.html','98 roundhouses','Superior-Exterior-3-820x600.jpg'),('Dining','dining.html','3 restaurants · 2 bars','restaurant6.jpg'),
        ('Ocean &amp; spa','recreation.html','diving · wellness','beach7.jpg'),('Weddings','weddings.html','honeymoons','weddings2.jpg'),
        ('Groups','conference.html','conference','2017/12/AMP_9066.jpg'),('Offers','offers.html','book direct','beach5.jpg'),
        ('Zanzibar','zanzibar.html','the spice island','resort4.jpg'),('The resort','about.html','our story','resort5.jpg')]

def chrome():
    ring = ('<svg class="ring" viewBox="0 0 100 100"><defs><path id="rp" d="M50,50 m-40,0 a40,40 0 1,1 80,0 a40,40 0 1,1 -80,0"/></defs>'
            '<text><textPath href="#rp">Ocean Paradise · Resort &amp; Spa · Zanzibar ·</textPath></text></svg>')
    ms = ''.join(f'<a class="m" href="{h}"><small>0{i+1}</small>{t} <em>{s}</em></a>' for i, (t, h, s, im) in enumerate(MENU))
    mi = ''.join(f'<img src="{I(im)}" alt=""{" class=on" if i == 0 else ""}>' for i, (t, h, s, im) in enumerate(MENU))
    sub = ''.join(f'<a href="{h}">{t}</a>' for t, h in [('Home','index.html'),('Gallery','gallery.html'),('Community','community.html'),('Find us','locate.html'),('Contact','contact.html'),('Careers','careers.html'),('My reservation',MYRES)])
    return f'''<div id="ld"><div class="in">{LOGO}<div class="n">000</div></div></div>
<div class="rail"><a class="seal" href="index.html" aria-label="Ocean Paradise home">{ring}{EMBW}</a><div class="cnt">01</div><div class="bar"><i></i></div><div class="scr">Scroll</div></div>
<div class="tr"><a class="big" href="#" data-book>Book<br>your stay</a><div class="sm"><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a><a href="contact.html">Contact</a></div></div>
<button class="mbtn" data-menu aria-label="Open menu">Menu<i></i></button>
<div id="menu" data-lenis-prevent><button class="x">Close<i>×</i></button><div class="l">{ms}<div class="sub">{sub}</div></div><div class="r">{mi}<div class="card">{LOGO}</div></div></div>'''

def footer(img='mr1.jpg'):
    return f'''<footer data-sec><div class="topimg"><img src="{I(img)}" alt="" loading="lazy"></div>
<div class="emb">{EMBW}</div><a class="tel" href="tel:+255245504000">+255 24 550 4000</a>
<div class="addr lb">Kiwengwa Road, Pwani Mchangani<br>North East Coast, Zanzibar, Tanzania</div>
<div class="lb" style="margin-top:14px"><a href="{WA}" target="_blank" rel="noopener">WhatsApp +255 774 440 990</a> · <a href="mailto:info@oceanparadisezanzibar.com">info@oceanparadisezanzibar.com</a></div>
<a class="lg" href="index.html">{LOGO}</a>
<div class="row lb"><div>Ocean Paradise Resort &amp; Spa<br>© 2026 All rights reserved<br><a href="privacy.html">Privacy policy</a>, <a href="terms.html">Terms</a></div>
<nav><a href="rooms.html">Stay</a><a href="dining.html">Dining</a><a href="recreation.html">Ocean &amp; spa</a><a href="offers.html">Offers</a><a href="gallery.html">Gallery</a><a href="https://www.instagram.com/oceanparadisezanzibar/" target="_blank" rel="noopener">Instagram</a><a href="https://www.facebook.com/oceanparadisezanzibar" target="_blank" rel="noopener">Facebook</a></nav>
<div>Partially owned &amp; managed by<br><span class="gulf"><img src="{I('members.png')}" alt="Gulf Hotels Group"></span></div></div></footer>'''

PAGES = []
def page(fname, title, body, desc='', foot='mr1.jpg'):
    doc = f'''<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc or 'Ocean Paradise Resort & Spa, Zanzibar: 98 roundhouses in tropical gardens on the Indian Ocean.')}">
<script>document.documentElement.classList.add('js')</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400;100..125,500&family=Instrument+Serif:ital@0;1&family=Pinyon+Script&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
</head><body>
{chrome()}
<main>
{body}
</main>
{footer(foot)}
<div id="lb"><img alt=""><button class="x" aria-label="Close">×</button><button class="p" aria-label="Previous">‹</button><button class="n" aria-label="Next">›</button><div class="c"></div></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js"></script>
<script src="assets/app.js"></script>
</body></html>'''
    with open(os.path.join(OUT, fname), 'w', encoding='utf-8') as f:
        f.write(doc)
    PAGES.append(fname)

def lines(t): return ''.join(f'<span class="ln"><span>{x}</span></span>' for x in t.split('|'))
def bookform():
    return '''<form class="bookform bk"><label><span>Arrive</span><input type="date" name="ci" required></label><label><span>Depart</span><input type="date" name="co" required></label>
<label><span>Adults</span><select name="ad"><option>1</option><option selected>2</option><option>3</option><option>4</option></select></label>
<label><span>Children</span><select name="ch"><option>0</option><option>1</option><option>2</option><option>3</option></select></label>
<button type="submit">Check availability</button><div class="ages">Ages of children at check-in: <span class="ages-in"></span></div></form>'''

os.makedirs(OUT, exist_ok=True)

# ====================================================================== HOME
REASONS = [
  ('The best beach','beach7.jpg','A white-sand beach at the end of the garden, on Zanzibar\'s North East coast, with the Indian Ocean the colour of glass.'),
  ('Roundhouse living','Superior-Exterior-3-820x600.jpg','Ninety-eight traditional African roundhouses under hand-thatched makuti roofs, each with patio doors onto a balcony or terrace.'),
  ('The Spice Island','resort4.jpg','Stone Town, the spice farms and Jozani Forest are all within reach, booked through our tour office.'),
  ('Rooted since 2004','photo1.jpg','From the day we opened, a mosque, a school, a dispensary and a maternity clinic, built with the village of Pwani Mchangani.'),
]
rs_h = ''.join(f'<h2 class="{"on" if i==0 else ""}">{t}</h2>' for i, (t, im, p) in enumerate(REASONS))
rs_i = ''.join(f'<img src="{I(im)}" alt=""{" class=on" if i==0 else ""}>' for i, (t, im, p) in enumerate(REASONS))
rs_p = ''.join(f'<p class="{"on" if i==0 else ""}">{p}</p>' for i, (t, im, p) in enumerate(REASONS))

ROOM_IMG = {'standard-garden':'garden4-820x600.jpg','superior-garden':'Exterior-Standard-Superior-Garden-Rooms.-820x600.jpg','superior-garden-family':'All-Rooms-Interior-Twin.-820x600.jpg','superior':'Superior-Exterior-3-820x600.jpg','superior-seafront':'Superior-Seafront-Exterior-820x600.jpg','junior-suite':'Junior-Suite-820x600.jpg'}
r_info = ''.join(f'''<div class="info"><span class="lb">Guests</span><b>Up to {dict(r['spec']).get('Max guests')}</b><span class="lb">Size</span><b>{dict(r['spec']).get('Size')}</b><span class="lb">To the beach</span><b>{dict(r['spec']).get('To the beach')}</b></div>''' for r in ROOMS)
r_ph = ''.join(f'<img src="{I(ROOM_IMG[r["slug"]])}" alt="">' for r in ROOMS)
r_rt = ''.join(f'<div class="rt">{r["card"]}<br><a class="btn" href="room-{r["slug"]}.html">Explore {E(r["name"])}</a></div>' for r in ROOMS)
r_nm = ''.join(f'<h2 data-chars>{E(r["name"].replace(" (Deluxe)",""))}</h2>' for r in ROOMS)

GATED = [('Swimming pool','beach7.jpg'),('Spa &amp; wellness','Spa-Jacuzzi.jpg'),('Dive centre','recration-1.jpg'),('Restaurants','jr1.jpg'),('Tropical gardens','garden6-820x600.jpg'),('Live music','restaurant6.jpg')]
g_im = ''.join(f'<img class="bg" src="{I(im)}" alt="">' for t, im in GATED)
g_ls = ''.join(f'<a href="recreation.html">{t}</a>' for t, im in GATED)

home = f'''<section class="hero" data-sec><div class="st">
<div class="pic"><video class="day" autoplay muted loop playsinline preload="auto" disablepictureinpicture tabindex="-1" poster="assets/video/film-poster.jpg"><source src="assets/video/film-720.mp4" type="video/mp4" media="(max-width: 900px)"><source src="assets/video/film-1080.mp4" type="video/mp4"></video><img class="night" src="{I('jr1.jpg')}" alt=""></div>
<div class="ttl"><h1 data-chars>{lines('Ocean|Paradise')}</h1><span class="sc">Zanzibar</span></div>
<div class="mid"><span class="cs">Where gardens</span><div class="dn"><button class="on" data-m="day">By day</button><i></i><button data-m="night">By night</button></div><span class="cs">meet the sea</span></div>
<a class="hot" href="recreation.html" style="left:24%;top:58%"><span>The beach</span></a><a class="hot" href="rooms.html" style="left:62%;top:44%"><span>Roundhouses</span></a><a class="hot" href="dining.html" style="left:78%;top:66%"><span>Restaurants</span></a>
<a class="circ" href="#" data-book><svg viewBox="0 0 150 150"><circle cx="75" cy="75" r="70"/></svg>Check<br>availability</a>
</div></section>

<section class="reasons" data-sec>
<div class="arc"><svg class="curv" viewBox="0 0 1300 420"><defs><path id="cp" d="M60,400 A720,720 0 0,1 1240,400"/></defs><text text-anchor="middle"><textPath href="#cp" startOffset="50%">Four reasons to choose Ocean Paradise</textPath></text></svg>
<div class="ctr"><div class="row lb"><span>Zanzibar</span>{EMB}<span>Indian Ocean</span></div><div class="vl"></div><div class="lb">A place to slow down,<br>year after year</div></div></div>
<div class="rs" style="--n:{len(REASONS)}"><div class="st"><div class="bigt">{rs_h}</div><div class="fr">{rs_i}</div>
<div class="pg"><span class="a">1</span><i><b></b></i><span>{len(REASONS)}</span></div><div class="tx">{rs_p}</div><div class="foot lb">Book direct &amp; save 10%<a class="btn" href="#" data-book>Check availability</a></div></div></div></section>

<section class="bleed" data-sec><img src="{I('beach5.jpg')}" alt=""></section>

<section class="concept" data-sec><div class="bloom a"><img src="{I('garden2-820x600.jpg')}" alt=""></div><div class="bloom b"><img src="{I('garden5-820x600.jpg')}" alt=""></div><div class="bloom c"><img src="{I('beach1.jpg')}" alt=""></div>
<span class="lb">The resort</span><h2 data-lines>{lines('Ocean Paradise is a five-star resort|of 98 roundhouses, set in six and a half|hectares of tropical gardens on the Indian Ocean')}</h2>
<p class="rv">Built in the style of a traditional African roundhouse, <em>with every modern comfort inside</em>: thatched makuti roofs, a waterfall feature and one of the largest pools on the island.</p><div class="emb">{EMB}</div></section>

<section class="place" data-sec><div class="st"><div class="pic"><img src="{I('resort5.jpg')}" alt=""></div><div class="flower"><img src="{I('garden3-820x600.jpg')}" alt=""></div>
<div class="word"><span class="sm lb">Kiwengwa · Pwani Mchangani</span><h2 data-chars>{lines('North|East|Coast')}</h2></div>
<a class="cta round" href="locate.html">How to<br>get here</a>
<div class="route"><svg viewBox="0 0 760 170"><path d="M10,140 C90,150 140,120 210,124 S330,150 390,118 S500,70 560,92 S690,120 750,60"/>
<g class="pt"><circle cx="40" cy="142" r="4"/><text x="18" y="112">Stone Town</text><text class="t2" x="18" y="126">History &amp; bazaars</text></g>
<g class="pt"><circle cx="230" cy="125" r="4"/><text x="200" y="96">Zanzibar Airport</text><text class="t2" x="200" y="110">≈ 45 min</text></g>
<g class="pt"><circle cx="420" cy="104" r="4"/><text x="392" y="74">Jozani Forest</text><text class="t2" x="392" y="88">Red Colobus</text></g>
<g class="pt"><circle cx="750" cy="60" r="7"/><text x="640" y="30">Ocean Paradise</text><text class="t2" x="640" y="44">North East Coast</text></g></svg></div>
<div class="bot cs">Between the spice farms &amp; the sea</div></div></section>

<section class="pano" data-sec><img src="{I('zanzibar.jpg')}" alt=""><div class="cap"><div class="lb">Unguja · Zanzibar archipelago</div><div class="cs">The Spice Island</div></div></section>

<section class="rooms" data-sec><div>{r_info}</div><div class="ph">{r_ph}</div><div>{r_rt}</div>
<div class="name">{r_nm}</div><div class="pg"><button class="prev" aria-label="Previous room">‹</button><span class="a">1</span><span>/</span><span>{len(ROOMS)}</span><button class="next" aria-label="Next room">›</button></div></section>

<section class="gated" data-sec>{g_im}<div class="l"><span class="lb">The resort</span><h2>Palm-lined paths connect the roundhouses to the pool, the spa and the sand, so the resort feels like a village by the sea</h2></div>
<div class="list"><span class="lb">Ocean Paradise</span>{g_ls}</div><a class="cta round" href="#" data-book>Book<br>now</a></section>

<section class="detail" data-sec><div class="blk"></div><div class="p1"><img src="{I('oc-rest1.jpg')}" alt=""></div><div class="p2"><img src="{I('mr1.jpg')}" alt=""></div>
<div class="t rv"><h2>Seafood from the village fishermen, Swahili spice and long lunches on the sand</h2><p>Three restaurants and two bars, from panoramic breakfasts two floors up at the Ocean Restaurant to Mawimbi on the beach and a swim-up pool bar.</p><a class="btn" href="dining.html">Restaurants &amp; bars</a></div></section>

<section class="collage" data-sec><div class="st"><div class="f fb1"><img src="{I('garden7-820x600.jpg')}" alt=""></div><div class="f fb2"><img src="{I('garden1-820x600.jpg')}" alt=""></div>
<div class="f f1"><img src="{I('weddings2.jpg')}" alt=""></div><div class="f f2"><img src="{I('Spa-Reception.jpg')}" alt=""></div>
<div class="q cs">Say yes <span class="sc">barefoot</span> on the sand</div></div></section>

<section class="arch" data-sec><img src="{I('Junior-Suite-820x600.jpg')}" alt=""><div class="t"><h2 data-lines>{lines('Round chalets under hand-thatched|makuti roofs, among landscaped gardens|and bright bougainvillea')}</h2><span class="lb">Ocean Paradise Resort &amp; Spa · since 2004</span></div><a class="cta round" href="about.html">Our<br>story</a></section>

<section class="sec plum" data-sec style="text-align:center"><span class="lb">Book direct · save 10%</span><h2 class="cs" style="font-size:clamp(50px,7vw,110px);margin:18px 0 40px">Your stay <span class="sc" style="color:#E59AC0">begins here</span></h2>{bookform()}</section>'''
page('index.html', 'Ocean Paradise Resort & Spa · Zanzibar', home)

# ====================================================================== INNER
def ihero(img, title, sc, crumbs, lead=''):
    cr = '<a href="index.html">Home</a>' + ''.join(f' / <a href="{h}">{t}</a>' if h else f' / {t}' for t, h in crumbs)
    return f'''<section class="ihero" data-sec><div class="st"><div class="pic"><img src="{I(img)}" alt=""></div>
<div class="ttl"><h1 data-chars>{lines(title)}</h1>{f'<span class="sc">{sc}</span>' if sc else ''}</div><div class="crumb lb">{cr}</div>{f'<p class="lead">{lead}</p>' if lead else ''}</div></section>'''
def state(label, h, p=''):
    return f'<section class="sec" data-sec><div class="state"><div class="emb">{EMB}</div><span class="lb">{label}</span><div style="height:16px"></div><h2 data-lines>{lines(h)}</h2>{f"<p class=rv>{p}</p>" if p else ""}</div></section>'
def hd(label, h, p=''): return f'<div class="hd"><span class="lb">{label}</span><h2 data-chars>{h}</h2>{f"<p>{p}</p>" if p else ""}</div>'
def g4(items): return '<div class="grid4 rv">' + ''.join(f'<div><span class="lb">{a}</span><b>{b}</b></div>' for a, b in items) + '</div>'
def lst(items): return '<ul class="list rv">' + ''.join(f'<li><div><b>{a}</b>{f"<span>{b}</span>" if b else ""}</div><time class="lb">{c}</time></li>' for a, b, c in items) + '</ul>'
def amen(): return '<div class="amen rv">' + ''.join(f'<div>{a}</div>' for a in AMEN) + '</div>'
def duo(img, label, h, ps, rev=False, extra=''):
    return f'<section class="sec" data-sec><div class="duo{" rev" if rev else ""}"><div class="im"><img src="{I(img)}" alt="" loading="lazy"></div><div class="rv"><span class="lb">{label}</span><h2>{h}</h2>{"".join(f"<p>{p}</p>" for p in ps)}{extra}</div></div></section>'
def strip(imgs): return '<section data-sec style="padding:0 0 16vh"><div class="strip" data-lb-group>' + ''.join(f'<figure data-lb><img src="{I(x)}" alt="" loading="lazy"></figure>' for x in imgs) + '</div></section>'
def tiles(items): return '<div class="tiles">' + ''.join(f'<a class="tile rv" href="{h}"><div class="im"><img src="{I(im)}" alt="" loading="lazy"></div><span class="lb">{s}</span><h3>{t}</h3><p>{p}</p></a>' for im, s, t, p, h in items) + '</div>'
def nxt(t, h, img): return f'<a class="nextp" href="{h}"><img src="{I(img)}" alt="" loading="lazy"><div class="t"><span class="lb">Next</span><h3>{t}</h3></div></a>'
def notes(items): return lst([(a, b, '') for a, b in items])
BOOKBTN = f'<div class="btns"><a class="btn" href="#" data-book>Book now</a><a class="btn" href="{WA}" target="_blank" rel="noopener">WhatsApp</a></div>'

comp = ''.join(f"<tr><td><a href='room-{r['slug']}.html'>{E(r['name'])}</a></td><td>{dict(r['spec']).get('Size')}</td><td>{dict(r['spec']).get('Max guests')}</td><td>{dict(r['spec']).get('Beds')}</td><td>{dict(r['spec']).get('To the beach')}</td></tr>" for r in ROOMS)
page('rooms.html', 'Rooms & Suites · Ocean Paradise Zanzibar', f'''{ihero('Superior-Exterior-3-820x600.jpg','Rooms|& Suites','roundhouses',[('Stay',None)],'Ninety-eight traditional African roundhouses with every modern comfort inside.')}
{state('Stay','Every room is a roundhouse under a|hand-thatched makuti roof, with patio|doors onto a balcony or terrace','The upper terraces sit among the gardens near reception. The lower terrace is close to the pool and the sand.')}
<section class="rooms" data-sec><div>{r_info}</div><div class="ph">{r_ph}</div><div>{r_rt}</div><div class="name">{r_nm}</div><div class="pg"><button class="prev" aria-label="Previous room">‹</button><span class="a">1</span><span>/</span><span>{len(ROOMS)}</span><button class="next" aria-label="Next room">›</button></div></section>
<section class="sec" data-sec>{hd('Compare','At a glance')}<div class="tblw rv"><table class="tbl"><thead><tr><th>Room</th><th>Size</th><th>Guests</th><th>Beds</th><th>To the beach</th></tr></thead><tbody>{comp}</tbody></table></div></section>
<section class="sec navy" data-sec>{hd('Standard','In every room')}{amen()}</section>
{nxt('Dining','dining.html','restaurant6.jpg')}''')

for k, r in enumerate(ROOMS):
    n = ROOMS[(k + 1) % len(ROOMS)]; sd = dict(r['spec'])
    nm = r['name'].replace(' (Deluxe) Seafront', '|Seafront').replace(' (Deluxe)', '').replace(' Family Unit', '|Family').replace('Superior Garden|', 'Superior|Garden ').replace('Standard Garden', 'Standard|Garden').replace('Superior Garden', 'Superior|Garden').replace('Junior Suite', 'Junior|Suite')
    page(f"room-{r['slug']}.html", f"{r['name']} · Ocean Paradise Zanzibar", f'''{ihero(r['hero'], nm, r['tag'].lower(), [('Stay','rooms.html'),(E(r['name']),None)], r['lead'])}
{state(r['tag'], E(r['lead']).replace('&amp;','&').replace(', ',',|',1), ' '.join(r['body']))}
<section class="sec sky" data-sec>{g4([(a, b) for a, b in r['spec'][:4]])}<div style="height:2px"></div>{g4([(a, b) for a, b in r['spec'][4:]] or [('Category', r['tag'])])}<div class="btns c" style="justify-content:center">{BOOKBTN[18:-6]}</div></section>
{strip(r['gallery'])}
<section class="sec navy" data-sec>{hd('Amenities','In the room')}{amen()}</section>
<section class="sec" data-sec>{hd('Notes','Good to know')}{notes([('Location', sd.get('To the beach') + ' to the beach')] + r['notes'])}</section>
{nxt(E(n['name']), f"room-{n['slug']}.html", n['hero'])}''', r['lead'])

page('dining.html', 'Restaurants & Bars · Ocean Paradise Zanzibar', f'''{ihero('restaurant6.jpg','Restaurants|& Bars','flavours',[('Dining',None)],'Seafood from the village fishermen, Swahili spice and cocktails in the pool.')}
{state('Dining','Breakfast two floors up, lunch on the|sand, dinner under the stars','Three restaurants and two bars. On All Inclusive, drinks are served from 10:00 to 23:00.')}
<section class="sec" data-sec>{tiles([(v['thumb'], v['location'], E(v['name']), v['lead'], f"dining-{v['slug']}.html") for v in VENUES])}</section>
<section class="sec plum" data-sec>{hd('All Inclusive','No wristbands','Upgrade from Half Board: USD 46 per adult and USD 23 per child (3–12) per night; infants free. Everything goes on the docket, 100% discounted.')}<div class="btns c"><a class="btn l" href="offers.html#all-inclusive">Offer details</a></div></section>
<section class="sec" data-sec>{hd('Good to know','Dress codes')}{''.join(f'<details class="acc"><summary>{a}</summary><div class="b">{b}</div></details>' for a, b in [('Breakfast &amp; lunch','Casual, but respectful of other guests and staff.'),('Dinner: gentlemen','Knee-length cargo shorts or trousers, with a shirt that covers the shoulders. No bare feet, tank tops, swimwear or gym wear.'),('Dinner: ladies','A non-transparent summer dress, or knee-length shorts with a top that covers the shoulders and upper body. No bare feet, transparent clothing, mini skirts or shorts, swimwear or gym wear.'),('Children','Children are also asked not to come to dinner barefoot.')])}</section>
{nxt('Ocean &amp; spa','recreation.html','beach7.jpg')}''')

for k, v in enumerate(VENUES):
    n = VENUES[(k + 1) % len(VENUES)]
    nts = ([('Meal plan', v['meal'])] if v.get('meal') else []) + ([('Reservations', v['reserve'])] if v.get('reserve') else []) + [('Dress code', v['dress'][1])]
    nm = v['name'].replace(' Restaurant', '|Restaurant').replace(' & Lounge', '|& Lounge').replace('Pool Bar', 'Pool|Bar')
    page(f"dining-{v['slug']}.html", f"{v['name']} · Ocean Paradise Zanzibar", f'''{ihero(v['hero'], nm, v['location'].lower(), [('Dining','dining.html'),(E(v['name']),None)], v['lead'])}
{state(v['short'], E(v['lead']).replace(', ',',|',1), ' '.join(v['body']))}
<section class="sec sky" data-sec>{hd('Opening hours', 'Hours')}{lst(v['hours'])}<div class="btns c"><a class="btn" href="tel:+255774440990">Call to reserve</a><a class="btn" href="{WA}" target="_blank" rel="noopener">WhatsApp</a></div></section>
{strip(v['gallery'])}<section class="sec" data-sec>{hd('Notes','Good to know')}{notes(nts)}</section>
{nxt(E(n['name']), f"dining-{n['slug']}.html", n['hero'])}''', v['lead'])

page('recreation.html', 'Ocean & Spa · Ocean Paradise Zanzibar', f'''{ihero('beach7.jpg','Ocean|& Spa','wellness',[('Ocean &amp; spa',None)],'Dive the reef, sail the lagoon, then a hot tub, a cold tub and a massage.')}
{state('Health &amp; recreation','Everything begins on the beach: the|dive centre, the sailing boats, the kayaks','The animation team keeps the afternoons lively, and the tour office opens up the rest of the island.')}
<section class="sec sky" data-sec>{hd('Every day','Six ways to spend it')}{lst([('Diving','A PADI-accredited dive company on site, with tuition and certification','On site'),('Windsurf, sail &amp; kayak','Right off the beach','Water sports'),('Dolphin tours','Boat trips along the coast','Boat'),('Beach games','Volleyball, billiards, table tennis','On land'),('Spice Island &amp; Stone Town','Plantations, history and shopping','Tour office'),('Jozani Forest','The rare Red Colobus monkeys','Tour office')])}</section>
{duo('recration-1.jpg','Diving','Learn<br>to dive',['A PADI-accredited dive company runs and supervises every dive trip, with full tuition and certification for beginners.','For the best visibility, come in July, August, February or March.'])}
<div id="spa"></div>{duo('Spa-Jacuzzi.jpg','The spa','An African-<br>themed spa',['Four massage rooms, two Jacuzzis, a steam room and a sauna. Move between the hot and cold tubs, then choose a massage, a facial or a body, hand or foot treatment.'],rev=True)}
{duo('Spa-Fitness-Centre.jpg','Fitness','Keep<br>moving',['The fitness centre is set up for light exercise, with dumbbells up to 14 kg.'])}
{duo('activities3.jpg','Evenings','Music under<br>the stars',['Local bands at the themed dinners at Jahazi, and films and the big match at the Bahari Bar every night.'],rev=True)}
{nxt('Weddings','weddings.html','weddings2.jpg')}''')

page('weddings.html', 'Weddings & Honeymoons · Ocean Paradise Zanzibar', f'''{ihero('weddings2.jpg','Weddings|& Honeymoons','barefoot',[('Weddings',None)],'Say yes on a white-sand beach, with the Indian Ocean behind you.')}
{state('Celebrate','Our sales team looks after everything,|from the ceremony to the celebrations','Then slow down: a lounger by the pool, or a hammock under a shady tree.')}
<section class="sec plum" data-sec>{hd('Honeymoon extras','Three gifts','With an official wedding certificate dated within six months of your stay.')}{lst([('Fruit &amp; flowers','A basket waiting in your room on arrival','01'),('Lobster on the beach','A romantic dinner with sparkling wine','02'),('Couples foot ritual','A massage for two at the spa','03')])}</section>
{duo('weddings1.jpg','Good to know','How the<br>extras work',['Photos, invitations, social media albums and engraved rings can\'t be accepted as proof.','The extras can\'t be exchanged for other services, items, discounts, money or credit.'],extra='<div class="btns"><a class="btn" href="contact.html">Talk to our wedding team</a></div>')}
{strip(['weddings2.jpg','weddings1.jpg','mr2s.jpg','mr1s.jpg','recration-4.jpg'])}
{nxt('Groups','conference.html','2017/12/AMP_9066.jpg')}''')

page('conference.html', 'Conference & Groups · Ocean Paradise Zanzibar', f'''{ihero('meeting-room-1140x469.jpg','Meet by|the ocean','gatherings',[('Groups',None)],'A 415 m² round room for up to 145, a boardroom, and the beach for everything after.')}
{state('Conference &amp; incentives','Fully air-conditioned, with a built-in|screen and projector','Our sales team supports the conference and the social side, from AV technicians to gala dinners.')}
<section class="sec sky" data-sec>{hd('Venues','Two rooms')}<div class="tblw rv"><table class="tbl"><thead><tr><th>Room</th><th>Size</th><th>Theatre</th><th>Dining</th><th>Class</th><th>Board</th><th>U-shape</th></tr></thead><tbody><tr><td>Conference</td><td>415 m²</td><td class="n">145</td><td class="n">110</td><td class="n">100</td><td class="n">42</td><td class="n">45</td></tr><tr><td>Boardroom</td><td>42 m²</td><td class="n">25</td><td class="n">–</td><td class="n">12</td><td class="n">16</td><td class="n">10</td></tr></tbody></table></div><p class="lb" style="text-align:center;margin-top:16px">The conference room also seats 100 in a U-shape with chairs only</p></section>
<section class="sec" data-sec>{hd('Packages','Full or half day')}{lst([('Full-day package','Rooms, AV, Wi-Fi, flip charts, notepads, mints, water, lunch, 2 tea/coffee breaks','Full day'),('Half-day package','All of the above, with 1 tea/coffee break','Half day'),('On request','Additional AV, accommodation, welcome dinner &amp; cocktail, gala dinner, excursions, spa, coffee bar','Extras'),('Entertainment','Acrobats, DJ, Maasai show, local dance group, live band','Evenings')])}<div class="btns c"><a class="btn" href="contact.html">Request a proposal</a></div></section>
{nxt('Offers','offers.html','beach5.jpg')}''')

per = 'Valid for stays 1 Jun – 15 Jul 2026, 21 Aug – 22 Dec 2026 and 10 Jan – 31 Mar 2027.'
page('offers.html', 'Offers · Ocean Paradise Zanzibar', f'''{ihero('beach5.jpg','Special|Offers','book direct',[('Offers',None)],'We guarantee the best rates all year when you book direct.')}
<div id="direct"></div>{duo('resort7.jpg','Book direct','10% off<br>direct bookings',['Save 10% on qualifying nights, in every room category, when you book on our official website.',per,'<span class="lb">Direct online bookings only. Not valid on Full Board or All Inclusive upgrades or holiday supplements. Subject to availability.</span>'],extra='<div class="btns"><a class="btn" href="#" data-book>Book direct</a></div>')}
<div id="all-inclusive"></div>{duo('beach5.jpg','All Inclusive','No<br>wristbands',['An upgrade on the Half Board rate: USD 46 per adult and USD 23 per child (3–12) per night; infants free. Buffet breakfast, lunch and themed dinner, afternoon tea, soft drinks, water and juices, local beer, house wine, local spirits and daily cocktail specials.','<span class="lb">From 12:00 on arrival to 12:00 on departure; drinks 10:00–23:00. Must cover the whole booking. Valid 6 January 2026 to 5 January 2028.</span>'],rev=True,extra='<div class="btns"><a class="btn" href="#" data-book>Book with All Inclusive</a></div>')}
<div id="long-stay"></div>{duo('Superior-Seafront-Exterior-820x600.jpg','Long stay','Stay seven,<br>save up to 19%',['Stay seven nights or more and the last night is on us, in the Deluxe, Deluxe Seafront and Junior Suite categories.',per,'<span class="lb">Direct website bookings only. Minimum 7 nights. Not valid on Full Board or All Inclusive upgrades or holiday supplements. Subject to availability.</span>'],extra='<div class="btns"><a class="btn" href="#" data-book>Plan a long stay</a></div>')}
<section class="sec plum" data-sec style="text-align:center">{hd('Book direct','Check availability')}{bookform()}</section>''')

page('about.html', 'About · Ocean Paradise Zanzibar', f'''{ihero('resort5.jpg','A touch of|the unconventional','our story',[('The resort',None)],'Impressive, intimate and instantly inviting.')}
{state('Our story','Built in the style of a traditional African|roundhouse, with every modern comfort inside','Round chalets with makuti roofs sit among landscaped gardens, around a waterfall feature and one of the largest pools on the island. Partially owned and managed by Gulf Hotels Group.')}
<section class="sec sky" data-sec>{g4([('Rooms &amp; suites','98'),('Gardens','6.5 ha'),('Opened','2004'),('From the airport','≈ 45 min')])}</section>
{strip(['resort3.jpg','resort1.jpg','Superior-Exterior-3-820x600.jpg','beach4.jpg','beach3.jpg'])}
<section class="sec plum" data-sec>{hd('Since 2004','Part of the village')}{lst([('The resort opens','First guests on the North East coast','2004'),('Mosque, school &amp; dispensary','The first community projects','Early years'),('A maternity clinic','Handed to the Ministry of Health','23 Dec 2013'),('Local by design','Village seafood and neighbours on the team','Today')])}<div class="btns c"><a class="btn l" href="community.html">Community project</a></div></section>
{nxt('Zanzibar','zanzibar.html','beach3.jpg')}''')

months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']; heights = [80,85,75,35,35,95,100,100,100,95,60,80]
tags = {1:['dive'],2:['dive'],3:['rain'],4:['rain'],5:['kite'],6:['dive','kite'],7:['dive','kite'],8:['kite'],9:['kite'],10:['rain']}; tn = {'dive':'Dive','kite':'Kite','rain':'Rains'}
clim = '<div class="climate">' + ''.join(f'<div><div class="bar"><i style="height:{h}%"></i></div><small>{m}</small><div class="tg">{"".join(f"<span class=tg-{t}>{tn[t]}</span>" for t in tags.get(i,[]))}</div></div>' for i,(m,h) in enumerate(zip(months,heights))) + '</div><div class="legend"><span><i style="background:var(--navy)"></i>Relative conditions (illustrative)</span><span><i class="tg-dive"></i>Diving</span><span><i class="tg-kite"></i>Kitesurf</span><span><i class="tg-rain"></i>Rains</span></div>'
page('zanzibar.html', 'About Zanzibar · Ocean Paradise', f'''{ihero('beach3.jpg','The Spice|Island','zanzibar',[('Zanzibar',None)],'Turquoise water, spice-scented markets and a stone city unchanged for two hundred years.')}
{state('Zanzibar','Holiday weather most of the year:|25 to 28°C and seven to eight hours of sun','Kiswahili and English are spoken, and a friendly "Jambo" goes a long way.')}
{duo('resort4.jpg','Stone Town','The cultural<br>heart',['Winding alleys, bazaars, mosques and grand Arab houses. Our tour office arranges visits, along with the spice farms and Jozani Forest.'])}
<section class="sec sky" data-sec>{hd('Seasons','When to come','Long rains in April and May, short rains possible in November. June to October is cooler and less humid; December to February is dry but hot.')}{clim}</section>
<section class="sec" data-sec>{hd('Good to know','Before you go')}{notes([('Dress &amp; culture','Zanzibar is predominantly Muslim. In towns and villages, cover shoulders and knees; beach and resort areas are more relaxed. Breaking the dress code can bring fines of US$700 to US$5,000.'),('Currency','Tanzanian Shilling; US dollars, euros and pounds widely accepted. Exchange at a bank or registered bureau, not at hotels.'),('Language','Kiswahili and English.')])}</section>
{nxt('Community','community.html','resort2.jpg')}''')

page('community.html', 'Community · Ocean Paradise Zanzibar', f'''{ihero('resort2.jpg','Rooted in|the village','since 2004',[('Community',None)],'A mosque, a school, a dispensary and a maternity clinic, built with Pwani Mchangani.')}
{state('Community project','The owners visited the village during|construction, and began building with it','First a mosque, then a school, then a shared dispensary, still the only clinic nearby.')}
<section class="sec sky" data-sec>{g4([('Residents','2,500'),('At school','638'),('Adult literacy','35%'),('Further education','5%')])}</section>
{duo('photo1.jpg','Health','A maternity<br>clinic',['Many women still travel long distances, at real cost, to give birth. The clinic opened on 23 December 2013 and was handed to the Ministry of Health.'])}
{duo('photo.jpg','Education','638 children,<br>one school',['About 415 primary and 223 secondary pupils. The goals: better literacy, computer skills and languages, and scholarship funds for capable students.'],rev=True)}
<section class="sec plum" data-sec>{hd('Every day','Giving back')}{notes([('Local sourcing','Seafood bought daily from village fishermen.'),('Local jobs','Gardeners, room stewards, cooks and maintenance staff.'),('Water','No bathtubs; garden water recycled.'),('Plastic','Recycling and beach clean-ups with pupils.')])}<div class="btns c"><a class="btn l" href="contact.html">Ask about a village tour</a></div></section>''')

G = {'resort':['resort1.jpg','resort2.jpg','resort3.jpg','resort5.jpg','resort7.jpg','garden6-820x600.jpg','Superior-Exterior-3-820x600.jpg','Superior-Seafront-Exterior-820x600.jpg','Junior-Suite-820x600.jpg'],
     'rooms':['rooms1.jpg','rooms2.jpg','Junior-Suite-Lounge-820x600.jpg','Superior-Seafront-Interior-Double.-820x600.jpg','All-Rooms-Interior-Twin.-820x600.jpg'],
     'beach':['beach1.jpg','beach2.jpg','beach3.jpg','beach4.jpg','beach5.jpg','beach7.jpg','recration-3.jpg','recration-4.jpg'],
     'activities':['activities1.jpg','activities2.jpg','activities3.jpg','recration-1.jpg','recration-2.jpg','Spa-Jacuzzi.jpg','Spa-Reception.jpg'],
     'dining':['restaurant1.jpg','restaurant4.jpg','restaurant6.jpg','restaurant7.jpg','mr2s.jpg','bbl2s.jpg']}
inter = []
for nn in range(max(len(v) for v in G.values())):
    for kk, l in G.items():
        if nn < len(l): inter.append((kk, l[nn]))
figs = ''.join(f'<figure data-cat="{kk}" data-lb><img src="{I(x)}" alt="" loading="lazy"></figure>' for kk, x in inter)
page('gallery.html', 'Gallery · Ocean Paradise Zanzibar', f'''{ihero('recration-3.jpg','Gallery','moments',[('Gallery',None)])}
<section class="sec" data-sec><div class="filters">{''.join(f'<button data-f="{kk}"{" class=on" if kk=="all" else ""}>{l}</button>' for kk,l in [('all','All'),('resort','Resort'),('rooms','Rooms'),('beach','Beach'),('activities','Activities'),('dining','Dining')])}</div><div class="masonry" data-lb-group>{figs}</div></section>''')

page('locate.html', 'Find Us · Ocean Paradise Zanzibar', f'''{ihero('resort5.jpg','Find your|way here','arrive',[('Find us',None)],'Kiwengwa Road, Pwani Mchangani, North East coast of Zanzibar.')}
{state('How to get here','About 45 minutes from Zanzibar Airport,|through countryside and traditional villages','Satellite navigation is the easiest way to find us. In Google Maps, enter 5.936632S 39.360688E.')}
<section class="sec sky" data-sec>{g4([('Latitude','5°56′11.88″ S'),('Longitude','39°21′38.48″ E'),('From the airport','≈ 45 min'),('Transfers','On request')])}<div class="btns c"><a class="btn" href="https://www.google.com/maps/search/?api=1&query=-5.936632,39.360688" target="_blank" rel="noopener">Open in Google Maps</a><a class="btn" href="{WA}" target="_blank" rel="noopener">Arrange a transfer</a></div></section>
<section data-sec><iframe class="map" loading="lazy" src="https://www.google.com/maps?q=-5.936632,39.360688&z=11&output=embed" title="Map"></iframe></section>''')

countries = ['Bahrain','Kuwait','Oman','Qatar','Saudi Arabia','United Arab Emirates','Austria','Belgium','France','Germany','Italy','Netherlands','Spain','Sweden','Switzerland','United Kingdom','Kenya','South Africa','Tanzania','United States','Other']
page('contact.html', 'Contact · Ocean Paradise Zanzibar', f'''{ihero('beach2.jpg','Contact','at your service',[('Contact',None)],'24 hours a day, 7 days a week.')}
<section class="sec sky" data-sec>{g4([('Phone','+255 24 550 4000'),('WhatsApp','+255 774 440 990'),('Email','info@ocean&shy;paradise&shy;zanzibar.com'),('Address','Pwani Mchangani')])}</section>
<section class="sec" data-sec>{hd('Enquiries','Write to us')}<form class="form rv"><label>First name *<input required></label><label>Last name *<input required></label><label>Email *<input type="email" required></label><label>Mobile<input type="tel"></label><label>Country<select><option value="">Select…</option>{"".join(f"<option>{c}</option>" for c in countries)}</select></label><label>Address<input></label><label class="full">Message *<textarea required></textarea></label><div class="full"><button class="btn" type="submit">Send</button></div><div class="ok">Thank you. Our team will be in touch shortly. (Concept: connect this form to the resort's mail system.)</div></form></section>''')

page('careers.html', 'Careers · Ocean Paradise Zanzibar', f'''{ihero('resort3.jpg','Careers','join us',[('Careers',None)])}
{state('Work with us','Email your CV and tell us which area|of the resort interests you','Rooms and guest relations, the kitchens and bars, the spa and recreation, or the gardens and operations. Many of our team come from Pwani Mchangani.')}
<section class="sec" data-sec style="padding-top:0;text-align:center"><a class="btn" href="mailto:info@oceanparadisezanzibar.com?subject=Careers%20at%20Ocean%20Paradise">Email your CV</a></section>''')

for slug, t, s_ in [('privacy','Privacy|Policy','privacy-policy/'),('terms','Terms &|Conditions','terms-conditions/')]:
    page(f'{slug}.html', f"{t.replace('|',' ')} · Ocean Paradise Zanzibar", f'''{ihero('beach3.jpg', t, '', [('Legal',None)])}
<section class="sec" data-sec style="text-align:center"><p>The full legal text from the current website will be moved here when the site is built.</p><div class="btns c"><a class="btn" href="{OLD}{s_}" target="_blank" rel="noopener">Read the current version</a></div></section>''')

print(len(PAGES), 'pages')
