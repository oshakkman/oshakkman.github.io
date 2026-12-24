#!/usr/bin/env python3
"""Builds the OOS website from _src/posts.json and _src/strings.py.
Run from the repo root:  python3 _src/build.py
Every post in posts.json becomes a note page in English (/notes/<slug>/) and Arabic (/ar/notes/<slug>/).
Notes go live on their posting day (set CAMPAIGN_START in config.js); the page checks the date itself."""
import json, os, re, html, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
from portfolio import PF
from work_cards import work_cards
from strings import L, OFFERS, Q_AREA, AREA_NOTES, AREA_OFFER, STARTER, NOTE_TOOL

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://oshakkman.github.io'
V = '11'
RESOURCES = False  # Library, notes, kit, tools and research are hidden for now: their pages redirect home  # bump to make browsers fetch new css/js
D = json.load(open(os.path.join(ROOT, '_src/posts.json'), encoding='utf-8'))
POSTS, SERIES = D['posts'], D['series']
SLUG_I = {p['slug']: i for i, p in enumerate(POSTS)}
e = lambda s: html.escape(str(s), quote=True)

def dot(t):
    """Headline with a gold full stop. Adds the dot if missing."""
    t = t.strip()
    end = t[-1] if t else ''
    if end in '.؟?!':
        if end == '.': return e(t[:-1]) + '<i class="d">.</i>'
        return e(t)
    return e(t) + '<i class="d">.</i>'

def write(path, s):
    full = os.path.join(ROOT, path.lstrip('/'))
    if full.endswith('/'): full += 'index.html'
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(s)

def title_of(p, lang):
    s = p[lang][0]
    if s['t'] == 'def' and lang == 'ar' and s.get('ar'): return s['ar']
    return s.get('h') or s.get('w') or s.get('q') or ''

def sub_of(p, lang):
    s = p[lang][0]
    return s.get('s') if s['t'] == 'cover' else s.get('d') or ''

def href(lang, path):
    return (L[lang]['pre'] + path) if path != '/' else (L[lang]['pre'] + '/' if lang == 'ar' else '/')


ANCH = {'en': {'talk': '/#start', 'what': '/#capabilities', 'port': '/#portfolio', 'join': '/library/#join'},
        'ar': {'talk': '/ar/#start', 'what': '/ar/#capabilities', 'port': '/ar/#portfolio', 'join': '/ar/#join'}}
def A(lang, k): return ANCH[lang][k]
NM = {'en': {'lib': 'Library', 'all': 'All notes', 'chk': 'Systems check', 'join': 'Join', 'note': 'The note', 'read': 'Read', 'tools': 'Tools',
             'week': "This week's note", 'stats': [('30', 'notes'), ('6', 'series'), ('2', 'languages'), ('0 JOD', 'to read')], 'port': 'Portfolio', 'brand': 'Order of Systems',
             'how': 'How it works', 'how3': [('Read', 'Three minutes, one idea, in plain words.'), ('Use', 'Tick the checklist. It remembers where you stopped.'), ('Share', 'Copy it, print it or send it to your team.')]},
      'ar': {'lib': 'المكتبة', 'all': 'كل الملاحظات', 'chk': 'فحص الأنظمة', 'join': 'انضموا', 'note': 'الملاحظة', 'read': 'اقرأوا', 'tools': 'أدوات',
             'week': 'ملاحظة هالأسبوع', 'stats': [('30', 'ملاحظة'), ('6', 'سلاسل'), ('2', 'لغتين'), ('ببلاش', 'للقراءة')], 'port': 'أعمالنا', 'brand': 'ترتيب الأنظمة',
             'how': 'كيف بتشتغل', 'how3': [('اقرأوا', 'ثلاث دقايق، فكرة وحدة، بكلام بسيط.'), ('استعملوا', 'علّموا على القائمة. بتتذكر وين وقفتوا.'), ('شاركوا', 'انسخوها، اطبعوها أو ابعثوها لفريقكم.')]}}

def head(lang, title, desc, path, extra=''):
    T = L[lang]
    alt = href(T['other'], path)
    full = title if 'OOS' in title else f'{title} · OOS — Order of Systems'
    return f'''<!doctype html>
<html lang="{lang}" dir="{T['dir']}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{href(lang, path)}">
<link rel="alternate" hreflang="{lang}" href="{SITE}{href(lang, path)}"><link rel="alternate" hreflang="{T['other']}" href="{SITE}{alt}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(full)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{href(lang, path)}"><meta property="og:image" content="{SITE}/og.jpg"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#111214">
<link rel="icon" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Alexandria:wght@400;500;600&family=Readex+Pro:wght@400;500;600&family=Unbounded:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v={V}"><link rel="stylesheet" href="/assets/corporate.css?v={V}">
<script>document.documentElement.classList.add('js')</script>
<script src="/config.js?v={V}"></script>
{extra}</head>
'''

def header(lang, active, path, dark=False):
    T = L[lang]; N = NM[lang]
    def a(label, p, cur, cls='lk'):
        return f'<a class="{cls}" href="{p}"{' aria-current="true"' if cur == active else ''}>{label}</a>'
    links = a(T['off_k'], A(lang, 'what'), 'what') + ((a(T['nav_library'], href(lang, '/library/'), 'lib') + a(KT[lang]['nav'], href(lang, '/kit/'), 'kit')) if RESOURCES else '') + a(N['port'], A(lang, 'port'), 'port')
    other = f'<a class="hw" href="{href(T['other'], path)}" lang="{T['other']}" data-lang="{T['other']}">{T['other_label']}</a>'
    return f'''<body data-tone="ink">
<a class="skip" href="#main">{T['skip']}</a>
<canvas id="cv" aria-hidden="true"></canvas>
<header class="top clear" id="top">
  <div class="bar">
    <a class="brand" href="{href(lang, '/')}" aria-label="OOS — Order of Systems"><img class="lb" src="/logo-black.png" alt="OOS" width="96" height="26"><img class="lw" src="/logo-white.png" alt="" width="96" height="26"><span>{N['brand']}</span></a>
    <nav class="mid" aria-label="{T['menu']}">{links}</nav>
    <div class="rt">{other}<a class="btn gp" href="{A(lang, 'talk')}">{T['nav_talk']}</a><button class="mb" id="mb" type="button" aria-expanded="false" aria-controls="mm" aria-label="{T['menu']}"><i></i><i></i></button></div>
  </div>
  <nav class="mm" id="mm" aria-label="{T['menu']}" hidden>{links}{other}<a class="btn gp" href="{A(lang, 'talk')}">{T['nav_talk']}</a></nav>
  <div class="prog" id="prog"></div>
</header>
<nav class="sn" aria-label="Page sections"><ol id="snl"></ol></nav><p class="cur" id="cur" aria-hidden="true"><b id="snN">01</b><span class="mut" id="snOf">/ 01</span><span id="snT"></span></p>
<main id="main">
'''

def foot_html(lang, home=False):
    T = L[lang]; ar = lang == 'ar'
    h = (lambda k: {'talk': '#start', 'what': '#capabilities', 'port': '#portfolio'}[k]) if home else (lambda k: A(lang, k))
    X = {'en': ('Explore', 'Capabilities', 'Portfolio', 'Let’s talk', 'Studio', 'Amman, Jordan', 'Every message is read by a person. Reply within two working days.', 'Back to top', 'Order of Systems'),
         'ar': ('تصفّحوا', 'قدراتنا', 'أعمالنا', 'خلّينا نحكي', 'الاستوديو', 'عمّان، الأردن', 'كل رسالة بيقراها إنسان. منرد خلال يومين عمل.', 'لفوق', 'ترتيب الأنظمة')}[lang]
    yr = 'id="yr" ' if home else ''
    return f'''<footer class="foot ft" data-name="OOS"><div class="ft-in">
  <div class="ft-top">
    <div class="ft-brand"><a href="{'#hero' if home else href(lang, '/')}" class="ft-logo" aria-label="OOS"><img src="/logo-white.png" alt="OOS" width="96" height="26"></a>
      <p class="ft-name">{X[8]}<i>.</i></p><p class="ft-slg"><span dir="ltr" lang="en">engineering change.</span></p></div>
    <nav class="ft-col" aria-label="{X[0]}"><p class="ft-h">{X[0]}</p><a href="{h('what')}">{X[1]}</a><a href="{h('port')}">{X[2]}</a><a href="{h('talk')}">{X[3]}</a></nav>
    <div class="ft-col"><p class="ft-h">{X[4]}</p><span>{X[5]}</span><a href="{h('talk')}" class="ft-cta">{X[3]} <span aria-hidden="true">{'←' if ar else '→'}</span></a><span class="ft-soc" data-socials></span><small class="ft-note">{X[6]}</small></div>
  </div>
  <div class="ft-bot"><span>© <span {yr}data-year>2026</span> OOS · {X[5]}</span><span class="ft-priv">{T['privacy_note']}</span><a href="#" class="ft-up" onclick="scrollTo({{top:0,behavior:'smooth'}});return false">{X[7]} <span aria-hidden="true">↑</span></a></div>
</div></footer>'''

