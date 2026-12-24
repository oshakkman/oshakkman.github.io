"""One-time edit (v13) of the hand-made English home, index.html. Kept as a record of the change.
- Menu: a staggered full-height menu (ink and gold layers slide in, then the soft panel; items rise one by one)
- Our story: the gold play button opens the film full screen (wide film on computers, tall film on phones)
- About: who we are, and how we work as a four-step walk-through that ends at the contact form
- Capabilities: three offerings in the look of the social campaign
- Portfolio: an arc gallery, three projects in view (one on phones), logo, name and slogan on each card
- Slogan: engineering change. on its own (no 'Digital clarity')"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a))
    s = s.replace(a, b)


def cut(a, b, new, keep_b=True):
    global s
    i = s.index(a); j = s.index(b, i)
    s = s[:i] + new + (s[j:] if keep_b else s[j + len(b):])


PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'
CHEV_L = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHEV_R = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SND = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 5 6 9H3v6h3l5 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M18.5 5.5a9 9 0 0 1 0 13"/></svg>'

# ================= 1. header and staggered menu =================
rep('''    <nav class="mid" aria-label="Sections">
            <a class="lk" href="#what">What we do</a>
      <a class="lk" href="#work">Work</a>
    </nav>
''', '')
rep('''<button class="mb" id="mb" type="button" aria-expanded="false" aria-controls="mm" aria-label="Open menu"><i></i><i></i></button></div>''',
    '''<button class="smt" id="smt" type="button" aria-expanded="false" aria-controls="sm" aria-label="Open menu"><span class="smt-t" aria-hidden="true"><span class="smt-i"><span>Menu</span><span>Close</span></span></span><span class="smt-x" aria-hidden="true"><i></i><i></i></span></button></div>''')
cut('  <nav class="mm" id="mm"', '  <div class="prog" id="prog"></div>', '')
MENU = '''<div class="sm" id="sm" inert>
  <div class="sm-dim" id="smDim"></div><div class="sm-l l1"></div><div class="sm-l l2"></div>
  <aside class="sm-p" aria-label="Menu">
    <nav aria-label="Menu"><ol class="sm-list">
      <li style="--i:0"><a href="#hero"><span class="sm-n">01</span><span class="sm-w"><span class="sm-lb">Definition</span></span></a></li>
      <li style="--i:1"><a href="#story"><span class="sm-n">02</span><span class="sm-w"><span class="sm-lb">Our story</span></span></a></li>
      <li style="--i:2"><a href="#about"><span class="sm-n">03</span><span class="sm-w"><span class="sm-lb">About</span></span></a><span class="sm-sub"><a href="#about">Who we are</a><a href="#how">How we work</a></span></li>
      <li style="--i:3"><a href="#capabilities"><span class="sm-n">04</span><span class="sm-w"><span class="sm-lb">Capabilities</span></span></a></li>
      <li style="--i:4"><a href="#portfolio"><span class="sm-n">05</span><span class="sm-w"><span class="sm-lb">Portfolio</span></span></a></li>
      <li style="--i:5"><a href="#start"><span class="sm-n">06</span><span class="sm-w"><span class="sm-lb">Let's talk</span></span></a></li>
    </ol></nav>
    <div class="sm-ft"><p class="sm-h">Elsewhere</p><p class="sm-soc" id="smSoc"><a href="/ar/" lang="ar" hreflang="ar">العربية</a></p><p class="sm-slg">engineering change<i>.</i></p></div>
  </aside>
</div>
'''
rep('<div class="prog" id="prog"></div>\n</header>\n', '<div class="prog" id="prog"></div>\n</header>\n' + MENU)

MENU_CSS = '''<style>
/* ---------- staggered menu: ink and gold layers slide in, then the panel; items rise one by one ---------- */
.top{z-index:40}
.top .bar{grid-template-columns:1fr auto!important}
.smt{display:inline-flex;align-items:center;gap:12px;min-height:44px;padding:0 6px 0 14px;border:0;border-radius:99px;background:transparent;color:var(--fg);font:600 13px "Readex Pro",sans-serif;letter-spacing:.14em;text-transform:uppercase;cursor:pointer;transition:color .4s .15s}
.smt-t{position:relative;height:1.3em;overflow:hidden;min-width:4.6em;text-align:start}
.smt-i{display:flex;flex-direction:column;transition:transform .5s cubic-bezier(.16,1,.3,1)}.smt-i span{height:1.3em;line-height:1.3em}
.smt-x{position:relative;width:16px;height:16px}
.smt-x i{position:absolute;left:0;top:50%;width:16px;height:2px;margin-top:-1px;border-radius:2px;background:currentColor;transition:transform .5s cubic-bezier(.16,1,.3,1)}
.smt-x i:last-child{transform:rotate(90deg)}
html.sm-on .smt{color:#111214}
html.sm-on .smt-i{transform:translateY(-50%)}
html.sm-on .smt-x i:first-child{transform:rotate(45deg)}html.sm-on .smt-x i:last-child{transform:rotate(-45deg)}
html.sm-on .top{background:transparent!important;box-shadow:none!important;backdrop-filter:none!important;-webkit-backdrop-filter:none!important}
html.sm-on .top .prog{opacity:0}
.sm{position:fixed;inset:0;z-index:35;pointer-events:none}
html.sm-on .sm{pointer-events:auto}
.sm-dim{position:absolute;inset:0;background:rgba(17,18,20,.42);opacity:0;transition:opacity .5s}
html.sm-on .sm-dim{opacity:1}
.sm-l,.sm-p{position:absolute;top:0;bottom:0;right:0;width:min(560px,100vw);transform:translateX(102%);transition:transform .38s cubic-bezier(.55,0,.75,0)}
[dir=rtl] .sm-l,[dir=rtl] .sm-p{right:auto;left:0;transform:translateX(-102%)}
.sm-l.l1{background:#111214;transition-delay:.1s}.sm-l.l2{background:#E2A811;transition-delay:.05s}
.sm-p{background:#F4F2ED;color:#111214;display:flex;flex-direction:column;padding:clamp(104px,14vh,140px) clamp(28px,4.4vw,64px) clamp(28px,4vh,44px);overflow-y:auto;transition-delay:0s}
html.sm-on .sm-l,html.sm-on .sm-p{transform:none;transition:transform .62s cubic-bezier(.16,1,.3,1)}
html.sm-on .sm-l.l1{transition-delay:0s}html.sm-on .sm-l.l2{transition-delay:.07s}html.sm-on .sm-p{transition-delay:.15s}
.sm-list{list-style:none;margin:0;padding:0;display:grid;gap:clamp(6px,1.4vh,14px)}
.sm-list>li>a{display:flex;align-items:baseline;gap:16px;text-decoration:none;color:#111214}
.sm-n{font:600 12px "Readex Pro",sans-serif;opacity:.45;translate:0 -.6em;min-width:1.7em}
.sm-w{display:block;overflow:hidden;padding-bottom:.08em}
.sm-lb{display:inline-block;font:800 clamp(30px,4.6vh,50px)/1.02 Unbounded,sans-serif;letter-spacing:-.03em;transform:translateY(140%) rotate(9deg);transform-origin:0 100%;transition:transform .3s ease-in,color .25s}
html.sm-on .sm-lb{transform:none;transition:transform 1s cubic-bezier(.16,1,.3,1) calc(.32s + var(--i)*.07s),color .25s}
.sm-list>li>a:hover .sm-lb,.sm-list>li>a:focus-visible .sm-lb{color:#1A7AA3}
.sm-sub{display:flex;flex-wrap:wrap;gap:6px 18px;margin:8px 0 4px calc(1.7em + 16px);opacity:0;transition:opacity .3s}
[dir=rtl] .sm-sub{margin:8px calc(1.7em + 16px) 4px 0}
html.sm-on .sm-sub{opacity:1;transition:opacity .6s .7s}
.sm-sub a{font:500 15px "Readex Pro",sans-serif;color:#4f5357;text-decoration:none;border-bottom:1px solid rgba(17,18,20,.2);padding-bottom:2px}
.sm-sub a:hover{color:#111214;border-color:#E2A811}
.sm-ft{margin-top:auto;padding-top:28px;display:grid;gap:10px;opacity:0;transform:translateY(16px);transition:opacity .3s,transform .3s}
html.sm-on .sm-ft{opacity:1;transform:none;transition:opacity .6s .6s,transform .6s cubic-bezier(.16,1,.3,1) .6s}
.sm-h{font:600 11px "Readex Pro",sans-serif;letter-spacing:.18em;text-transform:uppercase;opacity:.45}
.sm-soc{display:flex;flex-wrap:wrap;gap:6px 20px}.sm-soc a{color:#111214;font-weight:500;text-decoration:none}.sm-soc a:hover{color:#1A7AA3}
.sm-slg{font:700 15px Unbounded,sans-serif;letter-spacing:-.01em}.sm-slg i{color:#E2A811;font-style:normal}
@media(max-width:600px){html.sm-on .lw{display:none!important}html.sm-on .lb{display:block!important}html.sm-on .top .btn,html.sm-on .top .hw{visibility:hidden}}
@media(max-width:760px){.smt{padding-inline-start:8px}.smt-t{display:none}}
@media (prefers-reduced-motion:reduce){.sm *,.sm-l,.sm-p{transition:none!important}}
</style>
'''
rep('<header class="top clear" id="top">', MENU_CSS + '<header class="top clear" id="top">')
rep("@media(max-width:760px){.top .rt .btn{display:none}.mb{display:grid}}", "@media(max-width:760px){.top .rt .btn{display:none}}")

# ================= 2. hero: the slogan stands alone =================
rep('<p class="meta tr1"><span style="text-transform:none;letter-spacing:.04em">engineering change</span> · Digital Clarity</p>',
    '<p class="meta tr1"><span style="text-transform:none;letter-spacing:.04em">engineering change.</span></p>')
rep('<p class="slg"><b>engineering change<i>.</i></b><span>Digital clarity, by design.</span></p>', '<p class="slg"><b>engineering change<i>.</i></b></p>')
rep('<a class="ghost2" href="#work">See our work', '<a class="ghost2" href="#portfolio">See our work')

# ================= 3. our story: the play button; the film opens full screen =================
cut('<section class="film" id="film"', '</section>', '''<section class="film" id="story" data-tone="ink" data-f="1" data-name="Our story" aria-labelledby="filmT">
  <div class="fst">
    <p class="kk rv">Our story</p>
    <h2 id="filmT" class="rv">Why we started OOS, in 25 seconds<i class="d">.</i></h2>
    <button class="fplay rv" type="button" id="fplay" aria-label="Play the 25-second film, full screen"><span class="vp">''' + PLAY + '''</span></button>
    <p class="fcap rv" id="fcap" data-again="Watch again · 25 seconds">Play the film · 25 seconds</p>
  </div>
''')
FILM_CSS = '''
/* full-screen film: opens as a circle from the play button and covers the whole screen */
.fo{position:fixed;inset:0;z-index:100;background:#000;visibility:hidden;clip-path:circle(0px at var(--ox,50%) var(--oy,50%));transition:clip-path .85s cubic-bezier(.7,0,.2,1),visibility 0s .85s}
.fo.on{visibility:visible;clip-path:circle(150vmax at var(--ox,50%) var(--oy,50%));transition:clip-path .85s cubic-bezier(.7,0,.2,1),visibility 0s}
.fo video{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:#000}
.fo.cover video{object-fit:cover}
.fo .fx{position:absolute;z-index:2;top:max(16px,env(safe-area-inset-top));inset-inline-end:max(16px,env(safe-area-inset-right));width:48px;height:48px;border-radius:50%;border:0;background:rgba(17,18,20,.55);color:#fff;font-size:24px;line-height:1;cursor:pointer;backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);opacity:0;transition:opacity .4s .6s}
.fo .fsnd{position:absolute;z-index:2;left:50%;bottom:max(26px,calc(env(safe-area-inset-bottom) + 14px));transform:translateX(-50%);display:inline-flex;align-items:center;gap:8px;border:0;border-radius:99px;padding:12px 20px;background:#fff;color:#111214;font:600 14px "Readex Pro",sans-serif;cursor:pointer;opacity:0;pointer-events:none;transition:opacity .4s .7s;box-shadow:0 10px 30px rgba(0,0,0,.3)}
.fo .fsnd svg{width:18px;height:18px}
.fo.on .fx{opacity:1}.fo.on.muted .fsnd{opacity:1;pointer-events:auto}
.fo .fbar{position:absolute;z-index:2;left:0;right:0;bottom:0;height:3px;background:rgba(255,255,255,.15)}.fo .fbar i{display:block;height:100%;width:0;background:#E2A811}
html.fo-on{overflow:hidden}
@media (prefers-reduced-motion:reduce){.fo,.fo.on{transition:none}}
'''
s = s.replace('@media (prefers-reduced-motion:reduce){.fplay .vp{animation:none}.fscr{transition:none}}',
              '@media (prefers-reduced-motion:reduce){.fplay .vp{animation:none}}' + FILM_CSS, 1)
assert FILM_CSS in s
OVERLAY = '''<div class="fo" id="fo" role="dialog" aria-modal="true" aria-label="OOS film: why we started OOS">
  <video id="fv" playsinline preload="none" data-wide="/assets/film/oos-film-en.mp4?v=13" data-tall="/assets/film/oos-film-en-tall.mp4?v=13" poster="/assets/film/oos-film-en.jpg?v=13"></video>
  <button class="fx" type="button" id="fx" aria-label="Close the film">×</button>
  <button class="fsnd" type="button" id="fsnd">''' + SND + '''Tap for sound</button>
  <div class="fbar" aria-hidden="true"><i id="fbar"></i></div>
</div>
'''

# ================= 4. about: who we are + how we work (four-step walk-through) =================
STEPS = [("Listen to the work", "We watch how things really run before we suggest anything. No forms to fill, no long workshops."),
         ("Find the one rule", "Every good system has a rule people can repeat. We look for it first, then build around it."),
         ("Build the smallest thing that holds", "Simple tools you own, in the apps you already use. Nothing you have to rent."),
         ("Hand it over", "Guides, training and a check-in, so it keeps running without us. Ready to start? Tell us where it gets messy.")]
ind = ''
for i in range(4):
    ind += (f'<button class="si{" on" if i == 0 else ""}" type="button" data-s="{i}" aria-label="Step {i + 1}" aria-current="{"step" if i == 0 else "false"}"><span>{i + 1}</span>{CHECK}</button>'
            + ('<i class="sc" aria-hidden="true"><b></b></i>' if i < 3 else ''))
panes = ''.join(f'<div class="ss" data-s="{i}"{"" if i == 0 else " hidden"}><p class="ss-k">Step {i + 1} of 4</p><h3>{h}<i class="d">.</i></h3><p>{t}</p></div>' for i, (h, t) in enumerate(STEPS))
cut('<section class="band" id="who"', '</section>', '''<section class="band" id="about" data-tone="soft" data-f="2" data-name="About" aria-labelledby="whoT">
  <div class="who">
    <div class="rv"><p class="kk">About · Who we are</p>
      <h2 id="whoT">A systems studio in Amman<i class="d">.</i></h2>
      <p class="lede">We bring order to the work behind a business: how decisions get made, how tasks move, how risk is handled, and which tools hold it all together. Then we hand it over, so it runs without us.</p>
      <ul class="facts"><li>English and Arabic</li><li>Built to be owned, not rented</li><li>Real projects, running today</li></ul></div>
    <div class="stp rv" id="how" aria-labelledby="howT">
      <p class="stp-k" id="howT">How we work</p>
      <div class="stp-ind">''' + ind + '''</div>
      <div class="stp-view" id="stpView" aria-live="polite">''' + panes + '''</div>
      <div class="stp-ft"><button class="stp-back" type="button" id="stpBack" hidden>Back</button><button class="stp-next" type="button" id="stpNext" data-next="Continue" data-done="Let's talk">Continue</button></div>
    </div>
  </div>
''')
STEP_CSS = '''<style>
/* ---------- how we work: a four-step walk-through; the last step leads to the form ---------- */
.stp{background:#fff;border-radius:32px;border:1px solid rgba(17,18,20,.08);box-shadow:0 40px 100px -30px rgba(17,18,20,.18);padding:clamp(24px,3vw,36px);display:grid;gap:18px;color:#111214}
.stp-k{font:600 11px "Readex Pro",sans-serif;letter-spacing:.18em;text-transform:uppercase;color:#5d6166;display:flex;align-items:center;gap:10px}
.stp-k::before{content:"";width:10px;height:10px;background:#E2A811}
.stp-ind{display:flex;align-items:center}
.si{position:relative;flex:none;width:42px;height:42px;border-radius:50%;border:2px solid rgba(17,18,20,.14);background:#F4F2ED;color:#5d6166;font:600 14px Unbounded,sans-serif;display:grid;place-items:center;cursor:pointer;transition:background-color .35s,border-color .35s,color .35s,transform .25s}
.si:hover{transform:scale(1.06)}
.si svg{position:absolute;width:20px;height:20px;opacity:0;transform:scale(.6);transition:opacity .3s,transform .3s}
.si.on{background:#fff;border-color:#111214;color:#111214;box-shadow:0 0 0 6px rgba(226,168,17,.28)}
.si.done{background:#111214;border-color:#111214;color:#E2A811}.si.done span{opacity:0}.si.done svg{opacity:1;transform:none}
.sc{position:relative;flex:1;height:2px;margin:0 10px;border-radius:2px;background:rgba(17,18,20,.12);overflow:hidden}
.sc b{position:absolute;inset:0;background:#111214;transform:scaleX(0);transform-origin:left;transition:transform .5s cubic-bezier(.33,1,.68,1)}
[dir=rtl] .sc b{transform-origin:right}
.sc.done b{transform:scaleX(1)}
.stp-view{position:relative;overflow:hidden;transition:height .45s cubic-bezier(.2,.8,.2,1)}
.ss{padding:6px 2px 2px}
.ss.in{animation:ssIn .45s cubic-bezier(.2,.8,.2,1) both}.ss.in.back{animation-name:ssBack}
@keyframes ssIn{from{opacity:0;transform:translateX(24px)}to{opacity:1;transform:none}}
@keyframes ssBack{from{opacity:0;transform:translateX(-24px)}to{opacity:1;transform:none}}
[dir=rtl] .ss.in{animation-name:ssBack}[dir=rtl] .ss.in.back{animation-name:ssIn}
.ss-k{font:600 12px "Readex Pro",sans-serif;color:#5d6166;margin-bottom:8px}
.ss h3{font:800 clamp(22px,2.2vw,30px)/1.15 Unbounded,sans-serif;letter-spacing:-.02em;margin-bottom:10px}
.ss p:last-child{color:#4f5357;font-size:16px;line-height:1.65;max-width:46ch}
.stp-ft{display:flex;justify-content:flex-end;align-items:center;gap:12px;padding-top:6px}
.stp-back{margin-inline-end:auto;border:0;background:none;color:#5d6166;font:500 15px "Readex Pro",sans-serif;padding:10px 4px;cursor:pointer}.stp-back:hover{color:#111214}
.stp-next{min-height:46px;padding:0 26px;border:0;border-radius:99px;background:#111214;color:#fff;font:600 15px "Readex Pro",sans-serif;cursor:pointer;transition:background-color .25s,transform .2s}
.stp-next:hover{background:#1A7AA3}.stp-next:active{transform:scale(.96)}
.stp-next.last{background:#E2A811;color:#111214}.stp-next.last:hover{background:#111214;color:#fff}
@media (prefers-reduced-motion:reduce){.ss.in{animation:none}.stp-view{transition:none}}
</style>
'''
rep('<section class="band" id="about"', STEP_CSS + '<section class="band" id="about"')

# ================= 5. capabilities: three offerings, in the look of the social campaign =================
m = re.search(r'<article class="sv" style="--i:0">.*?<svg class="g" viewBox="0 0 200 120" aria-hidden="true">(.*?)</svg>', s, re.S)
g_risk = m.group(1)
g_dig = re.search(r'<article class="sv" style="--i:2">.*?<svg class="g" viewBox="0 0 200 120" aria-hidden="true">(.*?)</svg>', s, re.S).group(1)
g_wf = re.search(r'<article class="sv" style="--i:3">.*?<svg class="g" viewBox="0 0 200 120" aria-hidden="true">(.*?)</svg>', s, re.S).group(1)
CAPS = [("Risk management &amp; operational excellence", "Know what could cost you money, time or trust before it happens, and run the day without firefighting. We turn worries into a short list with owners, and daily work into steps anyone can follow.", g_risk),
        ("Digital clarity: enablement &amp; transformation", "The right tools, and the habits to actually use them. We pick what fits how you already work, move it over one step at a time, and train the team until it sticks.", g_dig),
        ("Workflow, governance &amp; systems setup", "A clear path from request to done, and a clear answer to who decides what. We map how work really flows, set the roles and sign-offs, and build simple systems that keep it on track.", g_wf)]
cards = ''.join(f'''<article class="cp" style="--i:{i}"><div class="cp-top"><span class="cp-n">0{i + 1}</span><svg class="g" viewBox="0 0 200 120" aria-hidden="true">{g}</svg></div><h3>{h}<i class="d">.</i></h3><p>{t}</p></article>
''' for i, (h, t, g) in enumerate(CAPS))
cut('<section class="band env" id="what"', '</section>', '''<section class="band cap" id="capabilities" data-tone="gold" data-f="4" data-name="Capabilities" aria-labelledby="capT">
  <div class="cap-hd rv"><p class="kk">Capabilities</p><h2 id="capT">Three ways we bring order<i class="d">.</i></h2>
    <p class="cap-lede">The thinking banks and big firms pay for, made simple enough for a small business to own.</p>
    <span class="stamp" lang="ar" dir="rtl" aria-hidden="true">شو منعمل<small dir="ltr">WHAT WE DO</small></span></div>
  <div class="cap-g rv">
''' + cards + '''  </div>
''')
CAP_CSS = '''<style>
/* ---------- capabilities: flat gold field, heavy type, soft cards with an offset ink shadow (as in the social posts) ---------- */
.cap{position:relative}
.cap-hd{position:relative;max-width:1240px;margin:0 auto clamp(30px,4vw,52px);padding-inline-end:clamp(0px,14vw,210px)}
.cap h2{font:800 clamp(34px,5vw,72px)/1.02 Unbounded,sans-serif;letter-spacing:-.035em;max-width:13ch}
.cap-lede{margin-top:16px;font-size:clamp(16px,1.35vw,19px);line-height:1.55;max-width:44ch;color:#3b3218}
.stamp{position:absolute;inset-inline-end:0;top:8px;display:grid;justify-items:center;gap:2px;padding:10px 16px 8px;border:3px solid #111214;outline:1px solid #111214;outline-offset:-8px;font:800 clamp(22px,2.2vw,32px)/1.1 Alexandria,sans-serif;color:#111214;rotate:-5deg}
.stamp small{font:600 9px "Readex Pro",sans-serif;letter-spacing:.2em}
.cap-g{max-width:1240px;margin:0 auto;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(16px,1.8vw,26px)}
.cp{background:#F4F2ED;color:#111214;padding:clamp(24px,2.4vw,34px);display:grid;align-content:start;gap:14px;box-shadow:8px 8px 0 #111214;transition:transform .35s cubic-bezier(.2,.8,.2,1),box-shadow .35s cubic-bezier(.2,.8,.2,1)}
.cp:hover{transform:translate(-4px,-4px);box-shadow:12px 12px 0 #111214}
.js .cap-g.rv .cp{opacity:0;transform:translateY(30px)}
.js .cap-g.rv.in .cp{opacity:1;transform:none;transition:opacity .8s calc(var(--i)*.12s),transform .8s cubic-bezier(.2,.8,.2,1) calc(var(--i)*.12s),box-shadow .35s}
.js .cap-g.rv.in .cp:hover{transform:translate(-4px,-4px)}
.cp-top{display:flex;justify-content:space-between;align-items:flex-start;min-height:84px}
.cp-n{font:800 clamp(40px,4vw,56px)/1 Unbounded,sans-serif;color:#E2A811;letter-spacing:-.04em}
.cp svg.g{width:min(52%,150px);height:auto;aspect-ratio:5/3;overflow:visible;--ln:17,18,20;--dot:#E2A811;--bg:#F4F2ED}
.cp .g .mv,.cp .g .sc{animation-play-state:running}
.cp h3{font:800 clamp(19px,1.6vw,23px)/1.18 Unbounded,sans-serif;letter-spacing:-.02em}
.cp h3 .d{color:#E2A811}
.cp p{font-size:15.5px;line-height:1.62;color:#3a3d41}
@media(max-width:900px){.cap-g{grid-template-columns:minmax(0,1fr)}.cap-hd{padding-inline-end:0}.stamp{position:relative;inset:auto;justify-self:start;margin-top:20px;display:inline-grid}}
</style>
'''
rep('<section class="band cap" id="capabilities"', CAP_CSS + '<section class="band cap" id="capabilities"')

# ================= 6. portfolio: arc gallery, logo + name + slogan =================
old = s[s.index('<section class="band work" id="work"'):]
old = old[:old.index('</section>') + len('</section>')]
pv = {k: v for k, v in re.findall(r'<a class="pj ws pj-(\w+)".*?(<span class="pv" dir="ltr">.*?</span></span>|<span class="pv" dir="ltr"><svg class="tsl".*?</svg></span>)', old, re.S)}
assert len(pv) == 4, list(pv)
PROJ = [('rafiq', 'https://oshakkman.github.io/Rafiq/guide/', 'RAFIQ', 'Plan the month. Know what you can spend today.', 'See the app'),
        ('osama', 'https://osamashakman.net', 'osamashakman.net', 'A quiet digital library, made for reading.', 'Visit the site'),
        ('space', '/space/', 'SPACE', 'Stars for regulars, run from the counter.', 'Take the guided tour'),
        ('trasana', 'https://trasana.netlify.app', 'tra.sana', 'Breath, practice and writing, in two languages.', 'Visit the site')]
cards = ''
for i, (k, url, nm, sl, act) in enumerate(PROJ):
    ext = '' if url.startswith('/') else ' target="_blank" rel="noopener"'
    cards += (f'<a class="ac pj-{k}" data-i="{i}" href="{url}"{ext} aria-label="{nm}: {act}"><span class="ac-lg">{pv[k]}</span>'
              f'<b class="ac-nm" dir="ltr" lang="en">{nm}</b><span class="ac-sl">{sl}</span><span class="ac-go">{act} <span aria-hidden="true">↗</span></span></a>\n')
rep(old, '''<section class="band pfo" id="portfolio" data-tone="white" data-f="3" data-name="Portfolio" aria-labelledby="pfT">
  <div class="pfo-hd rv"><p class="kk">Portfolio</p><h2 id="pfT">Built by OOS, running today<i class="d">.</i></h2></div>
  <div class="arc rv" id="arc" aria-roledescription="carousel" aria-label="Portfolio">
    <button class="wnav prev" type="button" id="aPrev" aria-label="Previous project" disabled>''' + CHEV_L + '''</button>
    <div class="arc-vp" id="arcVp"><div class="arc-tr" id="arcTr">
''' + cards + '''    </div></div>
    <button class="wnav next" type="button" id="aNext" aria-label="Next project">''' + CHEV_R + '''</button>
    <div class="wft"><span class="wct" id="act" aria-live="polite"><b>01</b> / 04</span><span class="wdots" id="adots" aria-hidden="true"><i class="on"></i><i></i><i></i><i></i></span></div>
  </div>
</section>''')
ARC_CSS = '''<style>
/* ---------- portfolio: cards ride an arc; three in view on computers, one on phones; the logo tilts in 3D ---------- */
.pfo-hd{max-width:1240px;margin:0 auto}
.pfo h2{font:800 clamp(30px,4vw,56px)/1.04 Unbounded,sans-serif;letter-spacing:-.03em}
.arc{position:relative;max-width:1320px;margin:clamp(24px,3vw,40px) auto 0;display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:clamp(10px,1.6vw,22px)}
.arc-vp{position:relative;height:var(--ah,470px);overflow:hidden;touch-action:pan-y;cursor:grab;-webkit-mask:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent);mask:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}
.arc-vp.drag{cursor:grabbing}
.arc-tr{position:absolute;inset:0}
.ac{position:absolute;left:50%;top:18px;width:var(--cw,300px);margin-left:calc(var(--cw,300px)/-2);display:grid;justify-items:center;text-align:center;gap:10px;padding:18px 18px 22px;border-radius:28px;background:#fff;border:1px solid rgba(17,18,20,.08);color:#111214;text-decoration:none;box-shadow:0 30px 60px -30px rgba(17,18,20,.3);transform-origin:50% 120%;will-change:transform;transition:box-shadow .3s,border-color .3s}
.ac.anim{transition:transform .7s cubic-bezier(.2,.8,.2,1),opacity .7s,box-shadow .3s}
.ac:hover{border-color:rgba(17,18,20,.2);box-shadow:0 40px 70px -30px rgba(17,18,20,.38)}
.ac:focus-visible{outline:3px solid #1A7AA3;outline-offset:4px}
.ac-lg{display:block;width:100%;perspective:700px}
.ac .pv{aspect-ratio:1/1!important;min-height:0!important;border:0!important;border-radius:20px;padding:0!important;transform:rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg));transition:transform .5s cubic-bezier(.2,.8,.2,1);box-shadow:inset 0 0 0 1px rgba(17,18,20,.05)}
.ac:hover .pv{transition:transform .12s linear}
.ac .pv>*{filter:drop-shadow(0 calc(10px + var(--lift,0px)) 14px rgba(17,18,20,.18));transform:translateZ(40px)}
.ac.pj-rafiq .pv{flex-direction:column!important;gap:14px!important}
.ac .rmk{width:clamp(64px,7vw,88px)!important;height:auto!important;border-radius:22px!important}
.ac .lg.rf{font-size:clamp(28px,2.6vw,36px)!important}.ac .lg.os{font-size:clamp(40px,4vw,56px)!important}
.ac .lg.sp{font-size:clamp(52px,5vw,72px)!important}.ac .tsl{width:clamp(110px,11vw,150px)!important}
.ac .os-en{font-size:10px!important;letter-spacing:.22em!important}.ac .cap{font-size:9.5px!important;letter-spacing:.32em!important}
.ac-nm{font:800 clamp(18px,1.5vw,21px)/1.2 Unbounded,sans-serif;letter-spacing:-.02em;margin-top:6px}
.ac-sl{font-size:14.5px;line-height:1.5;color:#5d6166;max-width:26ch;min-height:3em}
.ac-go{font:600 13.5px "Readex Pro",sans-serif;color:#1A7AA3;opacity:0;transform:translateY(6px);transition:opacity .3s,transform .3s}
.ac.cur .ac-go,.ac:hover .ac-go,.ac:focus-visible .ac-go{opacity:1;transform:none}
.arc .wnav{width:clamp(56px,5vw,72px)}
.arc .wft{grid-column:1/-1}
@media(max-width:760px){
  .arc{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
  .arc-vp{grid-column:1/-1;grid-row:1}
  .arc .wnav.prev{grid-row:2;justify-self:end}.arc .wnav.next{grid-row:2;justify-self:start}.arc .wft{grid-row:3}
}
@media (prefers-reduced-motion:reduce){.ac.anim,.ac .pv{transition:none}}
</style>
'''
rep('<section class="band pfo" id="portfolio"', ARC_CSS + '<section class="band pfo" id="portfolio"')

# footer links follow the new names
rep('<a href="#what">What we do</a><a href="#work">Work</a>', '<a href="#capabilities">Capabilities</a><a href="#portfolio">Portfolio</a>')

# ================= 7. scripts =================
cut("/* ---------- nav menus ---------- */", "if(RM){$('#hero').classList.add('freeze')}", """/* ---------- staggered menu ---------- */
const smt=$('#smt'),sm=$('#sm');let smOpen=false;
{const C=window.OOS_CONFIG||{},soc=$('#smSoc');[['Instagram',C.INSTAGRAM],['LinkedIn',C.LINKEDIN],['WhatsApp',C.WHATSAPP_CHANNEL]].forEach(([n,u])=>{if(u){const a=mk('a','',n);a.href=u;a.target='_blank';a.rel='noopener';soc.append(a)}})}
const setM=o=>{smOpen=o;root.classList.toggle('sm-on',o);sm.inert=!o;smt.setAttribute('aria-expanded',o);smt.setAttribute('aria-label',o?smt.dataset.close||'Close menu':smt.dataset.open||'Open menu');if(o)setTimeout(()=>sm.querySelector('.sm-list a')?.focus({preventScroll:true}),420);onScroll()};
smt.onclick=()=>setM(!smOpen);$('#smDim').onclick=()=>setM(false);
sm.addEventListener('click',e=>{if(e.target.closest('a'))setM(false)});
addEventListener('keydown',e=>{if(e.key==='Escape'&&smOpen){setM(false);smt.focus()}});
""")
rep("topEl.classList.toggle('clear',scrollY<heroS.offsetHeight-H*.5&&$('#mm').hidden);", "topEl.classList.toggle('clear',scrollY<heroS.offsetHeight-H*.5&&!smOpen);")
cut("/* ---------- film: opens and plays by itself once per visitor;", "sizeTails();D.fonts", """/* ---------- film: full screen; opens by itself once per visitor, then the gold button plays it ---------- */
{const fo=$('#fo'),v=$('#fv'),btn=$('#fplay'),bar=$('#fbar'),FK='oos_film_seen';let tall=null,fs=false;
 const pick=()=>{const t=innerHeight>innerWidth*1.05;if(t!==tall){tall=t;const at=v.currentTime||0;v.src=t?v.dataset.tall:v.dataset.wide;v.poster=v.src.replace(/\\.mp4.*/,'.jpg')+'?v=13';if(at)v.currentTime=at}
   const va=tall?9/16:16/9,r=(innerWidth/innerHeight)/va;fo.classList.toggle('cover',r>.9&&r<1.12)};
 const origin=()=>{const b=btn.getBoundingClientRect();fo.style.setProperty('--ox',(b.left+b.width/2)+'px');fo.style.setProperty('--oy',(b.top+b.height/2)+'px')};
 const open=(gesture)=>{pick();origin();fo.classList.add('on');root.classList.add('fo-on');v.muted=!gesture;fo.classList.toggle('muted',v.muted);v.currentTime=0;
   if(gesture&&fo.requestFullscreen&&matchMedia('(pointer:fine)').matches){fo.requestFullscreen().then(()=>fs=true).catch(()=>{})}
   const p=v.play();if(p&&p.catch)p.catch(()=>{v.muted=true;fo.classList.add('muted');v.play().catch(()=>{})});setTimeout(()=>$('#fx').focus({preventScroll:true}),500)};
 const close=()=>{v.pause();origin();fo.classList.remove('on','muted');root.classList.remove('fo-on');if(fs&&D.fullscreenElement){D.exitFullscreen().catch(()=>{})}fs=false;
   const c=$('#fcap');c.textContent=c.dataset.again;btn.focus({preventScroll:true})};
 btn.onclick=()=>open(true);$('#fx').onclick=close;
 $('#fsnd').onclick=()=>{v.muted=false;fo.classList.remove('muted')};
 v.addEventListener('click',()=>{if(v.muted){v.muted=false;fo.classList.remove('muted')}else if(v.paused)v.play();else v.pause()});
 v.addEventListener('timeupdate',()=>{bar.style.width=(v.duration?v.currentTime/v.duration*100:0)+'%'});
 v.addEventListener('ended',close);
 D.addEventListener('fullscreenchange',()=>{if(!D.fullscreenElement&&fs){fs=false;if(fo.classList.contains('on'))close()}});
 addEventListener('resize',()=>{if(fo.classList.contains('on'))pick()});
 addEventListener('keydown',e=>{if(e.key==='Escape'&&fo.classList.contains('on'))close()});
 let seen=false;try{seen=!!localStorage.getItem(FK)}catch(e){}
 const fio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting&&e.intersectionRatio>=.9&&!seen&&!RM&&!smOpen){seen=true;try{localStorage.setItem(FK,'1')}catch(_){}fio.disconnect();setTimeout(()=>open(false),350)}}),{threshold:[.9]});
 fio.observe(btn)}

