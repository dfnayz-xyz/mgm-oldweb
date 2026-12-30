"""Builds the old-web (portal, c. 2000) copy of meanwhilegettingmeaner.com.
Content comes from data.json (pulled from the live site); every page shares one frame:
logo band, tab bar, show finder, left channel column, centre, right column, keyword line, footer."""
import json, html, os, shutil, re

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, 'data.json')))
E = html.escape
OUT = os.path.join(HERE, 'site')
SITE = '/home/claude/site'
MAIL = 'info@meanwhilegettingmeaner.com'

SHOWS = D['shows']
for _s in SHOWS:
    _s['title'] = E(html.unescape(_s['title']))  # titles go into HTML as-is, so escape them once (e.g. sHE beLIEveD </3)

def media(src, kind, w=None, cls='', alt=''):
    wa = f' width="{w}"' if w else ''
    c = f' class="{cls}"' if cls else ''
    if kind == 'video':
        # a still of the first frame shows right away on phones, before the video has loaded
        poster = 'media/posters/' + os.path.basename(src.split('?')[0]).rsplit('.', 1)[0] + '.jpg'
        return f'<video{c} src="{src}"{wa} poster="{poster}" autoplay muted loop playsinline preload="metadata"></video>'
    return f'<img{c} src="{src}"{wa} alt="{E(html.unescape(alt))}" loading="lazy">'

def slugify(t):
    return re.sub(r'[^a-z0-9]+', '-', html.unescape(t).lower()).strip('-')

for _p in D['past']:
    _p['k'] = 'past-' + slugify(_p['title']) + '-' + _p['date'].replace('.', '-')

def shref(x):
    return f'show-{x["k"]}.html'

def phref(p):
    return f'{p["k"]}.html'

IG = 'https://www.instagram.com/meanwhilegettingmeaner/'
MAILTO = 'mailto:info@meanwhilegettingmeaner.com?subject=INQUIRY'
MAILTO_WORK = 'mailto:info@meanwhilegettingmeaner.com?subject=WORK'
GIFS = {  # file, width, height, link, label  (kept small and off to the sides: they're not the focus)
    'list': ('img/gif/join-the-list.gif', 306, 253, '#newsletter', 'Join the list'),
    'signup': ('img/gif/sign-up-banner.gif', 468, 60, '#newsletter', 'Sign up to get news and early access'),
    'phone': ('img/gif/work-with-us-payphone.gif', 320, 240, MAILTO_WORK, 'Why don\'t you work with us? info@meanwhilegettingmeaner.com'),
    'ny': ('img/gif/new-york.gif', 320, 240, IG, 'New York: Meanwhile Getting Meaner on Instagram'),
    'nyflip': ('img/gif/new-york-night.gif', 468, 150, MAILTO, 'New York at night: email Meanwhile Getting Meaner'),
    'crest': ('img/gif/mgm-crest.gif', 320, 240, 'index.html', 'Meanwhile Getting Meaner home'),
    'm-webcam-grin': ('img/gif/maggie-webcam-grin.gif', 260, 172, 'maggie.html', 'Maggie: subscribe'),
    'm-this-is-your-brain': ('img/gif/maggie-this-is-your-brain.gif', 260, 196, 'maggie.html', 'Maggie: this is your brain'),
    'm-educational-dvd': ('img/gif/maggie-educational-dvd.gif', 260, 312, 'maggie.html', 'Maggie: how to see it, how to stop it'),
    'm-projector-shadows': ('img/gif/maggie-projector-shadows.gif', 260, 212, 'maggie.html', 'Maggie: i only read it'),
    'm-double-exposure': ('img/gif/maggie-double-exposure.gif', 260, 212, 'maggie.html', 'Maggie: she was fine on the 15th'),
    'm-stress-type': ('img/gif/maggie-stress-type.gif', 260, 196, 'maggie.html', 'Maggie'),
    'm-pixel-lips': ('img/gif/maggie-pixel-lips.gif', 260, 260, 'maggie.html', 'Maggie'),
    'm-words-on-skin': ('img/gif/maggie-words-on-skin.gif', 260, 360, 'maggie.html', 'Maggie: weird'),
    'm-pill': ('img/gif/maggie-pill.gif', 260, 420, 'maggie.html', 'Maggie: one, every two weeks'),
    'm-before-after': ('img/gif/maggie-before-after.gif', 260, 196, 'maggie.html', 'before Maggie'),
    'm-faces-of-maggie': ('img/gif/maggie-faces-of-maggie.gif', 260, 172, 'maggie.html', 'Faces of Maggie: 1 issue later'),
}

def gif(k, w=None, cls='ad'):
    f, gw, gh, href, label = GIFS[k]
    w = w or gw
    if k == 'sky':
        w = min(w, 120)  # the tall one stays narrow so it never takes over a column
    h = round(gh * w / gw)
    ext = ' target="_blank" rel="noopener"' if href.startswith('http') else ''
    extra = ' data-list="1"' if href == '#newsletter' else ''
    return f'<a class="{cls} ad-{k}" href="{href}"{ext}{extra}><img src="{f}" width="{w}" height="{h}" alt="{E(label)}" loading="lazy"></a>'

def comments(key, title):
    return f'''<div class="cm" id="comments" data-key="{key}" data-title="{E(html.unescape(title))}">
<h2 class="sh">Comments |</h2>
<div class="cm-box"><p class="cm-wait">Comments open soon.</p></div>
</div>'''