def footer(lang):
    T = L[lang]
    return '</main>\n' + foot_html(lang) + f'''
<script type="application/json" id="ui">{json.dumps(dict({k: T[k] for k in ('sending','sent','err_name','err_email','err_msg','err_send','off_form','join_ok','join_auto','res_ok','kit_ok','kit_auto','copied','linkc','score_of')}, lang=lang), ensure_ascii=False)}</script>
<script src="/assets/site.js?v={V}" defer></script>
</body></html>
'''

def card(p, lang, feat=False):
    T = L[lang]; i = SLUG_I[p['slug']]
    ser = SERIES[p['series']][lang]
    starter = ' data-starter' if p['slug'] in STARTER else ''
    h = title_of(p, lang); sub = sub_of(p, lang)
    url = href(lang, f"/notes/{p['slug']}/")
    if feat:
        return f'''<a class="card feat" href="{url}" data-i="{i}" data-series="{p['series']}"{starter}>
  <div style="display:grid;gap:14px"><div class="meta"><span class="tag">{e(ser)}</span><span>{T['no']} {i+1:02d}</span><span data-date></span></div>
  <h3>{dot(h)}</h3><p class="lead">{e(sub)}</p><span class="go arrow">{T['read']} </span></div>
  {mini(p, lang)}</a>'''
    return f'''<a class="card" href="{url}" data-i="{i}" data-series="{p['series']}"{starter}>
  <div class="meta"><span class="tag">{e(ser)}</span><span>{T['no']} {i+1:02d}</span></div>
  <h3>{dot(h)}</h3><p class="mut" style="font-size:15px">{e(sub)}</p><span class="meta" data-date></span></a>'''

def mini(p, lang):
    """Small preview of the note's checklist or steps."""
    items = []
    for s in p[lang]:
        if s['t'] in ('list',): items += s['items']
        elif s['t'] == 'flow': items += s['steps']
        elif s['t'] == 'pt' and s.get('h'): items.append(s['h'])
    if not items:
        s = p[lang][0]
        return f'<div class="mini"><p>{e(s.get("d") or s.get("s") or "")}</p></div>'
    return '<div class="mini"><ul>' + ''.join(f'<li>{e(x)}</li>' for x in items[:4]) + '</ul></div>'


WHO = {'en': {'k': 'Who we are', 'h': 'A systems studio in Amman', 'p': 'We bring order to the work behind a business, then hand it over so it runs without us.',
              'lh': 'Free systems, every week', 'lp': 'The latest notes, templates, PDFs and tools.', 'wh': 'Real work, running today', 'wb': 'How we built them'},
       'ar': {'k': 'مين إحنا', 'h': 'استوديو أنظمة بعمّان', 'p': 'بنرتّب الشغل اللي ورا أي بزنس: كيف بتنأخذ القرارات، كيف بتمشي المهام، كيف بنتعامل مع المخاطر، وأي أدوات بتربط كل هالإشي ببعض. وبعدين بنسلّمكم إياه، عشان يمشي من دوننا.',
              'lh': 'أنظمة ببلاش، كل أسبوع', 'lp': 'آخر الملاحظات والنماذج والملفات والأدوات. بتنقرأ بثلاث دقايق، وبتنستعمل بنفس اليوم.', 'wh': 'شغل حقيقي، شغّال اليوم', 'wb': 'كيف بنيناهم'}}
def home_tile(c, lang):
    t, u = c['links'][0]
    ext = ' target="_blank" rel="noopener"' if u.startswith('http') else ''
    return f'<a class="wt2" href="{u}"{ext}><span class="tag">{e(c["tag"])}</span><h3 class="ltr" lang="en">{e(c["wm"])}<i class="d">.</i></h3><p class="mut">{e(c["sub"]) if lang == "en" else e(c["lead"])}</p><span class="go arrow">{e(t)} </span></a>'

# ---------------- home ----------------
def home(lang):
    T = L[lang]; path = '/'
    dots = ''.join(f'<i class="{"g" if (r*7+c) in (17, 23, 31) else ""}" style="top:{r*12.5}%;left:{c*12.5}%"></i>' for r in range(8) for c in range(8) if (r + c) % 2 == 0)
    cards = ''.join(card(p, lang, feat=True) for p in POSTS)
    prin = ''.join(f'<li><span class="n">0{k+1}</span><b>{e(x)}</b></li>' for k, x in enumerate(T['pr']))
    offers = ''.join(f'<button class="otab" type="button" role="tab" id="ot{k}" aria-controls="opan" aria-selected="{"true" if k == 0 else "false"}" tabindex="{0 if k == 0 else -1}" data-k="{k}"><span class="n">0{k+1}</span><span>{e(o[0])}</span><svg viewBox="0 0 16 16" aria-hidden="true"><path d="m6 3 5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button>' for k, o in enumerate(OFFERS[lang]))
    off_rel = {0: 'risk-list-15-min', 1: 'decision-map', 2: 'why-new-tools-fail', 3: 'map-a-workflow'}
    odata = [{'h': o[0], 'lead': o[1], 'items': o[2], 'rel': '' if not RESOURCES else title_of(POSTS[SLUG_I[off_rel[k]]], lang), 'url': href(lang, f"/notes/{off_rel[k]}/")} for k, o in enumerate(OFFERS[lang])]
    W = WHO[lang]; how = ''.join(f'<li><span class="n">0{k+1}</span><b>{e(h)}<i class="d">.</i></b><p class="mut">{e(t)}</p></li>' for k, (h, t) in enumerate(PF[lang]['how']))
    tiles = work_cards(lang)
    return head(lang, 'OOS — Order of Systems', T['site_desc'], path) + header(lang, 'home', path, dark=True) + f'''
<section class="hero t-ink"><div class="dots" aria-hidden="true">{dots}</div><div class="wrap">
  <p class="kick">Amman · Jordan</p>
  <h1 style="margin-top:22px" lang="en" dir="ltr">Order of Systems<i class="d">.</i></h1>
  <div class="def"><span class="ph ltr">{e(L['en']['phon'])}</span><span class="ar" lang="ar">ترتيب الأنظمة</span><p>{e(T['def'])}</p></div>
  <p class="slg"><b class="ltr" lang="en">engineering change<i class="d">.</i></b><span>{e(T['slg2'])}</span></p>
  <div class="btns"><a class="btn gold arrow" href="{A(lang, 'talk')}">{T['nav_talk']} </a><a class="btn line" href="{A(lang, 'port')}">{NM[lang]['port']}</a></div>
</div></section>

<section class="sec t-soft" id="who" data-name="{W['k']}"><div class="wrap">
  <div class="hd"><p class="kick">{W['k']}</p><h2>{dot(W['h'])}</h2><p>{e(W['p'])}</p></div>
  <ol class="prin p3 p4">{how}</ol>
</div></section>

<section class="sec t-ink" id="offerings" data-name="{T['off_k']}"><div class="wrap">
  <div class="hd"><p class="kick">{T['off_k']}</p><h2>{dot(T['off_h'])}</h2><p>{e(T['off_p'])}</p></div>
  <div class="offers"><div class="otabs" role="tablist" aria-label="{T['off_k']}">{offers}</div><div class="opan" id="opan" role="tabpanel" aria-live="polite"></div></div>
  <script type="application/json" id="odata">{json.dumps({'o': odata, 'typ': T['typ'], 'look': T['look'], 'sf': T['start_free']}, ensure_ascii=False)}</script>
</div></section>

<section class="sec t-white" id="portfolio" data-name="{NM[lang]['port']}"><div class="wrap">
  <div class="hd"><p class="kick">{NM[lang]['port']}</p><h2>{dot(W['wh'])}</h2></div>
  {tiles}
</div></section>

<section class="sec t-gold" id="talk"><div class="wrap talk">
  <div class="hd" style="margin:0"><p class="kick">{T['talk_k']}</p><h2>{dot(T['talk_h'])}</h2><p>{e(T['talk_p'])}</p></div>
  <form class="form" data-form="talk" novalidate>
    <div class="two"><label>{T['name']}<input name="name" autocomplete="name" required></label><label>{T['email']}<input name="email" type="email" autocomplete="email" required></label></div>
    <label>{T['company']}<input name="company" autocomplete="organization"></label>
    <label>{T['msg']}<textarea name="message" placeholder="{e(T['msg_ph'])}" required></textarea></label>
    <label class="hp" aria-hidden="true">Website<input name="_honey" tabindex="-1" autocomplete="off"></label>
    <div class="btns"><button class="btn" type="submit">{T['send']}</button></div><p class="st" role="status"></p>
  </form>
</div></section>
''' + '<link rel="stylesheet" href="/assets/sections.css?v=2"><script src="/assets/sections.js?v=1" defer></script>\n' + footer(lang)