/* ---------- how we work: four steps, Back and Continue; the last step leads to the form ---------- */
{const view=$('#stpView'),panes=$$('#stpView .ss'),dots=$$('.si'),cons=$$('.sc'),back=$('#stpBack'),next=$('#stpNext');let i=0;
 const fit=()=>{view.style.height=panes[i].offsetHeight+'px'};
 const go=(n,dir)=>{if(n===i)return;panes[i].hidden=true;i=n;const p=panes[i];p.hidden=false;p.classList.remove('in','back');void p.offsetWidth;p.classList.add('in');if(dir<0)p.classList.add('back');
   dots.forEach((d,k)=>{d.classList.toggle('on',k===i);d.classList.toggle('done',k<i);d.setAttribute('aria-current',k===i?'step':'false')});cons.forEach((c,k)=>c.classList.toggle('done',k<i));
   back.hidden=i===0;const last=i===panes.length-1;next.textContent=last?next.dataset.done:next.dataset.next;next.classList.toggle('last',last);fit()};
 next.onclick=()=>{if(i<panes.length-1)go(i+1,1);else $('#start').scrollIntoView({behavior:RM?'auto':'smooth'})};
 back.onclick=()=>go(i-1,-1);dots.forEach((d,k)=>d.onclick=()=>go(k,k>i?1:-1));
 fit();addEventListener('resize',fit);D.fonts?.ready.then(fit)}