def tags(t):
    return ''.join(f'<span class="tg tg-{x.lower().replace(" ", "-")}">{E(x)}</span>' for x in t)

NAV = [  # label, href, style (the live site's own nav colours)
    ('Live', 'index.html', 'n-a'), ('Film', 'film.html', 'n-a'), ('Music', 'music.html', 'n-a'), ('Maggie', 'maggie.html', 'n-a'),
    ('Info', 'info.html', 'n-b'), ('Blog', 'blog.html', 'n-b'),
    ('Archive', 'archive.html', 'n-c'), ('Cams', 'cams.html', 'n-c'), ('Press', 'press.html', 'n-c'), ('Events', 'events.html', 'n-c'),
]
SOCIAL = [('Instagram', 'https://www.instagram.com/meanwhilegettingmeaner/'), ('X', 'https://x.com/gettingmeaner'),
          ('Facebook', 'https://www.facebook.com/profile.php?id=61596274481264'), ('Tumblr', 'https://www.tumblr.com/meanwhilegettingmeaner'),
          ('Substack', 'https://substack.com/@meanwhilegettingmeaner')]
EXT = ' target="_blank" rel="noopener"'

# public traffic cameras: NYC DOT (still every ~2s) and Caltrans District 7 (still every ~2 min)
NYC = 'https://webcams.nyctmc.org/api/cameras/{}/image'
CT = 'https://cwwp2.dot.ca.gov/data/d7/cctv/image/{0}/{0}.jpg'
CAMS = [
    ('nyc', 'Bushwick', 'Bushwick Ave @ De Kalb Ave', NYC.format('068461e2-c62f-4ce4-adac-5f9efe92af1d'), 'NYC DOT'),
    ('nyc', 'Lower East Side', 'Grand St @ Bowery', NYC.format('c733e881-862d-4874-9d00-9bfdc3b27cbc'), 'NYC DOT'),
    ('nyc', 'East Village', '1 Ave @ E. Houston St', NYC.format('b5cf34ce-697e-42a1-b22f-8eb2c1f3e79e'), 'NYC DOT'),
    ('nyc', 'Union Square', 'Union Sq @ 14 St', NYC.format('d47d2f63-cdc1-4f28-bc4c-e64ac07e4f1d'), 'NYC DOT'),
    ('nyc', 'Times Square', 'Broadway @ 42 St', NYC.format('9565e94d-66f2-4965-9c13-82d5500d6cfd'), 'NYC DOT'),
    ('nyc', 'Chinatown', 'Canal St @ Broadway', NYC.format('b6369867-aa5f-4df3-8af3-dcac2eb0dfc8'), 'NYC DOT'),
    ('la', 'Cypress Park', 'I-110 @ Avenue 26', CT.format('i110196avenue26offramp'), 'Caltrans'),
    ('la', 'Chinatown', 'I-110 @ Hill St', CT.format('i110191hillstreetexit'), 'Caltrans'),
    ('la', 'Hollywood', 'US-101 @ Hollywood Blvd', CT.format('us101607hollywoodblvd'), 'Caltrans'),
    ('la', 'East Hollywood', 'US-101 @ Western Ave', CT.format('us101606westernave'), 'Caltrans'),
    ('la', 'Downtown LA', 'I-110 @ 1st St', CT.format('i1101881stst'), 'Caltrans'),
    ('la', 'Alhambra', 'I-10 @ Fremont Ave', CT.format('i10136fremontave'), 'Caltrans'),
]

def cam(c, w):
    city, hood, spot, url, src = c
    return (f'<figure class="cam"><div class="cam-f"><img class="live" data-src="{url}" data-every="{3 if src == "NYC DOT" else 60}" src="{url}" width="{w}" alt="Live traffic camera, {E(spot)}" loading="lazy">'
            f'<span class="cam-live">live</span></div><figcaption><b>{hood}</b><br>{E(spot)}<br><small>{src} · <span class="cam-t">updating</span></small></figcaption></figure>')

def signup(cls, label, button='GO!', tag=''):
    lab = f'{label}<br>' if label else ''
    return (f'<form class="nl {cls}" data-tag="{tag}" novalidate><label>{lab}<input type="email" name="email" '
            f'placeholder="enter e-mail" aria-label="Email address" autocomplete="email" required></label>'
            f'<button type="submit">{button}</button><span class="nl-msg" role="status"></span></form>')

def left(cur):
    ch = ''.join(f'<li><a href="{h}"{" class=on" if h == cur else ""}>{l}</a></li>' for l, h, _ in NAV)
    up = ''.join(f'<li><a href="{shref(s)}">{s["title"]}</a></li>' for s in SHOWS[:5])
    so = ''.join(f'<li><a href="{h}"{EXT}>{l}</a></li>' for l, h in SOCIAL)
    return f'''<td class="lc">
<div class="lb lb-o"><h3>Channels</h3><ul>{ch}</ul></div>
<div class="lb lb-b"><h3>Shows</h3><ul>{up}</ul><p class="more"><a href="events.html">All shows</a></p></div>
<div class="lb lb-g"><h3>Elsewhere</h3><ul>{so}</ul></div>
<div class="lb lb-k"><h3><span class="tri">&#9656;</span> E-mail <span class="tri">&#9666;</span></h3>{signup('nl-l', 'Join the list')}</div>
<div class="lb lb-y"><a class="mag-ad" href="maggie.html"><b class="mag">MAGGIE</b><span>Bi-Weekly Bitch rag</span><span class="u">Read Issue 1</span></a><img class="alien" src="img/alien.png" width="18" height="18" alt=""></div>
<div class="lb lb-ad">{gif(LEFT_GIF, 120)}</div>
<a class="lc-crest" href="index.html"><img src="img/crest.png" width="130" alt="Meanwhile Getting Meaner"></a>
</td>'''