def join_form(lang, where):
    T = L[lang]
    return f'''<div style="display:grid;gap:14px">
    <form class="form" data-form="join" data-where="{where}" novalidate>
      <label>{T['email']}<span class="inline"><input name="email" type="email" autocomplete="email" required placeholder="you@company.com" dir="ltr"><button class="btn gold" type="submit">{T['join_btn']}</button></span></label>
      <label class="hp" aria-hidden="true">Website<input name="_honey" tabindex="-1" autocomplete="off"></label><p class="st" role="status"></p>
    </form>
    <div data-wa hidden><a class="btn line" target="_blank" rel="noopener">{T['join_wa']} ↗</a></div>
    <div data-follow hidden><p class="mut" style="font-size:14px">{T['join_follow']}</p><div class="socials" data-socials></div></div>
  </div>'''


# ---------------- portfolio ----------------
def portfolio(lang):
    T = L[lang]; P = PF[lang]; path = '/portfolio/'
    stats = ''.join(f'<li><b>{e(v)}</b><span>{e(k)}</span></li>' for v, k in P['stats'])
    idx = ''.join(f'<a href="#{c["id"]}"><span class="n">0{i+1}</span><b class="ltr" lang="en">{e(c["wm"])}</b><span>{e(c["sub"])}</span></a>' for i, c in enumerate(P['cases']))
    out = ''
    for i, c in enumerate(P['cases']):
        def lk(k, t, u):
            ext = u.startswith('http'); pdf = u.endswith('.pdf')
            cls = 'btn' + (' gp' if c['tone'] == 'ink' and k == 0 else '') + (' line' if k else '')
            return f'<a class="{cls}" href="{u}"{" target=\"_blank\" rel=\"noopener\"" if ext else ""}{" download" if pdf else ""}>{e(t)}{" ↗" if ext else ""}</a>'
        links = ''.join(lk(k, t, u) for k, (t, u) in enumerate(c['links']))
        top = (f'<p class="kick">0{i+1} · {e(c["tag"])}</p>'
               f'<h2 class="wmk ltr" lang="en">{e(c["wm"])}<i class="d">.</i></h2>'
               f'<p class="csub ltr" lang="en">{e(c["sub"])}</p>'
               f'<p class="lede2">{e(c["lead"])}</p><div class="btns">{links}</div>')
        if 'dec' not in c:
            out += f'<section class="sec case short t-{c["tone"]}" id="{c["id"]}" data-name="{e(c["wm"])}"><div class="wrap"><div class="cl">{top}</div></div></section>\n'
            continue
        dec = ''.join(f'<li><span class="n">0{k+1}</span><div><b>{e(h)}<i class="d">.</i></b><p>{e(t)}</p></div></li>' for k, (h, t) in enumerate(c['dec']))
        chips = ''.join(f'<li>{e(x)}</li>' for x in c['inside'])
        note = f'<p class="cnote">{e(c["note"])}</p>' if c.get('note') else ''
        out += (f'<section class="sec case t-{c["tone"]}" id="{c["id"]}" data-name="{e(c["wm"])}"><div class="wrap cgrid">\n'
                f'  <div class="cl">{top}<p class="kick" style="margin-top:28px">{P["inside"]}</p><ul class="chips">{chips}</ul>{note}</div>\n'
                f'  <div class="cr"><div class="cprob"><p class="kick">{P["problem"]}</p><p>{e(c["problem"])}</p></div>'
                f'<p class="kick" style="margin-top:30px">{P["thinking"]}</p><ol class="dec">{dec}</ol></div>\n</div></section>\n')
    how = ''.join(f'<li><span class="n">0{k+1}</span><b>{e(h)}<i class="d">.</i></b><p class="mut">{e(t)}</p></li>' for k, (h, t) in enumerate(P['how']))
    return head(lang, P['title'], P['desc'], path) + header(lang, 'port', path) + f'''
<section class="sec lhero t-ink" data-name="{P['title']}"><div class="wrap">
  <p class="kick">{P['kick']}</p>
  <h1 class="lt">{dot(P['h1'])}</h1>
  <p class="lede2">{e(P['lede'])}</p>
  <ul class="stats">{stats}</ul>
  <nav class="pidx" aria-label="{P['idx']}">{idx}</nav>
</div></section>
{out}<section class="sec tight t-white" data-name="{P['how_h']}"><div class="wrap">
  <div class="hd"><h2>{dot(P['how_h'])}</h2></div><ol class="prin p3 p4">{how}</ol>
</div></section>
<section class="sec t-gold" data-name="{P['cta_k']}"><div class="wrap" style="display:grid;gap:14px">
  <p class="kick">{P['cta_k']}</p><h2 class="big-q">{dot(P['cta_h'])}</h2><p style="font-size:clamp(17px,1.5vw,20px);max-width:56ch">{e(P['cta_p'])}</p>
  <div class="btns" style="margin-top:12px"><a class="btn arrow" href="{A(lang, 'talk')}">{P['cta_b']} </a><a class="btn line" href="{href(lang, '/library/')}">{P['lib_b']}</a></div>
</div></section>
''' + footer(lang)


# ---------------- library feed (home carousel) ----------------
from kit import KIT
from space_page import space_page
KIT_BY_POST = {it['post']: (n, it) for n, it in enumerate(KIT, 1)}
RES = json.load(open(os.path.join(os.path.dirname(__file__), 'resources.json'), encoding='utf-8'))['items']
def latest_feed():
    notes = [{'i': i, 'starter': p['slug'] in STARTER, 'series': SERIES[p['series']]['en'], 'series_ar': SERIES[p['series']]['ar'],
              'url': f"/notes/{p['slug']}/", 'url_ar': f"/ar/notes/{p['slug']}/",
              'en': {'t': title_of(p, 'en'), 's': sub_of(p, 'en')}, 'ar': {'t': title_of(p, 'ar'), 's': sub_of(p, 'ar')}} for i, p in enumerate(POSTS)]
    return json.dumps({'launch': '2026-12-20', 'notes': notes, 'files': RES}, ensure_ascii=False)


FL = {'en': {'h': 'Templates and files', 'p': 'Download, fill in, use. Free.', 'pdf': 'PDF', 'excel': 'Excel', 'tool': 'Tool', 'guide': 'Guide', 'get': 'Download', 'open': 'Open'},
      'ar': {'h': 'نماذج وملفات', 'p': 'نزّلوها، عبّوها، استعملوها. ببلاش.', 'pdf': 'PDF', 'excel': 'Excel', 'tool': 'أداة', 'guide': 'دليل', 'get': 'نزّلوا', 'open': 'افتحوا'}}