/* ---------- portfolio: an arc of cards; three in view on computers, one on phones ---------- */
{const vp=$('#arcVp'),cards=$$('#arcTr .ac'),prev=$('#aPrev'),next=$('#aNext'),ct=$('#act b'),dots=$$('#adots i'),rtl=root.dir==='rtl',n=cards.length;
 let wide=true,c=1,pos=1,cw=300,gap=24;
 const lim=()=>wide?[1,n-2]:[0,n-1];
 function size(){wide=vp.clientWidth>=700;gap=wide?26:16;cw=wide?Math.min(320,(vp.clientWidth-gap*2)/3*.94):Math.min(320,vp.clientWidth*.74);
   vp.style.setProperty('--cw',cw+'px');const h=Math.max(...cards.map(k=>k.offsetHeight));vp.style.setProperty('--ah',(h+60)+'px');const[a,b]=lim();c=Math.max(a,Math.min(b,c));pos=c;place()}
 function place(){cards.forEach((k,j)=>{const o=(j-pos)*(rtl?-1:1),ab=Math.abs(o);
   const x=o*(cw+gap),y=ab*ab*(wide?18:26),r=o*(wide?3.2:5),sc=1-Math.min(ab,2)*.045;
   k.style.transform=`translateX(${x}px) translateY(${y}px) rotate(${r}deg) scale(${sc})`;
   const vis=wide?ab<1.6:ab<1.4;k.style.opacity=vis?(wide?1:(ab<.5?1:.55)):0;k.style.zIndex=10-Math.round(ab*2);
   k.inert=!vis;k.classList.toggle('cur',Math.round(pos)===j)})}
 function go(t,anim=true){const[a,b]=lim();c=Math.max(a,Math.min(b,t));pos=c;cards.forEach(k=>k.classList.toggle('anim',anim));place();
   prev.disabled=c===a;next.disabled=c===b;prev.classList.toggle('lit',c>a);
   const first=wide?c-1:c;ct.textContent=two(first+1);dots.forEach((d,k)=>d.classList.toggle('on',wide?Math.abs(k-c)<=1:k===c))}
 prev.onclick=()=>go(c-1);next.onclick=()=>go(c+1);
 $('#arc').addEventListener('keydown',e=>{if(e.key==='ArrowRight'){e.preventDefault();go(c+(rtl?-1:1))}if(e.key==='ArrowLeft'){e.preventDefault();go(c+(rtl?1:-1))}});
 let x0=null,p0=0,moved=false;
 vp.addEventListener('pointerdown',e=>{x0=e.clientX;p0=pos;moved=false;cards.forEach(k=>k.classList.remove('anim'))});
 addEventListener('pointermove',e=>{if(x0==null)return;const dx=e.clientX-x0;if(Math.abs(dx)>6){moved=true;vp.classList.add('drag')}if(!moved)return;const[a,b]=lim();pos=Math.max(a-.3,Math.min(b+.3,p0-dx/(cw+gap)*(rtl?-1:1)));place()});
 addEventListener('pointerup',()=>{if(x0==null)return;x0=null;vp.classList.remove('drag');if(moved)go(Math.round(pos));});
 vp.addEventListener('click',e=>{if(moved){e.preventDefault();e.stopPropagation();moved=false}},true);
 vp.addEventListener('dragstart',e=>e.preventDefault());
 if(FINE&&!RM)cards.forEach(k=>{const pv=k.querySelector('.pv');k.addEventListener('pointermove',e=>{const r=pv.getBoundingClientRect(),dx=(e.clientX-r.left)/r.width-.5,dy=(e.clientY-r.top)/r.height-.5;pv.style.setProperty('--ry',(dx*22).toFixed(1)+'deg');pv.style.setProperty('--rx',(-dy*22).toFixed(1)+'deg');pv.style.setProperty('--lift','8px')});
   k.addEventListener('pointerleave',()=>{pv.style.setProperty('--ry','0deg');pv.style.setProperty('--rx','0deg');pv.style.setProperty('--lift','0px')})});
 size();go(lim()[0],false);addEventListener('resize',()=>{size();go(c,false)});D.fonts?.ready.then(()=>{size();go(c,false)})}
""")
# the overlay sits at the end of the body, above everything
k = s.index('<script>\n{\nconst D=document')
s = s[:k] + OVERLAY + s[k:]
open(p, 'w', encoding='utf-8').write(s)
print('ok', len(s))

# Follow-up fixes applied straight to index.html after the first run (recorded here):
# - the tra.sana logo match ran past its svg; the card now ends right after the logo
# - section class .cap renamed .caps and .stamp renamed .cstamp (both clashed with existing styles)
# - card class .cur renamed .now (clashed with the section counter); the stamp gets explicit left/right
# - the film's close button gets pointer-events:auto (an older .fx rule switched them off)
# - v14: the original 20-second film is back (the v2 film replaced it without being asked); phones get the same wide film; full-screen opening kept