def right(cur=""):
    s = SHOWS[0]
    pr = ''.join(f'<li><a href="{p["href"]}"{EXT}>{E(p["title"])}</a><br><small>{E(p["by"])}, {p["date"]}</small></li>' for p in D['press'])
    past = ''.join(f'<li><a href="{phref(p)}">{E(p["title"])}</a> <small>{p["date"]}</small></li>' for i, p in enumerate(D['past']))
    rel = D['music'][0]
    return f'''<td class="rc">
<div class="rb rb-g"><h3><a href="{shref(s)}">Upcoming</a></h3>
<a href="{shref(s)}">{media(s['big'], s['bigkind'], 170, 'rb-img', s['title'])}</a>
<p><b><a href="{shref(s)}">{s['title']}</a></b><br>{s['date']}<br>{s['lines'][2]}, {s['place']}</p>
<p class="go"><a href="{s['rsvp'][1]}"{EXT}>{s['rsvp'][0]}</a></p></div>
<div class="rb rb-b"><h3><a href="cams.html">Live Cams</a></h3>{cam(CAMS[0], 170)}{cam(CAMS[6], 170)}<p class="go"><a href="cams.html">All cameras</a></p></div>
<div class="rb rb-p"><h3><a href="press.html">Press</a></h3><ul>{pr}</ul></div>
<div class="rb rb-y"><h3><a href="music.html">New Release</a></h3>
<a href="{rel['href']}"{EXT}><img src="{rel['img']}" width="60" height="60" alt="{E(rel['title'])}" class="fl"></a>
<p><b><a href="{rel['href']}"{EXT}>{E(rel['title'])}</a></b><br>Noah Grossman Trial<br><small>{E(rel['meta'])}</small></p><br class="cl"></div>
<div class="rb rb-l"><h3><a href="events.html#past">Where we've been</a></h3><ul>{past}</ul></div>
<div class="rb-ad">{gif(RIGHT_GIF, 170)}</div>
<div class="rb rb-o" id="newsletter"><h3>Newsletter</h3><p>Sign up to get news and early access.</p>{signup('nl-r', '', 'submit')}</div>
<div class="rb-mag">{gif(MAG_GIF, 170)}</div>
</td>'''

def finder():
    opts = ''.join(f'<option value="{shref(s)}">{E(s["title"])}</option>' for s in SHOWS)
    cities = ''.join(f'<option value="events.html#city-{c.lower().replace(" ", "-")}">{c}</option>' for c in ['New York', 'Los Angeles', 'California'])
    return f'''<form class="fd">
<b class="fd-t">Show source</b>
<label>Show: <select name="show"><option value="">Select a show…</option>{opts}</select></label>
<label>City: <select name="city"><option value="">Anywhere</option>{cities}</select></label>
<button type="submit" class="go-b">GO!</button>
</form>'''

def keywords():
    sh = ' '.join(f'<a href="{shref(s)}">{s["title"]}</a>' for s in SHOWS)
    pa = ' '.join(f'<a href="{phref(p)}">{E(p["title"])}</a>' for i, p in enumerate(D['past']))
    mu = ' '.join(f'<a href="{m["href"]}"{EXT}>{E(m["title"])}</a>' for m in D['music'][:10])
    fi = ' '.join(f'<a href="film.html">{E(f["title"])}</a>' for f in D['film'])
    return (f'<div class="kw"><b>Live - NEW!</b> {sh} <b>Past</b> {pa} <b>Music</b> {mu} and more... '
            f'<b>Film</b> {fi} <a href="film.html#lookbook">Lookbook</a> <b>Maggie - NEW!</b> <a href="maggie.html">Issue 1</a> '
            f'<b>Press</b> <a href="press.html">Mia Culpa</a> <a href="press.html">Art &amp; Ponder</a> <b>Blog</b> <a href="blog.html#louisiana">Drive Through Daiquiris</a> <a href="blog.html">An Inhaler Next To Chinese Cigarettes</a></div>')

def footer():
    sel = ''.join(f'<option value="{h}">{l}</option>' for l, h, _ in NAV)
    so = ''.join(f'<option value="{h}">{l}</option>' for l, h in SOCIAL)
    return f'''<div class="ft">
<a class="ft-logo" href="index.html"><img src="img/footlogo.png" width="110" height="80" alt="Meanwhile Getting Meaner"></a>
<ul class="ft-l"><li><a href="info.html">Info</a></li><li><a href="archive.html">Archive</a></li><li><a href="press.html">Press</a></li><li><a href="blog.html">Blog</a></li><li><a href="events.html">Events</a></li></ul>
<div class="ft-r"><p>From shows and film to music and a magazine, we've got it covered:</p>
<select class="jump" aria-label="Choose a section"><option value="">Choose a section</option>{sel}</select>
<select class="jump" aria-label="Choose a channel"><option value="">Choose a channel</option>{so}</select></div>
</div>
<div class="fine">© 2026 Meanwhile Getting Meaner · <a href="https://www.instagram.com/meanwhilegettingmeaner/"{EXT}>Instagram</a> · <a href="https://x.com/gettingmeaner"{EXT}>X</a><br>
New York · Los Angeles · <a href="mailto:{MAIL}?subject=INQUIRY">{MAIL}</a><br>
Website Design by <a href="https://dfnayz.xyz"{EXT}>Defne Ayaz</a></div>'''