def files_cards(lang):
    out = ''
    for r in sorted(RES, key=lambda x: x['date'], reverse=True):
        u = r['url'] if isinstance(r['url'], str) else r['url'][lang]
        dl = u.endswith(('.pdf', '.xlsx'))
        kitc = r['type'] in ('pdf', 'excel')
        ext = ' target="_blank" rel="noopener"' if u.startswith('http') else ''
        out += (f'<a class="card" href="{u}"{" download" if dl else ""}{ext}><div class="meta"><span class="tag">{FL[lang][r["type"]]}</span></div>'
                f'<h3>{dot(r[lang]["t"])}</h3><p class="mut" style="font-size:15px">{e(r[lang]["d"])}</p><span class="go arrow">{FL[lang]["get"] if (dl or kitc) else FL[lang]["open"]} </span></a>')
    return out

# ---------------- starter kit ----------------
KT = {'en': {'nav': 'Free kit', 'k': 'Free · PDF and Excel · English and Arabic', 'h': 'The OOS Starter Kit',
             'p': 'Ten templates to run your business on systems, not on memory. Each one goes with a post in our weekly series, and takes under 30 minutes to use.',
             'fh': 'Get all ten, free', 'fp': 'Tell us a little about your business. We send one useful system a week. No spam, and you can leave any time.',
             'name': 'Your name', 'email': 'Email', 'wa': 'WhatsApp (optional)', 'biz': 'Type of business', 'team': 'Team size', 'pain': 'What takes most of your time right now? (optional)',
             'bizo': ['Shop or retail', 'Café or restaurant', 'Clinic or health', 'Services or agency', 'Trading or distribution', 'Non-profit', 'Other'],
             'teamo': ['Just me', '2 to 5', '6 to 20', '21 to 50', 'More than 50'], 'btn': 'Get the kit', 'pick': 'Choose',
             'on_h': 'You’re in', 'on_p': 'Download anything below. We also sent the links to your email.', 'zip': 'Download all ten (zip)',
             'in': 'What’s inside', 'post': 'Goes with the post', 'get': 'Download', 'alt': 'عربي', 'lock': 'Fill the short form above to download.',
             'hh': 'Want these running in your team', 'hp': 'We set up the systems behind these templates in four weeks, train your team, and hand them over.', 'hb': 'Book a free 20-minute call',
             'box': 'Free template', 'boxb': 'Get it free', 'priv': 'We only use your details to send you the kit and our weekly system.'},
      'ar': {'nav': 'العدّة ببلاش', 'k': 'ببلاش · PDF و Excel · عربي وإنجليزي', 'h': 'عدّة البداية من OOS',
             'p': 'عشر نماذج عشان شغلكم يمشي على أنظمة، مش على الذاكرة. كل وحدة إلها بوست بسلسلتنا الأسبوعية، وبتاخذ أقل من 30 دقيقة.',
             'fh': 'خذوا العشرة ببلاش', 'fp': 'احكولنا شوي عن شغلكم. منبعث نظام واحد مفيد كل أسبوع. بدون إزعاج، وبتقدروا تطلعوا أي وقت.',
             'name': 'الاسم', 'email': 'الإيميل', 'wa': 'واتساب (اختياري)', 'biz': 'نوع الشغل', 'team': 'حجم الفريق', 'pain': 'شو أكثر إشي بياخذ من وقتكم هالفترة؟ (اختياري)',
             'bizo': ['محل أو تجزئة', 'كافيه أو مطعم', 'عيادة أو صحة', 'خدمات أو وكالة', 'تجارة أو توزيع', 'منظمة غير ربحية', 'غير هيك'],
             'teamo': ['أنا لحالي', '2 لـ 5', '6 لـ 20', '21 لـ 50', 'أكثر من 50'], 'btn': 'بدي العدّة', 'pick': 'اختاروا',
             'on_h': 'صرتوا معنا', 'on_p': 'نزّلوا اللي بدكم إياه تحت. وبعثنالكم الروابط عالإيميل كمان.', 'zip': 'نزّلوا العشرة مع بعض (zip)',
             'in': 'شو جوّا العدّة', 'post': 'إلها بوست', 'get': 'نزّلوا', 'alt': 'English', 'lock': 'عبّوا النموذج القصير فوق عشان تنزّلوا.',
             'hh': 'بدكم هالأنظمة تشتغل عند فريقكم', 'hp': 'منجهّز الأنظمة اللي ورا هالنماذج بأربع أسابيع، مندرّب فريقكم، ومنسلّمكم إياها.', 'hb': 'احجزوا مكالمة 20 دقيقة ببلاش',
             'box': 'نموذج ببلاش', 'boxb': 'خذوه ببلاش', 'priv': 'منستعمل معلوماتكم بس عشان نبعتلكم العدّة والنظام الأسبوعي.'}}


def kit_box(p, lang):
    if p['id'] not in KIT_BY_POST: return ''
    n, it = KIT_BY_POST[p['id']]; K = KT[lang]
    return (f'<div class="box gold"><p class="kick">{K["box"]} · {n:02d}</p><h3>{dot(it[lang]["t"])}</h3><p>{e(it[lang]["line"])}</p>'
            f'<a class="btn sm arrow" href="{href(lang, "/kit/")}#{it["slug"]}">{K["boxb"]} </a></div>')


def kit(lang):
    T = L[lang]; K = KT[lang]; path = '/kit/'; other = 'ar' if lang == 'en' else 'en'
    by_post = {p['id']: p for p in POSTS}
    opts = lambda xs: f'<option value="">{K["pick"]}</option>' + ''.join(f'<option>{e(x)}</option>' for x in xs)
    cards = ''
    for n, it in enumerate(KIT, 1):
        c = it[lang]; ext = it['type']; ps = by_post.get(it['post'])
        tag = 'PDF' if ext == 'pdf' else 'Excel'
        post = f'<p class="mut" style="font-size:13px">{K["post"]}: <a href="{href(lang, "/notes/" + ps["slug"] + "/")}">{e(title_of(ps, lang))}</a></p>' if ps else ''
        cards += (f'<article class="kc" id="{it["slug"]}"><div class="kn"><b>{n:02d}</b><span class="tag">{tag}</span></div><h3>{dot(c["t"])}</h3><p class="mut">{e(c["line"])}</p>{post}'
                  f'<div class="kb"><a class="btn sm gold arrow" data-kit-dl href="/files/kit/{it["slug"]}-{lang}.{ext}" download>{K["get"]} </a>'
                  f'<a class="lk2" data-kit-dl href="/files/kit/{it["slug"]}-{other}.{ext}" download lang="{other}">{K["alt"]}</a></div></article>')
    return head(lang, K['h'], K['p'], path) + header(lang, 'kit', path) + f'''
<section class="sec lhero t-ink" data-name="{K['nav']}"><div class="wrap kithero">
  <div><p class="kick">{K['k']}</p><h1 class="lt">{dot(K['h'])}</h1><p class="lede" style="max-width:620px">{e(K['p'])}</p></div>
  <div class="kitform" id="get">
    <div data-kit-locked>
      <h2 style="font-size:clamp(24px,2.6vw,34px)">{dot(K['fh'])}</h2><p class="mut" style="margin:8px 0 16px">{e(K['fp'])}</p>
      <form class="form" data-form="kit" novalidate>
        <label>{K['name']}<input name="name" autocomplete="name" required></label>
        <label>{K['email']}<input name="email" type="email" autocomplete="email" required placeholder="you@company.com" dir="ltr"></label>
        <label>{K['wa']}<input name="whatsapp" type="tel" autocomplete="tel" dir="ltr" placeholder="+962"></label>
        <div class="two"><label>{K['biz']}<select name="business">{opts(K['bizo'])}</select></label><label>{K['team']}<select name="team">{opts(K['teamo'])}</select></label></div>
        <label>{K['pain']}<input name="pain"></label>
        <label class="hp" aria-hidden="true">Website<input name="_honey" tabindex="-1" autocomplete="off"></label>
        <button class="btn gold arrow" type="submit">{K['btn']} </button><p class="st" role="status"></p>
        <p class="mut" style="font-size:12px">{e(K['priv'])}</p>
      </form>
    </div>
    <div data-kit-open hidden><h2 style="font-size:clamp(24px,2.6vw,34px)">{dot(K['on_h'])}</h2><p class="mut" style="margin:8px 0 16px">{e(K['on_p'])}</p>
      <a class="btn gold arrow" href="/files/kit/oos-starter-kit-{lang}.zip" download data-kit-dl>{K['zip']} </a></div>
  </div>
</div></section>
<section class="sec t-soft" data-name="{K['in']}"><div class="wrap">
  <div class="hd"><h2>{dot(K['in'])}</h2><p class="mut" data-kit-locked>{e(K['lock'])}</p></div>
  <div class="kgrid">{cards}</div>
</div></section>
<section class="sec t-ink" data-name="{K['hh']}"><div class="wrap"><div class="hd"><h2>{dot(K['hh'])}</h2><p>{e(K['hp'])}</p></div>
  <div class="btns" style="margin-top:22px"><a class="btn gold arrow" href="{A(lang, 'talk')}">{K['hb']} </a></div></div></section>
''' + footer(lang)

# ---------------- library ----------------
def library(lang):
    T = L[lang]; N = NM[lang]; path = '/library/'
    cnt = {k: sum(1 for p in POSTS if p['series'] == k) for k in SERIES}
    ser = ''.join(f'<button type="button" aria-pressed="false" data-f="{k}"><span class="n">0{n+1}</span><span>{e(v[lang])}</span><b>{cnt[k]}</b></button>' for n, (k, v) in enumerate(SERIES.items()))
    cards = ''.join(card(p, lang) for p in POSTS)
    feats = ''.join(card(p, lang, feat=True) for p in POSTS)
    stats = ''.join(f'<li><b>{e(v)}</b><span>{e(k)}</span></li>' for v, k in N['stats'])
    how = ''.join(f'<li><span class="n">0{k+1}</span><b>{e(h)}<i class="d">.</i></b><p class="mut">{e(t)}</p></li>' for k, (h, t) in enumerate(N['how3']))
    return head(lang, T['lib_h'], T['lib_p'], path) + header(lang, 'lib', path) + f'''
<section class="sec lhero t-ink" data-name="{N['lib']}"><div class="wrap">
  <p class="kick">{T['nav_library']} · <span lang="en">EN</span> / <span lang="ar">عربي</span></p>
  <h1 class="lt">{dot(T['lib_h'])}</h1>
  <p class="lede2">{e(T['lib_p'])}</p>
  <ul class="stats">{stats}</ul>
  <p class="kick" style="margin-top:clamp(36px,5vw,56px)">{N['week']}</p>
  <div class="grid" data-latest="1" style="margin-top:14px">{feats}</div>
</div></section>
<section class="sec t-soft" id="notes" data-name="{N['all']}"><div class="wrap">
  <div class="hd"><h2>{dot(N['all'])}</h2><p>{e(N['how3'][0][1])} {e(N['how3'][1][1])}</p></div>
  <div class="libx">
    <div class="filters" role="group" aria-label="{N['all']}"><button type="button" aria-pressed="true" data-f=""><span class="n">00</span><span>{T['f_all']}</span><b>{len(POSTS)}</b></button>{ser}</div>
    <div><div class="grid g2" data-lib>{cards}</div>
    <p class="empty" data-empty hidden>{T['lib_empty']}</p>
    <p class="soon" data-soon hidden><span><b data-count></b> {T['coming']} <b data-next></b></span><a class="btn sm" href="#join">{T['join_btn']}</a></p></div>
  </div>
</div></section>
<section class="sec t-white" id="files" data-name="{FL[lang]['h']}"><div class="wrap">
  <div class="hd"><h2>{dot(FL[lang]['h'])}</h2><p>{FL[lang]['p']}</p></div>
  <div class="grid g3">{files_cards(lang)}</div>
</div></section>
<section class="sec tight t-soft" data-name="{N['how']}"><div class="wrap">
  <div class="hd"><h2>{dot(N['how'])}</h2></div><ol class="prin p3">{how}</ol>
</div></section>
<section class="sec t-gold" data-name="{N['chk']}"><div class="wrap" style="display:grid;gap:12px">
  <p class="kick">{T['chk_k']}</p><h2 class="big-q">{e(T['chk_h'])}?</h2>
  <div class="scale" aria-hidden="true">{''.join('<i class="on"></i>' if k < 6 else '<i></i>' for k in range(10))}</div>
  <p style="font-size:clamp(17px,1.5vw,20px);max-width:56ch">{e(T['chk_p'])}</p>
  <div class="btns" style="margin-top:18px"><a class="btn arrow" href="{href(lang, '/tools/systems-check/')}">{T['chk_cta']} </a><a class="btn line" href="{href(lang, '/tools/risk-list/')}">{T['risk_title']}</a></div>
</div></section>
<section class="sec t-ocean" id="join" data-name="{N['join']}"><div class="wrap join">
  <div class="hd" style="margin:0"><p class="kick">{T['join_k']}</p><h2>{dot(T['join_h'])}</h2><p>{e(T['join_p'])}</p></div>{join_form(lang, 'library')}
</div></section>
''' + footer(lang)

# ---------------- note ----------------
def blocks(p, lang):
    T = L[lang]; out = []; li = 0
    for s in p[lang]:
        t = s['t']
        if t in ('cover', 'end'): continue
        if t == 'def':
            out.append(f'<div class="defb"><div class="w ltr" lang="en">{dot(s["w"])}</div><div class="ar" lang="ar">{e(s.get("ar", ""))}</div><p>{e(s["d"])}</p><p class="s">{e(s.get("s", ""))}</p></div>')
        elif t == 'pt':
            out.append(f'<div class="step"><span class="n">{e(s.get("n", ""))}</span><div><h2>{dot(s["h"])}</h2><p class="mut" style="font-size:18px">{e(s.get("b", ""))}</p></div></div>')
        elif t == 'list':
            items = ''.join(f'<li><label><input type="checkbox" data-ck="{p["slug"]}:{li}:{k}"><span>{e(x)}</span></label></li>' for k, x in enumerate(s['items']))
            li += 1
            out.append(f'<div class="blk"><h2>{dot(s["h"])}</h2><ul class="ck">{items}</ul></div>')
        elif t == 'flow':
            out.append(f'<div class="blk"><h2>{dot(s["h"])}</h2><ol class="flow">{"".join(f"<li><span>{e(x)}</span></li>" for x in s["steps"])}</ol></div>')
        elif t == 'vs':
            a, b = s['a'], s['b']
            col = lambda c: f'<div><h3>{e(c["h"])}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in c["items"])}</ul></div>'
            out.append(f'<div class="blk"><h2>{dot(s["h"])}</h2><div class="vs">{col(a)}{col(b)}</div></div>')
        elif t == 'table':
            th = ''.join(f'<th>{e(c)}</th>' for c in s['cols'])
            tr = ''.join('<tr>' + ''.join(f'<td>{e(c)}</td>' for c in r) + '</tr>' for r in s['rows'])
            out.append(f'<div class="blk"><h2>{dot(s["h"])}</h2><div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div></div>')
        elif t == 'quote':
            ar = re.search('[\u0600-\u06FF]', s['q']) is not None
            out.append(f'<div class="quote"><p class="q{" x" if s.get("strike") else ""}" lang="{"ar" if ar else "en"}" dir="{"rtl" if ar else "ltr"}">{e(s["q"])}</p><p>{e(s.get("s", ""))}</p></div>')
        elif t == 'poll':
            opts = ''.join(f'<button type="button" aria-pressed="false"><b>{"ABCD"[k] if lang == "en" else "أبجد"[k]}</b><span>{e(o)}</span></button>' for k, o in enumerate(s['opts']))
            out.append(f'<div class="blk"><div class="poll" data-poll>{opts}<div class="ans" hidden><p>{e(T["poll_ans"])}</p><p style="margin-top:12px"><a class="btn sm arrow" href="{href(lang, "/tools/systems-check/")}">{T["poll_cta"]} </a></p></div></div></div>')
        elif t == 'phone':
            out.append(f'<div class="defb" style="background:var(--ink)"><div class="w" style="font-size:clamp(26px,3.4vw,40px)">{dot(s["h"])}</div><p style="margin-top:12px">{e(s["b"])}</p><p style="margin-top:20px"><a class="btn gold sm" href="https://oshakkman.github.io/Rafiq/guide/{"ar.html" if lang == "ar" else ""}" target="_blank" rel="noopener">{L[lang]["raf_b"]} ↗</a></p></div>')
        elif t == 'site':
            out.append(f'<div class="defb" style="background:var(--ocean)"><div class="w ltr" style="font-size:clamp(26px,3.4vw,40px)">{e(s["d"])}</div><p style="margin-top:12px">{e(s["h"])}</p><p style="margin-top:20px"><a class="btn sm" style="background:#fff;color:var(--ink);border-color:#fff" href="https://osamashakman.net" target="_blank" rel="noopener">{L[lang]["osa_b"]} ↗</a></p></div>')
    return '\n'.join(out)