import itertools, random
SIDE = ['list', 'crest', 'ny', 'phone'] + [k for k in GIFS if k.startswith('m-')]   # tall or boxy: the side columns
WIDE = ['signup', 'nyflip']                       # banners: the end of the centre column
_COMBOS = [c for c in itertools.product(SIDE, SIDE, WIDE) if c[0] != c[1]]
random.Random(7).shuffle(_COMBOS)
MAGS = [k for k in GIFS if k.startswith('m-') and GIFS[k][2] * 170 / GIFS[k][1] <= 205]  # no taller than the crest it replaced
MAG_GIF = MAGS[0]
_PAGE_N = itertools.count()

def page(slug, title, center, cur=None, ad=True, paced=False):
    cur = cur or slug
    if paced:
        center = f'<div class="pace">{center}</div>'
    global LEFT_GIF, RIGHT_GIF
    LEFT_GIF, RIGHT_GIF, k = _COMBOS[(_pn := next(_PAGE_N)) % len(_COMBOS)]
    global MAG_GIF
    _mags = [m for m in MAGS if m not in (LEFT_GIF, RIGHT_GIF)]
    MAG_GIF = _mags[_pn % len(_mags)]
    if ad:
        center += f'<div class="c-ad">{gif(k, min(GIFS[k][1], 360))}</div>'
    base = ''  # all pages live at the top level
    tabs = ''.join(f'<a class="{c}{" on" if h == cur else ""}" href="{h}">{l}</a>' for l, h, c in NAV)
    t = 'Meanwhile Getting Meaner' if slug == 'index.html' else f'{E(html.unescape(title))} — Meanwhile Getting Meaner'
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>{t}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<link rel="icon" href="favicon.ico">
<link rel="stylesheet" href="ow.css">
</head><body>
<div id="wrap">
<div class="hd">
<a class="logo" href="index.html"><img src="img/logo.png" width="345" height="98" alt="Meanwhile Getting Meaner"></a>
<div class="hd-r"><span class="hd-big">powerful ideas</span><span class="hd-sm">media, events and conversations<br>New York · Los Angeles</span></div>
</div>
<div class="tabs">{tabs}</div>
{finder()}
<table class="cols" cellspacing="0" cellpadding="0"><tr>
{left(cur)}
<td class="cc">
<div class="dt"><span class="dt-d">Tuesday, December 29</span><span class="dt-r">Every day: <a href="events.html">shows</a> &gt;&gt; <a href="music.html">music</a> &gt;&gt; <a href="blog.html">blog</a> &gt;&gt;</span></div>
{center}
</td>
{right(cur)}
</tr></table>
{keywords()}
{footer()}
</div>
<script src="ow.js"></script>
</body></html>
'''

def sec(title, href=None):
    t = f'<a href="{href}">{title}</a>' if href else title
    return f'<h2 class="sh">{t} |</h2>'

def grid(cells, n):
    out = '<tr>'
    for i, c in enumerate(cells):
        out += c
        if (i + 1) % n == 0 and i + 1 < len(cells):
            out += '</tr><tr>'
    return out + '</tr>'

P = {}

# ---------- Home ----------
s = SHOWS[0]
nxt = ''.join(f'<li><a href="{shref(x)}">{media(x["media"], x["kind"], 56, "tn", x["title"])}</a><a href="{shref(x)}"><b>{x["title"]}</b></a><br><small>{x["date"]} · {x["place"]}</small><br class="cl"></li>' for x in SHOWS[1:5])
f0, f1 = D['film'][0], D['film'][1]
mus = ''.join(f'<li><a href="{m["href"]}"{EXT}><img src="{m["img"]}" width="44" height="44" alt="" class="tn"></a><a href="{m["href"]}"{EXT}><b>{E(m["title"])}</b></a><br><small>{E(m["meta"])}</small><br class="cl"></li>' for m in D['music'][:3])
past = ''.join(f'<td><a href="{phref(p)}">{media(p["media"], p["kind"], 126, "pt", p["title"])}</a><br><a href="{phref(p)}"><b>{E(p["title"])}</b></a><br><small>{p["date"]}<br>{E(p["place"])}</small></td>' for i, p in enumerate(D['past'][:3]))
P['index.html'] = page('index.html', 'Live', f'''
<p class="itn">In the news | <a href="{shref(s)}">Safe Sleazy Party, January 9 at Alphaville</a></p>
<div class="lead">
<a href="{shref(s)}">{media(s['media'], s['kind'], 200, 'lead-m', s['title'])}</a>
<div class="lead-t"><h1><a href="{shref(s)}">{s['title']}</a></h1>
<p>{tags(s['pills'])}</p>
<p><b>{s['date']}</b><br>{s['lines'][2]}<br>{s['place']}</p>
<p>• <a href="{s['rsvp'][1]}"{EXT}>{s['rsvp'][0]}</a><br>• <a href="{shref(s)}">Lineup and details</a></p>
</div><br class="cl"></div>
<p class="intro"><b>Meanwhile Getting Meaner</b> creates media, events, and conversations reflecting powerful ideas. Currently based between NYC and&nbsp;LA. Follow our arc here, or <a href="mailto:{MAIL}?subject=INQUIRY">email&nbsp;us</a> to&nbsp;join&nbsp;the&nbsp;story.</p>
<table class="grid" cellspacing="0"><tr>
<td class="gb gb-y">{sec('Live', 'events.html')}<ul class="tl">{nxt}</ul><p class="more"><a href="events.html">Click here for more!</a></p></td>
<td class="gb gb-w">{sec('Film', 'film.html')}<a href="film.html">{media(f0['media'], f0['kind'], 180, 'box-m', f0['title'])}</a><p><a href="film.html"><b>{E(f0['title'])}</b></a></p><p>• <a href="film.html">{E(f1['title'])}</a><br>• <a href="film.html#lookbook">Open the lookbook</a></p></td>
</tr><tr>
<td class="gb gb-w">{sec('Music', 'music.html')}<ul class="tl">{mus}</ul><p class="more"><a href="music.html">All releases</a></p></td>
<td class="gb gb-y">{sec('Maggie', 'maggie.html')}<p class="mag-l"><a href="maggie.html"><b class="mag">MAGGIE</b></a><br>Bi-Weekly Bitch rag</p><p>• <a href="https://meanwhilegettingmeaner.github.io/maggie/index.html"{EXT}>Read Issue 1</a><br>• <a href="https://meanwhilegettingmeaner.github.io/maggie/shop.html"{EXT}>Shop</a></p></td>
</tr></table>
{sec('Past Events', 'events.html#past')}
<table class="pst" cellspacing="0"><tr>{past}</tr></table>
<p class="more"><a href="events.html#past">Click here to find out more!</a></p>
''')

# ---------- Events ----------
def city(place):
    return 'new-york' if ', NY' in place or 'New York' in place else ('los-angeles' if ', LA' in place or 'Los Angeles' in place else 'california')

def show_row(x):
    r = f'<a class="btn" href="{x["rsvp"][1]}"{EXT}>{x["rsvp"][0]}</a>' if x['rsvp'] else ''
    venue = x['lines'][2] if len(x['lines']) > 2 else ''
    return f'''<div class="ev" id="{x['k']}" data-city="{city(x['place'])}">