def note(p, lang):
    T = L[lang]; i = SLUG_I[p['slug']]; slug = p['slug']; path = f'/notes/{slug}/'
    h = title_of(p, lang); sub = sub_of(p, lang); ser = SERIES[p['series']][lang]
    cap = p['cap'][lang].strip()
    tool = NOTE_TOOL.get(slug, 'check')
    tool_box = (f'<div class="box ink"><h3>{T["risk_title"]}<i class="d">.</i></h3><p>{e(T["tool2_d"])}</p><a class="btn gold sm arrow" href="{href(lang, "/tools/risk-list/")}">{T["open_tool"]} </a></div>' if tool == 'risk'
                else f'<div class="box ink"><h3>{T["side_chk_h"]}<i class="d">.</i></h3><p>{e(T["side_chk_p"])}</p><a class="btn gold sm arrow" href="{href(lang, "/tools/systems-check/")}">{T["chk_cta"]} </a></div>')
    starter = ' data-starter' if slug in STARTER else ''
    desc = (sub or cap.split('\n')[0])[:160]
    return head(lang, h, desc, path) + header(lang, 'lib', path) + f'''
<article data-note data-i="{i}" data-slug="{slug}"{starter}>
<section class="note-hd t-ink" data-name="{NM[lang]['note']}"><div class="wrap">
  <div class="meta"><a class="tag" href="{href(lang, '/library/')}" style="text-decoration:none">{e(ser)}</a><span>{T['no']} {i+1:02d}</span><span data-date></span></div>
  <h1>{dot(h)}</h1>{f'<p class="sub">{e(sub)}</p>' if sub and p[lang][0]['t'] == 'cover' else ''}
  <div class="tools noprint" data-unlocked><button class="btn sm line" type="button" data-copy>{T['copy']}</button><button class="btn sm line" type="button" data-print>{T['print']}</button><button class="btn sm line" type="button" data-share>{T['share']}</button></div>
</div></section>
<section class="t-soft nbody" data-name="{NM[lang]['read']}"><div class="wrap art">
  <div class="body">
    <div class="locked" data-locked hidden><p class="kick">{T['no']} {i+1:02d}</p><h2>{T['locked_h']} <span data-date-long></span><i class="d">.</i></h2><p>{e(T['locked_p'])}</p>{join_form(lang, 'locked')}</div>
    <div class="body" data-unlocked>
      <div class="blk"><p class="kick">{T['short']}</p><p class="lede">{e(cap)}</p></div>
      {blocks(p, lang)}
      <p class="prog noprint" data-prog hidden><span data-pc></span> {T['done_of']} · <button type="button" data-reset style="background:none;border:0;color:inherit;text-decoration:underline;cursor:pointer;font:inherit">{T['reset']}</button></p>
    </div>
    <nav class="pn noprint" data-pn aria-label="{T['prev']} / {T['next']}"></nav>
    <p class="noprint"><a href="{href(lang, '/library/')}" class="arrow" style="font-weight:500">{T['back_lib']} </a></p>
  </div>
  <aside class="side noprint">
    {kit_box(p, lang)}
    {tool_box}
    <div class="box"><h3>{T['side_join_h']}<i class="d">.</i></h3><p class="mut">{e(T['side_join_p'])}</p>{join_form(lang, 'note:' + slug)}</div>
    <div class="box gold"><h3>{T['side_talk_h']}</h3><p>{e(T['side_talk_p'])}</p><a class="btn sm" href="{A(lang,'talk')}">{T['side_talk_b']}</a></div>
  </aside>
</div></section>
</article>
<script type="application/json" id="ndata">{json.dumps({'titles': [title_of(q, lang) for q in POSTS], 'slugs': [q['slug'] for q in POSTS], 'starter': STARTER, 'L': {k: T[k] for k in ('prev', 'next', 'next_on', 'copied', 'linkc')}}, ensure_ascii=False)}</script>
''' + footer(lang)

# ---------------- tools ----------------
def tools_index(lang):
    T = L[lang]; path = '/tools/'
    return head(lang, T['tools_h'], T['tools_p'], path) + header(lang, 'tools', path) + f'''
<section class="sec t-ink" data-name="{NM[lang]['tools']}"><div class="wrap">
  <div class="hd"><p class="kick">{T['nav_tools']}</p><h1 style="font-size:clamp(36px,6vw,72px)">{dot(T['tools_h'])}</h1><p>{e(T['tools_p'])}</p></div>
  <div class="grid g2">
    <a class="card t-gold" href="{href(lang, '/tools/systems-check/')}" style="min-height:260px"><span class="tag">2 min</span><h3 style="font-size:clamp(24px,2.6vw,34px)">{dot(T['chk_title'])}</h3><p>{e(T['tool1_d'])}</p><span class="go arrow">{T['open_tool']} </span></a>
    <a class="card t-ink" href="{href(lang, '/tools/risk-list/')}" style="min-height:260px"><span class="tag">15 min</span><h3 style="font-size:clamp(24px,2.6vw,34px)">{dot(T['risk_title'])}</h3><p>{e(T['tool2_d'])}</p><span class="go arrow">{T['open_tool']} </span></a>
  </div>
</div></section>
''' + footer(lang)

def check(lang):
    T = L[lang]; path = '/tools/systems-check/'
    qs = ''.join(f'''<div class="qi" data-q="{k}"><p><span class="area">{e(T['areas'][Q_AREA[k]])}</span>{k+1}. {e(q)}</p>
      <div class="yn" role="group" aria-label="{k+1}"><button type="button" class="yes" aria-pressed="false" data-v="1">{T['yes']}</button><button type="button" class="no" aria-pressed="false" data-v="0">{T['no_']}</button></div></div>''' for k, q in enumerate(T['qs']))
    data = {'area': Q_AREA, 'areas': T['areas'], 'band': T['band'], 'notes': [[{'slug': s, 'i': SLUG_I[s], 't': title_of(POSTS[SLUG_I[s]], lang), 'url': href(lang, f'/notes/{s}/')} for s in a] for a in AREA_NOTES],
            'offer': [OFFERS[lang][k][0] for k in AREA_OFFER], 'L': {k: T[k] for k in ('score_of', 'weakest', 'fix_h', 'rel_off', 'rel_off2', 'answered')}}
    return head(lang, T['chk_title'], T['tool1_d'], path) + header(lang, 'tools', path) + f'''
<section class="sec tight t-soft" data-name="{NM[lang]['chk']}"><div class="wrap" style="max-width:880px">
  <div class="hd"><p class="kick">{T['nav_tools']} · 2 min</p><h1 style="font-size:clamp(32px,5vw,60px)">{e(T['chk_h'])}?</h1><p>{e(T['chk_lead'])}</p></div>
  <div class="quiz" data-quiz>{qs}</div>
  <div data-result hidden style="margin-top:28px"></div>
  <div class="box" data-mail hidden style="margin-top:18px;background:#fff"><h3>{T['res_mail_h']}<i class="d">.</i></h3><p class="mut">{e(T['res_mail_p'])}</p>
    <form class="form" data-form="result" novalidate><label>{T['email']}<span class="inline"><input name="email" type="email" autocomplete="email" required dir="ltr"><button class="btn gold" type="submit">{T['res_send']}</button></span></label><label class="hp" aria-hidden="true">Website<input name="_honey" tabindex="-1" autocomplete="off"></label><p class="st" role="status"></p></form>
    <div class="btns"><button class="btn sm line" type="button" data-retake>{T['retake']}</button><button class="btn sm line" type="button" data-share>{T['share_score']}</button></div>
  </div>
</div></section>
<div class="qbar noprint" data-qbar><span class="p"><b data-n>0</b>/10 {T['answered']}</span><button class="btn" type="button" data-see disabled>{T['see']}</button></div>
<script type="application/json" id="cdata">{json.dumps(data, ensure_ascii=False)}</script>
''' + footer(lang)