<a href="{shref(x)}">{media(x['media'], x['kind'], 150, 'ev-m', x['title'])}</a>
<div class="ev-t"><h3><a href="{shref(x)}">{x['title']}</a></h3><p>{tags(x['pills'])}</p>
<p><b>{x['date']}</b> · {venue} · {x['place']}</p>{r}
<p class="more">• <a href="{shref(x)}">Lineup and details</a></p></div><br class="cl"></div>'''

pst = ''.join(f'''<div class="ev" id="past-{i}" data-city="{city(p['place'])}"><a href="{phref(p)}">{media(p['media'], p['kind'], 150, 'ev-m', p['title'])}</a>
<div class="ev-t"><h3><a href="{phref(p)}">{E(p['title'])}</a></h3><p><b>{p['date']}</b> · {E(p['place'])}</p>
<p class="more">• <a href="{phref(p)}">Read more</a></p></div><br class="cl"></div>''' for i, p in enumerate(D['past']))
ig = grid([f'<td><a href="{g["href"]}"{EXT}>{media(g["media"], g["kind"], 96, "ig")}</a></td>' for g in D['ig']], 4)
strip = ''.join(f'<td>{media(v, "video", 98)}</td>' for v in D['strip'])
def rsvp_cell(x):
    return f'<a href="{x["rsvp"][1]}"{EXT}>{x["rsvp"][0]}</a>' if x['rsvp'] else 'N/A'
rows = ''.join(f'<tr><td>{x["date"]}</td><td><a href="{shref(x)}">{x["title"]}</a></td><td>{x["lines"][2] if len(x["lines"]) > 2 else ""}<br>{x["place"]}</td><td>{rsvp_cell(x)}</td></tr>' for x in SHOWS)
P['events.html'] = page('events.html', 'Live', f'''
<table class="strip" cellspacing="0"><tr>{strip}</tr></table>
<h1 class="ph">Live</h1>
<table class="tb" cellspacing="2"><tr><th>Date:</th><th>Show:</th><th>Where:</th><th>RSVP:</th></tr>{rows}</table>
<div id="city-new-york"></div><div id="city-los-angeles"></div><div id="city-california"></div>
{sec('Shows')}
{''.join(show_row(x) for x in SHOWS)}
<div id="past"></div>{sec('Past Events')}
{pst}
{sec('From Instagram')}
<table class="igt" cellspacing="0">{ig}</table>
''')

# ---------- Film ----------
lb = grid([f'<td><a href="{im["src"]}" target="_blank"><img src="{im["src"]}" width="96" alt="{E(im["alt"])}" loading="lazy"></a><br><small>p. {i + 1}</small></td>' for i, im in enumerate(D['lookbook'])], 4)
fv = ''.join(f'''<div class="ev"><span>{media(v, "video", 200, "ev-m")}</span><div class="ev-t"><h3>{E(f["title"])}</h3><p>{tags(["Film", "Series" if i == 0 else "Animated"])}</p>
{('<p>• <a href="#lookbook">Open the lookbook</a></p>' if i == 1 else '')}</div><br class="cl"></div>''' for i, (v, f) in enumerate(zip(D['filmv'], D['film'])))
P['film.html'] = page('film.html', 'Film', f'''
<h1 class="ph">Film</h1>
{sec('Now Showing')}
{fv}
<div id="lookbook"></div>{sec('D as in Dog: Lookbook')}
<table class="lbk" cellspacing="0">{lb}</table>
''')

# ---------- Music ----------
cells = grid([f'''<td><a href="{m['href']}"{EXT}><img src="{m['img']}" width="96" height="96" alt="{E(m['title'])}" loading="lazy"></a>
<p><a href="{m['href']}"{EXT}><b>{E(m['title'])}</b></a><br>Noah Grossman Trial<br><small>{E(m['meta'])}</small><br><a class="buy" href="{m['href']}"{EXT}>Listen now</a></p></td>''' for m in D['music']], 3)
P['music.html'] = page('music.html', 'Music', f'''
<h1 class="ph">Music</h1>
<div class="cdm"><h2>Noah Grossman Trial</h2><p><a href="https://www.instagram.com/noahgrossmantrial/"{EXT}>@noahgrossmantrial</a></p></div>
{sec('Featured Releases')}
<table class="disc" cellspacing="0">{cells}</table>
''')

# ---------- Maggie ----------
P['maggie.html'] = page('maggie.html', 'Maggie', f'''
<h1 class="ph"><span class="mag">MAGGIE</span></h1>
<div class="magbox"><p class="mag-big"><b class="mag">MAGGIE</b></p><p><i>Bi-Weekly</i> Bitch rag</p>
{signup('nl-m', 'Subscribe', 'Subscribe', '3730791')}
<p>• <a href="https://meanwhilegettingmeaner.github.io/maggie/index.html"{EXT}>Read Issue 1</a><br>• <a href="https://meanwhilegettingmeaner.github.io/maggie/shop.html"{EXT}>Shop</a></p></div>
<table class="tb" cellspacing="2"><tr><th>Meanwhile Getting Meaner</th><th>Where:</th><th>Write to:</th></tr>
<tr><td>Meanwhile<br>Getting<br>Meaner</td><td>New York<br>Los Angeles</td><td>info (at)<br>meanwhilegettingmeaner<br>(dot) (com)</td></tr></table>
''')

# ---------- Archive ----------
ar = grid([f'<td><a href="{a["src"]}" target="_blank">{media(a["src"], a["kind"], 96)}</a></td>' for a in D['archive']], 4)
ta = grid(['<td><video class="xm" src="media/thai-angel-video.mp4" width="92" poster="media/posters/thai-angel-video.jpg" controls playsinline preload="none"></video></td>'] + [f'<td><a href="media/thai-angel-{i:02d}.jpg" target="_blank">{media(f"media/thai-angel-{i:02d}.jpg", "img", 96)}</a></td>' for i in range(1, 25)], 4)
gc = grid([f'<td><a href="{a["src"]}" target="_blank">{media(a["src"], a["kind"], 96)}</a></td>' for a in D['archive'][0:6]], 4)
ar = grid([f'<td><a href="{a["src"]}" target="_blank">{media(a["src"], a["kind"], 96)}</a></td>' for a in D['archive'][6:22] + D['archive'][25:]], 4)
br = grid([f'<td><a href="{a["src"]}" target="_blank">{media(a["src"], a["kind"], 96)}</a></td>' for a in D['archive'][22:25]], 4)
P['archive.html'] = page('archive.html', 'Archive', f'''
<h1 class="ph">Archive</h1>
<p class="note">Click a picture to see it full size.</p>
{sec('sHE beLIEveD &lt;/3 at Thai Angel', 'show-she-believed.html')}<p class="note">12.12.2026 · Koreatown, LA</p>
<table class="arc" cellspacing="0">{ta}</table>
{sec('Generational Cursive: Panera Bred at Stories', 'show-panera-bred.html')}<p class="note">8.13.2026 · Echo Park, Los Angeles</p>
<table class="arc" cellspacing="0">{gc}</table>
{sec('Bong Rip', 'past-bong-rip-4-25-2026.html')}<p class="note">4.25.2026 · Brooklyn, New York</p>
<table class="arc" cellspacing="0">{br}</table>
{sec('Earlier')}<table class="arc" cellspacing="0">{ar}</table>
''')

# ---------- Press ----------
pr = ''.join(f'''<div class="ev"><a href="{p['href']}"{EXT}><img class="ev-m" src="{p['img']}" width="150" alt=""></a>
<div class="ev-t"><p>{tags(p['pills'])}</p><h3><a href="{p['href']}"{EXT}>{E(p['title'])}</a></h3><p><b>{p['date']}</b><br>{E(p['by'])}</p>
<p>• <a href="{p['href']}"{EXT}>Click here to read it!</a></p></div><br class="cl"></div>''' for p in D['press'])
P['press.html'] = page('press.html', 'Press', f'<h1 class="ph">Press</h1>{sec("MGM in the News")}{pr}', paced=True)

# ---------- Blog ----------
bt = D['blog_text']
bi = ''.join(f'<a href="{s}" target="_blank"><img src="{s}" width="200" alt="" loading="lazy"></a> ' for s in D['blog_imgs'])
lp = D['blog_louisiana']  # newest post first
lpost = f'''<div class="post" id="louisiana"><h2>{E(lp['title'])}</h2><p class="by"><b>{E(lp['date'])}</b> · {E(lp['place'])}</p>
{''.join(f'<p>{E(t)}</p>' for t in lp['text'])}<div class="sp"><video class="sp-m" src="{lp['video']}" width="418" poster="{lp['poster']}" controls playsinline preload="none" aria-label="Louisiana, January 2026"></video></div></div>
'''
P['blog.html'] = page('blog.html', 'Blog', f'''
<h1 class="ph">Blog</h1>
{lpost}<div class="post"><h2>{E(bt[0])}</h2><p class="by"><b>{E(bt[1])}</b> · {E(bt[2])}</p>
{''.join(f'<p>{E(t)}</p>' for t in bt[3:])}<p class="pics">{bi}</p></div>
''', paced=True)

# ---------- Info (info and contact in one page) ----------
so = ''.join(f'<a class="sc" href="{h}"{EXT}>{l}</a> ' for l, h in SOCIAL)
P['info.html'] = page('info.html', 'Info', f'''
<h1 class="ph">Info</h1>
<h2 class="ph2">Contact</h2>
<p class="big-mail"><a href="mailto:{MAIL}?subject=INQUIRY">{MAIL}</a></p>
<table class="tb" cellspacing="2"><tr><th>Name:</th><th>Instagram:</th><th>Website:</th></tr>
<tr><td>defne ayaz</td><td><a href="https://www.instagram.com/professionalbellydancer/"{EXT}>@professionalbellydancer</a></td><td><a href="https://dfnayz.xyz"{EXT}>website</a></td></tr>
<tr><td>noah grossman</td><td><a href="https://www.instagram.com/noahgrossmantrial/"{EXT}>@noahgrossmantrial</a></td><td>N/A</td></tr></table>
<h2 class="ph2">Join the list</h2>
<div class="magbox">{signup('nl-c', '', 'Sign up')}</div>
<h2 class="ph2">Elsewhere</h2>
<p class="socials">{so}</p>
<p class="note">Website Design by <a href="https://dfnayz.xyz"{EXT}>Defne Ayaz</a></p>
''', paced=True)

# ---------- Cams ----------
def camgrid(city):
    return '<table class="camt" cellspacing="0">' + grid([f'<td>{cam(c, 196)}</td>' for c in CAMS if c[0] == city], 2) + '</table>'
P['cams.html'] = page('cams.html', 'Cams', f'''
<h1 class="ph">Live Cams</h1>
<p class="note">Public traffic cameras in the neighborhoods we throw shows in. New York pictures refresh every few seconds, Los Angeles about every minute.</p>
{sec('New York')}{camgrid('nyc')}
{sec('Los Angeles')}{camgrid('la')}
<p class="note">Cameras: <a href="https://webcams.nyctmc.org"{EXT}>NYC DOT</a> and <a href="https://cwwp2.dot.ca.gov"{EXT}>Caltrans</a>. Pictures come straight from their public feeds; nothing is recorded here.</p>
''')


# ---------- extra assets per show (promo clips, flyers, photos) ----------
EXTRA = {
    'she-believed': ('Photos from Thai Angel', [('media/thai-angel-video.mp4', 'reel')] + [(f'media/thai-angel-{i:02d}.jpg', 'img') for i in range(1, 25)]),
    'hooked': ('Promo', [('media/hooked-title.mp4', 'loop')]),
    'panera-bred': ('Flyer and Promo', [('media/panera-bred-flyer.jpg', 'img'), ('media/panera-bred-spiral.jpg', 'img')]),
    'bong-rip': ('Photos', [(a['src'], 'img') for a in D['archive'][22:25]]),
    'panera-photos': ('Photos from Stories', [(a['src'], 'img') for a in D['archive'][0:6]]),
    'so-short': ('Promo', [('media/so-short-reel-tiny.mp4', 'reel'), ('media/so-short-reel-popcorn.mp4', 'reel'),
                           ('media/so-short-reel-who.mp4', 'reel')]),
}
POST = {'so-short': 'https://www.instagram.com/p/DeaoazMqnw2/'}
PAST_SHOW = {'Hooked': 'hooked', 'Generational Cursive: Panera Bred': 'panera-bred', 'Bong Rip': 'bong-rip'}

def xcell(src, kind, w=200):
    poster = 'media/posters/' + os.path.basename(src).rsplit('.', 1)[0] + '.jpg'
    if kind == 'loop':
        return f'<video class="xm" src="{src}" width="{w}" poster="{poster}" autoplay muted loop playsinline preload="metadata"></video>'
    if kind == 'reel':
        return f'<video class="xm" src="{src}" width="{w}" poster="{poster}" controls playsinline preload="none"></video>'
    return f'<a href="{src}" target="_blank"><img class="xm" src="{src}" width="{w}" alt="" loading="lazy"></a>'

def extras(k):
    if k not in EXTRA:
        return ''
    title, items = EXTRA[k]
    n = XCOLS.get(k, 2)
    cells = [f'<td>{xcell(s_, kd, 418 // n)}</td>' for s_, kd in items]
    big = f'{sec("Flyer")}<p class="xbig"><a href="{FLYER[k]}" target="_blank"><img class="xm" src="{FLYER[k]}" width="418" alt="" loading="lazy"></a></p>' if k in FLYER else ''
    return big + f'{sec(title)}<table class="xg xg{n}" cellspacing="0">' + grid(cells, n) + '</table>'

XCOLS = {'so-short': 1, 'hooked': 1}
FLYER = {'so-short': 'media/so-short-flyer.jpg'}

def postlink(k):
    return f'<p class="go"><a href="{POST[k]}"{EXT}>See the post on Instagram &gt;&gt;</a></p>' if k in POST else ''

# ---------- one page per show ----------
def more_shows(cur_k):
    li = ''.join(f'<li><a href="{shref(x)}">{media(x["media"], x["kind"], 56, "tn", x["title"])}</a><a href="{shref(x)}"><b>{x["title"]}</b></a><br><small>{x["date"]} · {x["place"]}</small><br class="cl"></li>' for x in SHOWS if x['k'] != cur_k)
    return f'{sec("More Shows", "events.html")}<ul class="tl more-shows">{li}</ul>'

for x in SHOWS:
    venue = x['lines'][2] if len(x['lines']) > 2 else ''
    r = f'<a class="btn" href="{x["rsvp"][1]}"{EXT}>{x["rsvp"][0]}</a>' if x['rsvp'] else ''
    extra = '' if x['big'] == x['media'] else f'<a href="{x["big"]}" target="_blank">{media(x["big"], x["bigkind"], 418, "sp-big", x["title"])}</a>'
    P[shref(x)] = page(shref(x), x['title'], f'''