def risk(lang):
    T = L[lang]; path = '/tools/risk-list/'
    c = T['risk_cols']
    data = {'lv': T['risk_lv'], 'iv': T['risk_iv'], 'ph': T['risk_ph'], 'own': T['risk_own'], 'ex': T['risk_ex'], 'cols': c}
    leg = T['risk_leg']
    return head(lang, T['risk_title'], T['tool2_d'], path) + header(lang, 'tools', path) + f'''
<section class="sec tight t-soft" data-name="{T['risk_title']}"><div class="wrap">
  <div class="hd"><p class="kick">{T['nav_tools']} · 15 min</p><h1 style="font-size:clamp(32px,5vw,60px)">{dot(T['risk_title'])}</h1><p>{e(T['risk_lead'])}</p></div>
  <div class="rk-h"><span>{c[0]}</span><span>{c[1]}</span><span>{c[2]}</span><span>{c[3]}</span><span>{c[4]}</span><span></span></div>
  <div class="risks" data-risks></div>
  <div class="btns noprint" style="margin-top:16px"><button class="btn" type="button" data-add>+ {T['risk_add']}</button><button class="btn line" type="button" data-print>{T['print']}</button><button class="btn line" type="button" data-copy>{T['copy']}</button></div>
  <div class="legend" style="margin-top:22px"><span><i style="background:var(--ink)"></i>{leg[0]}</span><span><i style="background:var(--gold)"></i>{leg[1]}</span><span><i style="background:#fff;border:1px solid #ccc"></i>{leg[2]}</span></div>
  <p class="mut" style="margin-top:14px;max-width:70ch;font-size:15px">{e(T['risk_note'])}</p>
  <div class="box ink noprint" style="margin-top:28px;max-width:560px"><h3>{T['side_talk_h']}</h3><p>{e(T['side_talk_p'])}</p><a class="btn gold sm" href="{A(lang,'talk')}">{T['side_talk_b']}</a></div>
</div></section>
<script type="application/json" id="rdata">{json.dumps(data, ensure_ascii=False)}</script>
''' + footer(lang)

# ---------------- start (link in bio) ----------------
def start(lang):
    T = L[lang]; path = '/start/'
    return head(lang, 'OOS — Order of Systems', T['bio_h'], path) + f'''<body class="t-ink"><main class="bio" id="main"><div class="wrap">
  <div class="lg"><img src="/logo-black.png" alt="OOS" width="40" height="40"></div>
  <p class="kick">OOS — Order of Systems</p>
  <h1 style="margin-top:10px">{e(T['bio_h'])}</h1>
  <p class="slg" style="margin:14px 0 0"><b class="ltr" lang="en" style="font-size:18px">engineering change<i class="d">.</i></b></p>
  <nav class="links">
    <a class="hl" data-latest-link href="{href(lang, '/library/')}"><b>{T['bio_week']}</b><span data-latest-title>{T['bio_week_s']}</span></a>
    <a class="hl" href="{href(lang, '/kit/')}"><b>{KT[lang]['h']}</b><span>{KT[lang]['k']}</span></a>
    <a href="{href(lang, '/tools/systems-check/')}"><b>{T['chk_title']}</b><span>{T['bio_chk_s']}</span></a>
    <a href="{href(lang, '/library/')}"><b>{T['nav_library']}</b><span>{T['bio_lib_s']}</span></a>
    <a href="{A(lang,'join')}" data-join-link><b>{T['join_btn']}</b><span>{T['bio_join_s']}</span></a>
    <a href="https://oshakkman.github.io/Rafiq/guide/{'ar.html' if lang == 'ar' else ''}"><b>RAFIQ</b><span>{T['bio_raf_s']}</span></a>
    <a href="{A(lang,'talk')}"><b>{T['nav_talk']}</b><span>{T['bio_talk_s']}</span></a>
  </nav>
  <p style="margin-top:22px;display:flex;gap:16px;justify-content:space-between;flex-wrap:wrap"><a href="{href(T['other'], path)}" lang="{T['other']}" data-lang="{T['other']}" style="opacity:.75">{T['other_label']}</a><a href="{href(lang, '/')}" style="opacity:.75">{T['home']} →</a></p>
</div></main>
<script type="application/json" id="sdata">{json.dumps({'titles': [title_of(q, lang) for q in POSTS], 'slugs': [q['slug'] for q in POSTS], 'starter': STARTER, 'pre': L[lang]['pre']}, ensure_ascii=False)}</script>
<script src="/assets/site.js?v={V}" defer></script></body></html>
'''

RS = json.load(open(os.path.join(ROOT, '_src/research.json'), encoding='utf-8'))
RT = {'en': {'k': 'Research', 'h': 'Numbers worth knowing', 'p': 'Sourced facts behind our posts, and what to do about each one this week. Every number links to where it comes from.',
             'do': 'Do this week', 'src': 'Source', 'lib': 'Research facts', 'lib_p': 'The numbers behind our posts, each with its source and one thing to do.', 'cta': 'See the research'},
      'ar': {'k': 'أبحاث', 'h': 'أرقام بتستاهل تعرفوها', 'p': 'الأرقام اللي ورا بوستاتنا، مع مصدر كل رقم، وشو تعملوا فيه هالأسبوع.',
             'do': 'اعملوها هالأسبوع', 'src': 'المصدر', 'lib': 'أرقام من الأبحاث', 'lib_p': 'الأرقام اللي ورا بوستاتنا، كل رقم مع مصدره وخطوة وحدة تعملوها.', 'cta': 'شوفوا الأرقام'}}

_LT = re.compile(r"[A-Za-z0-9$][A-Za-z0-9$%+×→:/\-–.,'’ ]*[A-Za-z0-9%$):]|[0-9]")
def arx(t):  # Arabic with English words: isolate each Latin/number run so it never flips
    return _LT.sub(lambda m: f'<bdi dir="ltr">{m.group(0)}</bdi>', e(t))

def research(lang):
    R = RT[lang]; ar = lang == 'ar'
    E = arx if ar else e
    def item(f):
        src = (f'<a href="{e(f["url"])}" target="_blank" rel="noopener">{e(f["src"])}</a>' if f['url'] else e(f['src']))
        do = ''.join(f'<li>{E(x)}</li>' for x in (f['do_ar'] if ar else f['do_en']))
        return (f'<article class="rf" id="r{f["n"]:02d}"><p class="rf-k">{f["n"]:02d}</p><p class="rf-n" dir="ltr">{e(f["num"])}</p>'
                f'<h2>{E(f["title_ar"] if ar else f["title_en"])}</h2><p class="rf-l">{E(f["ar"] if ar else f["en"])}</p>'
                + (f'<p class="rf-d">{R["do"]}</p><ul>{do}</ul>' if do else '') + f'<p class="rf-s">{R["src"]}: {src}</p></article>')
    css = '<style>.rfs{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,330px),1fr));gap:16px;margin-top:34px}.rf{background:rgba(var(--ln),.04);border:1px solid rgba(var(--ln),.1);border-radius:16px;padding:22px;scroll-margin-top:90px}.rf:target{outline:2px solid #E2A811}.rf-k{font:500 11px/1 Unbounded,sans-serif;letter-spacing:.14em;opacity:.6}.rf-n{font:600 clamp(30px,3.2vw,42px)/1.05 Unbounded,sans-serif;letter-spacing:-.03em;margin:12px 0 10px;color:#1A7AA3;text-align:start}.rf h2{font-size:18px;line-height:1.35}.rf-l{font-size:15px;opacity:.8;margin-top:8px}.rf-d{font-weight:600;font-size:13px;margin-top:14px}.rf ul{margin:6px 0 0;padding-inline-start:18px;font-size:14.5px;line-height:1.55}.rf-s{font-size:12.5px;opacity:.7;margin-top:14px}.rf-s a{color:inherit}</style>'
    return head(lang, R['h'], R['p'], '/research/', css) + header(lang, 'lib', '/research/') + f'''
<section class="sec t-soft" data-name="{R['k']}"><div class="wrap">
  <p class="kick">{R['k']}</p><h1 style="font-size:clamp(30px,4vw,48px)">{dot(R['h'])}</h1><p class="lede mut" style="max-width:62ch">{R['p']}</p>
  <div class="rfs">{''.join(item(f) for f in RS)}</div>
</div></section>
''' + footer(lang)