<p class="crumb"><a href="events.html">Live</a> &gt; {x['title']}</p>
<h1 class="ph">{x['title']}</h1>
<p>{tags(x['pills'])}</p>
<div class="sp">{media(x['media'], x['kind'], 418, 'sp-m', x['title'])}</div>
<table class="tb" cellspacing="2"><tr><th>Date:</th><th>Venue:</th><th>Where:</th><th>RSVP:</th></tr>
<tr><td>{x['date']}</td><td>{venue}</td><td>{x['place']}</td><td>{rsvp_cell(x)}</td></tr></table>
{('<p class="rs">' + r + '</p>') if r else ''}
{sec('Lineup and Details')}<div class="det det-open">{x['det']}</div>{postlink(x['k'])}
{extras(x['k'])}{extras('panera-photos') if x['k'] == 'panera-bred' else ''}
{('<div class="sp">' + extra + '</div>') if extra else ''}
{more_shows(x['k'])}
''', cur='events.html', paced=True)

for i, p_ in enumerate(D['past']):
    P[phref(p_)] = page(phref(p_), html.unescape(p_['title']), f'''
<p class="crumb"><a href="events.html#past">Past Events</a> &gt; {E(p_['title'])}</p>
<h1 class="ph">{E(p_['title'])}</h1>
<p>{tags(['Past', 'Show'])}</p>
<div class="sp">{media(p_['media'], p_['kind'], 418, 'sp-m', p_['title'])}</div>
<table class="tb" cellspacing="2"><tr><th>Date:</th><th>Where:</th></tr><tr><td>{p_['date']}</td><td>{E(p_['place'])}</td></tr></table>
{sec('About the Show')}<div class="det det-open">{p_['det']}</div>
{extras(PAST_SHOW.get(html.unescape(p_['title']), ''))}{extras('panera-photos') if html.unescape(p_['title']) == 'Generational Cursive: Panera Bred' else ''}
{more_shows('')}
''', cur='events.html', paced=True)

# ---------- write ----------
os.makedirs(OUT, exist_ok=True)
for k, v in P.items():
    open(os.path.join(OUT, k), 'w').write(v)
REDIR = {'home.html': 'index.html', 'shop.html': 'index.html', 'live.html': 'events.html', 'upcoming-events.html': 'events.html',
         'past-events.html': 'events.html#past', 'gallery.html': 'archive.html', 'work.html': 'music.html', 'info-1.html': 'info.html',
         'newsletter.html': 'info.html', 'contact.html': 'info.html', 'd-as-in-dog-lookbook.html': 'film.html#lookbook'}
for k, v in REDIR.items():
    open(os.path.join(OUT, k), 'w').write(f'<!DOCTYPE html><meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={v}"><a href="{v}">Continue</a>')
used = set()
for v in P.values():
    used |= set(re.findall(r'(?:src|href|poster)="(media/[^"?#]+)', v))
os.makedirs(os.path.join(OUT, 'media', 'posters'), exist_ok=True)
for f in used:
    src = os.path.join(SITE, f)
    if not os.path.exists(src):  # media that lives only in this repo
        src = os.path.join(HERE, '..', f)
    shutil.copy2(src, os.path.join(OUT, f))
shutil.copy2(os.path.join(SITE, 'favicon.ico'), os.path.join(OUT, 'favicon.ico'))
open(os.path.join(OUT, 'robots.txt'), 'w').write('User-agent: *\nDisallow: /\n')
print(len(P), 'pages,', len(used), 'media files')