def notfound():
    T = L['en']
    return head('en', 'Page not found', T['nf_p'], '/404.html') + header('en', '', '/') + f'''
<section class="sec t-ink" data-name="404"><div class="wrap" style="display:grid;gap:18px;justify-items:start">
  <p class="kick">404</p><h1 style="font-size:clamp(34px,6vw,70px)">{dot(T['nf_h'])}</h1><p class="mut">{T['nf_p']}</p>
  <div class="btns"><a class="btn" href="/">{T['home']}</a><a class="btn line" href="/#portfolio">Portfolio</a></div>
  <p lang="ar" dir="rtl" class="mut">{L['ar']['nf_p']} <a href="/">{L['ar']['home']}</a></p>
</div></section>
''' + footer('en')

def redirect(to, pid):
    # short link used in captions: keeps any tracking tags, or adds a default one so visits from posts are counted
    base, _, frag = to.partition('#'); frag = ('#' + frag) if frag else ''
    return f'<!doctype html><meta charset="utf-8"><title>OOS</title><meta name="robots" content="noindex"><link rel="canonical" href="{base}"><script>location.replace("{base}"+(location.search||"?utm_source=social&utm_medium=shortlink&utm_campaign=community&utm_content={pid}")+(location.hash||"{frag}"))</script><meta http-equiv="refresh" content="0;url={to}"><a href="{to}">{to}</a>'

def moved(to):
    """Redirect for an old Arabic address. `to` may carry its own ?query and #section."""
    base, _, frag = to.partition('#')
    q = "'&'+location.search.slice(1)" if '?' in base else 'location.search'
    return (f'<!doctype html><meta charset="utf-8"><title>OOS</title><meta name="robots" content="noindex"><link rel="canonical" href="{SITE}{base.split("?")[0]}">'
            f'<script>location.replace("{base}"+(location.search?{q}:"")+(location.hash||"{"#" + frag if frag else ""}"))</script>'
            f'<meta http-equiv="refresh" content="0;url={to}"><a href="{to}">OOS</a>')

def main():
    for lang in ('en', 'ar'):
        pre = L[lang]['pre']
        # English home is the approved hand-made design (index.html); keep it.
        # The site is one bilingual site: old /ar/ links are redirected at the end of main().
        if lang != 'en':
            pass
        _lib = library(lang); R = RT[lang]
        _lib = _lib.replace('</main>', f'<section class="sec t-soft" data-name="{R["k"]}"><div class="wrap" style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:18px"><div><p class="kick">{R["k"]}</p><h2 style="font-size:clamp(24px,2.6vw,34px)">{dot(R["lib"])}</h2><p class="mut" style="max-width:56ch">{R["lib_p"]}</p></div><a class="btn" href="{href(lang, "/research/")}">{R["cta"]}</a></div></section></main>', 1)
        write(pre + '/library/', _lib)
        write(pre + '/research/', research(lang))
        # The portfolio page is retired: project cards on the home link straight to each project.
        write(pre + '/portfolio/', f'<!doctype html><meta charset="utf-8"><title>OOS</title><meta name="robots" content="noindex"><link rel="canonical" href="{A(lang, "port")}"><script>location.replace("{A(lang, "port")}")</script><a href="{A(lang, "port")}">OOS</a>')
        write(pre + '/tools/', tools_index(lang))
        write(pre + '/tools/systems-check/', check(lang))
        write(pre + '/tools/risk-list/', risk(lang))
        write(pre + '/start/', start(lang))
        write(pre + '/kit/', kit(lang))
        # SPACE: the approved barbershop design with the guided loyalty tour (_src/space_stars.html).
        # The older OOS-styled demo (space_page.py) is kept in the repo but no longer published.
        _sp = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'space_stars.html'), encoding='utf-8').read()
        _sp = _sp.replace('<head>', "<head><script>try{const k='space_stars_proto_v1_l',q=new URLSearchParams(location.search).get('lang');if(q==='ar'||q==='en')localStorage.setItem(k,q);else if(!localStorage.getItem(k))localStorage.setItem(k,'en')}catch(e){}</script>", 1)
        write(pre + '/space/', _sp)
        for p in POSTS:
            write(pre + f"/notes/{p['slug']}/", note(p, lang))
    for i, p in enumerate(POSTS):
        write(f'/n/{i+1:02d}/', redirect(f"/notes/{p['slug']}/", p['id']))
        write(f'/a/{i+1:02d}/', redirect(f"/ar/notes/{p['slug']}/", p['id']))
    for n, it in enumerate(KIT, 1):
        for d, pre in (('t', ''), ('ta', '/ar')):
            u = f'{pre}/kit/'
            write(f'/{d}/{n:02d}/', f'<!doctype html><meta charset="utf-8"><title>OOS Starter Kit</title><meta name="robots" content="noindex"><link rel="canonical" href="{u}"><script>location.replace("{u}"+(location.search||"?utm_source=social&utm_medium=shortlink&utm_campaign=community&utm_content=t{n:02d}")+"#{it["slug"]}")</script><meta http-equiv="refresh" content="0;url={u}#{it["slug"]}"><a href="{u}#{it["slug"]}">{u}</a>')
    for f in RS:
        write(f'/r/{f["n"]:02d}/', redirect(f'/research/#r{f["n"]:02d}', 'r%02d' % f['n']))
        write(f'/ra/{f["n"]:02d}/', redirect(f'/ar/research/#r{f["n"]:02d}', 'r%02d' % f['n']))
    write('/library/latest.json', latest_feed())
    if not RESOURCES:
        home_of = lambda pre: (pre + '/') if pre else '/'
        go = lambda to: f'<!doctype html><meta charset="utf-8"><title>OOS</title><meta name="robots" content="noindex"><link rel="canonical" href="{to}"><script>location.replace("{to}")</script><meta http-equiv="refresh" content="0;url={to}"><a href="{to}">{to}</a>'
        for lang in ('en', 'ar'):
            pre = L[lang]['pre']
            for pth in ['/library/', '/kit/', '/tools/', '/tools/systems-check/', '/tools/risk-list/', '/research/', '/start/'] + [f"/notes/{p['slug']}/" for p in POSTS]:
                write(pre + pth, go(home_of(pre)))
        for d, pre in (('t', ''), ('ta', '/ar'), ('n', ''), ('a', '/ar'), ('r', ''), ('ra', '/ar')):
            base = os.path.join(ROOT, d)
            if os.path.isdir(base):
                for sub in os.listdir(base): write(f'/{d}/{sub}/', go(home_of(pre)))
    # One bilingual site: every old Arabic address leads to the matching page, keeping #section and tracking tags.
    for pth in ['/', '/portfolio/']: write('/ar' + pth, moved('/' if pth == '/' else '/#portfolio'))
    write('/ar/space/', moved('/space/?lang=ar'))
    if not RESOURCES:
        for pth in ['/library/', '/kit/', '/tools/', '/tools/systems-check/', '/tools/risk-list/', '/research/', '/start/'] + [f"/notes/{p['slug']}/" for p in POSTS]:
            write('/ar' + pth, moved('/'))
        for d in ('a', 'ra', 'ta'):
            base = os.path.join(ROOT, d)
            if os.path.isdir(base):
                for sub in os.listdir(base): write(f'/{d}/{sub}/', moved('/'))
    _nf = re.sub(r'<link rel="alternate" hreflang[^>]*>', '', notfound())
    write('/404.html', re.sub(r'<a class="hw" [^>]*data-lang="ar">[^<]*</a>', '', _nf))   # no language switch: one bilingual site
    # sitemap
    urls = []
    for lang in ('en',):
        pre = L[lang]['pre']
        urls += [pre + '/', pre + '/space/'] + ([pre + '/library/', pre + '/tools/', pre + '/kit/', pre + '/research/'] + [pre + f"/notes/{p['slug']}/" for p in POSTS] if RESOURCES else [])
    write('/sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{SITE}{u}</loc></url>' for u in urls) + '</urlset>\n')
    write('/robots.txt', f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
    print('built', 2 * (6 + len(POSTS)) + 2 * len(POSTS) + 1, 'pages')

if __name__ == '__main__':
    main()
