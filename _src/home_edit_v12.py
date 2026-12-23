"""One-time edit (v12) of the hand-made English home, index.html:
film section with the gold play button, all-visible steps and services, Work slider,
word-by-word hero reveal, no View panel. Kept in the repo as a record of the change."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:80], s.count(a))
    s = s.replace(a, b)


def cut(a, b, new):
    """replace everything from marker a up to (not including) marker b"""
    global s
    i = s.index(a); j = s.index(b, i)
    s = s[:i] + new + s[j:]


ARW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'

# ---------- 0. no View panel ----------
rep('<script src="/assets/view.js?v=11" defer></script>\n', '')

# ---------- 1. hero: Order of Systems rises word by word, not letter by letter ----------
rep(".wm .tl b{display:inline-block;font-weight:inherit;opacity:var(--a,0);transform:translateY(calc(.45em*(1 - var(--a,0))));filter:blur(calc(6px*(1 - var(--a,0))))}",
    ".wm .tl b{display:inline-block;font-weight:inherit;opacity:var(--a,0);transform:translateY(calc(.6em*(1 - var(--a,0))));filter:blur(calc(2px*(1 - var(--a,0))))}\n"
    ".wm .tl{clip-path:inset(-.2em -.1em -.25em -.1em)}")
rep("  tchars.forEach(cs=>{const n=cs.length;cs.forEach((c,k)=>c.style.setProperty('--a',ez(clamp(X*n*1.15-k-.15))))})}",
    "  /* each word rises as one piece, words one after another, letters only a breath apart */\n"
    "  tchars.forEach((cs,w)=>cs.forEach((c,k)=>c.style.setProperty('--a',ez(clamp((X-.12-w*.16-k*.012)/.42)))))}")

# ---------- 2. the excuses become the film ----------
FILM_CSS = """<style>
/* film: a gold play button; the first time it is seen it opens and plays the 20-second film once */
.film{position:relative;z-index:1}
.film .fst{min-height:100svh;display:grid;align-content:center;justify-items:center;gap:clamp(18px,2.6vw,30px);padding:clamp(90px,11svh,120px) max(5vw,18px) clamp(56px,8svh,90px);max-width:1320px;margin:0 auto;text-align:center}
.film .kk{justify-content:center}
.film h2{font:500 clamp(26px,3.2vw,44px)/1.12 Unbounded,sans-serif;letter-spacing:-.02em;max-width:22ch}
.fbox{position:relative;width:min(100%,1120px,calc((100svh - 250px)*16/9));min-width:min(100%,520px);aspect-ratio:16/9;display:grid;place-items:center}
.fscr{position:absolute;inset:0;border-radius:clamp(16px,2.2vw,30px);overflow:hidden;background:#000;clip-path:circle(0% at 50% 50%);transition:clip-path 1s cubic-bezier(.72,0,.18,1),box-shadow 1s;box-shadow:0 30px 90px rgba(0,0,0,0)}
.fscr video{width:100%;height:100%;display:block;object-fit:cover}
.film.open .fscr{clip-path:circle(75% at 50% 50%);box-shadow:0 40px 120px rgba(0,0,0,.55)}
.fplay{position:relative;z-index:2;border:0;padding:0;background:none;cursor:pointer;width:clamp(104px,12vw,156px);aspect-ratio:1;border-radius:50%;-webkit-tap-highlight-color:transparent;transition:opacity .5s,transform .6s cubic-bezier(.2,.7,.2,1)}
.fplay .vp{position:absolute;inset:0;border-radius:50%;background:var(--gold);display:grid;place-items:center;box-shadow:0 24px 60px -18px rgba(226,168,17,.6);animation:vring 2.4s infinite;transition:transform .3s}
.fplay:hover .vp{transform:scale(1.05)}.fplay:active .vp{transform:scale(.95)}
.fplay svg{width:36%;height:36%;fill:var(--ink);margin-inline-start:7%}
[dir=rtl] .fplay svg{margin:0 7% 0 0}
@keyframes vring{0%{box-shadow:0 0 0 0 rgba(226,168,17,.5)}70%{box-shadow:0 0 0 28px rgba(226,168,17,0)}100%{box-shadow:0 0 0 0 rgba(226,168,17,0)}}
.film.open .fplay{opacity:0;transform:scale(.5);pointer-events:none}
.fcap{font:500 12px "Readex Pro",sans-serif;letter-spacing:.16em;text-transform:uppercase;color:var(--mut);transition:opacity .4s}
.film.open .fcap{opacity:0}
.fx{position:absolute;z-index:3;top:14px;inset-inline-end:14px;width:44px;height:44px;border-radius:50%;border:0;background:rgba(17,18,20,.6);color:#fff;font-size:22px;line-height:1;cursor:pointer;opacity:0;pointer-events:none;transition:opacity .4s .5s;backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px)}
.fsnd{position:absolute;z-index:3;left:50%;bottom:18px;transform:translateX(-50%);display:inline-flex;align-items:center;gap:8px;border:0;border-radius:99px;padding:11px 18px;background:rgba(255,255,255,.94);color:var(--ink);font:600 14px "Readex Pro",sans-serif;cursor:pointer;opacity:0;pointer-events:none;transition:opacity .4s .6s}
.fsnd svg{width:18px;height:18px}
.film.open .fx,.film.open.muted .fsnd{opacity:1;pointer-events:auto}
@media(max-width:700px){.fbox{aspect-ratio:16/10}.fx{top:8px;inset-inline-end:8px;width:38px;height:38px}.fsnd{bottom:10px;padding:9px 14px;font-size:13px}}
@media (prefers-reduced-motion:reduce){.fplay .vp{animation:none}.fscr{transition:none}}
</style>
"""
FILM_HTML = """<section class="film" id="film" data-tone="ink" data-f="1" data-name="Why OOS" aria-labelledby="filmT">
  <div class="fst">
    <p class="kk rv">Why OOS</p>
    <h2 id="filmT" class="rv">Why we started OOS, in 20 seconds<i class="d">.</i></h2>
    <div class="fbox rv">
      <div class="fscr"><video id="fv" playsinline preload="none" poster="/assets/film/oos-film-en.jpg?v=12" data-src="/assets/film/oos-film-en.mp4?v=12" aria-label="OOS film: why we started OOS"></video>
        <button class="fx" type="button" id="fx" aria-label="Close the film">×</button>
        <button class="fsnd" type="button" id="fsnd"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 5 6 9H3v6h3l5 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7M18.5 5.5a9 9 0 0 1 0 13"/></svg>Tap for sound</button></div>
      <button class="fplay" type="button" id="fplay" aria-label="Play the 20-second film"><span class="vp">""" + PLAY + """</span></button>
    </div>
    <p class="fcap rv" id="fcap">Play the film · 20 seconds</p>
  </div>
</section>
"""
cut('<style>\n.prob{height:auto}', '<style>\n.kk{', FILM_CSS + FILM_HTML + '\n\n\n')

# ---------- 3. who we are: the four steps, all visible ----------
cut('    <div class="meth rv" id="meth" aria-label="How we work">', '  </div>\n</section>',
"""    <ol class="steps rv" aria-label="How we work">
      <li style="--i:0"><span class="sn2">01</span><div><h3>Listen to the work<i class="d">.</i></h3><p>We watch how things really run before we suggest anything.</p></div></li>
      <li style="--i:1"><span class="sn2">02</span><div><h3>Find the one rule<i class="d">.</i></h3><p>Every good system has a rule people can repeat. We look for it first.</p></div></li>
      <li style="--i:2"><span class="sn2">03</span><div><h3>Build the smallest thing that holds<i class="d">.</i></h3><p>Simple tools you own. Nothing you have to rent.</p></div></li>
      <li style="--i:3"><span class="sn2">04</span><div><h3>Hand it over<i class="d">.</i></h3><p>Guides, training and a check-in, so it keeps running without us.</p></div></li>
    </ol>
""")
rep("@media(max-width:860px){.who{grid-template-columns:minmax(0,1fr)}.meth .bar span{display:none}}",
    """@media(max-width:860px){.who{grid-template-columns:minmax(0,1fr)}}
.steps{list-style:none;margin:0;padding:0;display:grid;border-top:1px solid rgba(var(--ln),.14)}
.steps li{display:grid;grid-template-columns:64px minmax(0,1fr);gap:18px;align-items:start;padding:22px 0;border-bottom:1px solid rgba(var(--ln),.14)}
.js .steps.rv li{opacity:0;transform:translateY(14px);transition:opacity .8s calc(var(--i)*.12s),transform .8s cubic-bezier(.2,.7,.2,1) calc(var(--i)*.12s)}
.js .steps.rv.in li{opacity:1;transform:none}
.steps .sn2{font:500 clamp(28px,2.6vw,38px)/1 Unbounded,sans-serif;color:var(--dot);letter-spacing:-.03em}
.steps h3{font:500 clamp(17px,1.5vw,21px)/1.3 Unbounded,sans-serif;letter-spacing:-.01em}
.steps p{color:var(--mut);margin-top:6px;font-size:15.5px;line-height:1.6;max-width:44ch}""")

# ---------- 4. what we do: four services, all visible ----------
SVC = [
 ("Risk Management", "When the same surprises keep coming back, or big decisions rest on gut feeling alone.",
  ["Where things can go wrong", "How likely each one is, and what it would cost", "Who keeps an eye on what, and how often"]),
 ("Operations &amp; Governance", "When everything waits for one person, and nobody is quite sure who decides what.",
  ["Roles, approvals and sign-offs", "Policies people can actually follow", "Reporting that shows what matters"]),
 ("Digital Enablement &amp; Transformation", "When the tools are already there, but the work still runs on paper, spreadsheets and chat threads.",
  ["Tools that fit how the business works", "Moving the work over, one step at a time", "Training, so people actually use them"]),
 ("Workflow &amp; Systems Setup", "When the same task is done a different way each time, and things get lost at handover.",
  ["How work flows today, end to end", "Clear steps and checklists", "Simple systems that keep it on track"]),
]
# keep the existing line drawings from the old tab script
m = re.search(r"const PLACES=\[\n(.*?)\]\];", s, re.S)
glyphs = [x.replace("\\'", "'") for x in re.findall(r"^ \[\"[^\"]+\",'(.*)'\]?,?$", m.group(1) + ']', re.M)]
assert len(glyphs) == 4, len(glyphs)
cards = ''
for i, ((h, lead, items), g) in enumerate(zip(SVC, glyphs)):
    cards += (f'<article class="sv" style="--i:{i}"><div class="svh"><span class="n">0{i + 1}</span><svg class="g" viewBox="0 0 200 120" aria-hidden="true">{g}</svg></div>'
              f'<h3>{h}<i class="d">.</i></h3><p class="k">Typical situation</p><p class="lead">{lead}</p>'
              f'<p class="k">What we look at</p><ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul></article>\n')
cut('  <div class="ofx rv">', '</section>', '  <div class="svs rv" id="svs">\n' + cards + '  </div>\n')
rep('<p class="mut">Diagnose · Govern · Systemise · Sustain</p', '<p class="mut">Diagnose · Govern · Systemise · Sustain</p', 1)
rep("@media(max-width:860px){.ofx{grid-template-columns:minmax(0,1fr)}.opan{padding:16px 0 8px}.otab{padding:20px 0}}",
    """.svs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(14px,1.6vw,22px)}
.sv{display:grid;align-content:start;gap:12px;padding:clamp(24px,2.8vw,40px);border-radius:28px;background:rgba(var(--ln),.045);border:1px solid rgba(var(--ln),.1);transition:border-color .4s,background-color .4s,transform .5s cubic-bezier(.2,.7,.2,1)}
.sv:hover{border-color:rgba(226,168,17,.45);background:rgba(var(--ln),.07);transform:translateY(-4px)}
.js .svs.rv .sv{opacity:0;transform:translateY(26px) scale(.985);transition:opacity .9s calc(var(--i)*.1s),transform .9s cubic-bezier(.2,.7,.2,1) calc(var(--i)*.1s),border-color .4s,background-color .4s}
.js .svs.rv.in .sv{opacity:1;transform:none}
.sv .svh{display:flex;justify-content:space-between;align-items:start;margin-bottom:6px}
.sv .n{font:500 12px Unbounded,sans-serif;letter-spacing:.1em;color:var(--dot)}
.sv svg.g{width:min(46%,170px);height:auto;aspect-ratio:5/3;overflow:visible}
.sv h3{font:500 clamp(21px,2vw,28px)/1.18 Unbounded,sans-serif;letter-spacing:-.02em}
.sv .k{font:600 10.5px "Readex Pro",sans-serif;letter-spacing:.16em;text-transform:uppercase;color:var(--mut);margin-top:8px}
.sv .lead{font-size:clamp(15.5px,1.2vw,17px);line-height:1.6;max-width:46ch}
.sv ul{list-style:none;margin:0;padding:0;display:grid;gap:9px}
.sv li{display:flex;gap:12px;align-items:baseline;font-size:15px}
.sv li::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--dot);flex:none;translate:0 -2px}
@media(max-width:860px){.svs{grid-template-columns:minmax(0,1fr)}}""")

# ---------- 5. work: one product at a time, fixed size, big side buttons ----------
old = s[s.index('<div class="rv"><div class="pjs">'):]
old = old[:old.index('</div></div>') + len('</div></div>')]
cards = re.findall(r'<a class="pj pj-(\w+)".*?</a>', old, re.S)
full = {k: v for k, v in zip(cards, re.findall(r'(<a class="pj pj-\w+".*?</a>)', old, re.S))}
EXTRA = {
 'rafiq': ['Free and private', 'English and Arabic', 'Works offline on any phone'],
 'osama': ['Arabic first, with English', 'Essays, books and lessons', 'Monthly newsletter'],
 'space': ['1 JOD = 1 star', 'Member view and staff desk', 'A guided tour shows how it works'],
 'trasana': ['Arabic and English', 'Made for phones first'],
}
order = ['rafiq', 'osama', 'space', 'trasana']
slides = ''
for i, k in enumerate(order):
    a = full[k]
    feats = '<ul class="pf">' + ''.join(f'<li>{x}</li>' for x in EXTRA[k]) + '</ul>'
    a = a.replace('<span class="pa">', feats + '<span class="pa">', 1)
    a = a.replace('<a class="pj ', f'<a data-i="{i}" class="pj ws ', 1)
    slides += a + '\n'
WORK = ('<div class="wsl rv" id="wsl" aria-roledescription="carousel" aria-label="Our work">\n'
        '  <button class="wnav prev" type="button" id="wPrev" aria-label="Previous project" disabled><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>\n'
        '  <div class="wvp"><div class="wtr" id="wtr">\n' + slides + '  </div></div>\n'
        '  <button class="wnav next" type="button" id="wNext" aria-label="Next project"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>\n'
        '  <div class="wft"><span class="wct" id="wct" aria-live="polite"><b>01</b> / 04</span><span class="wdots" id="wdots" aria-hidden="true"><i class="on"></i><i></i><i></i><i></i></span></div>\n'
        '</div>')
rep(old, WORK)
rep("@media(max-width:560px){.wgrid{grid-template-columns:1fr}.wt{min-height:0}}",
    """@media(max-width:560px){.wgrid{grid-template-columns:1fr}.wt{min-height:0}}
/* work slider: fixed size, one project at a time */
.wsl{position:relative;display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:clamp(14px,2vw,28px);margin-top:clamp(28px,3.6vw,48px)}
.wvp{overflow:hidden;border-radius:30px}
.wtr{display:flex;transition:transform .8s cubic-bezier(.65,0,.2,1);will-change:transform}
.wsl .pj.ws{flex:0 0 100%;display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);grid-template-rows:none;height:clamp(420px,40vw,520px);border-radius:30px;border:1px solid rgba(17,18,20,.1);box-shadow:none;transform:none}
.wsl .pj.ws:hover{transform:none;box-shadow:none}
.wsl .pj.ws .pv{aspect-ratio:auto;height:100%;border-bottom:0;border-inline-end:1px solid rgba(17,18,20,.08);gap:16px}
.wsl .pj.ws .pb{align-content:center;gap:12px;padding:clamp(26px,4vw,56px)}
.wsl .pj.ws .pn{font-size:clamp(26px,2.8vw,40px);letter-spacing:-.03em}\n.wsl .pj-osama.ws .pn{font-size:clamp(22px,2.2vw,32px)}
.wsl .pj.ws .pd{font-size:clamp(15.5px,1.3vw,18px);max-width:34ch}
.wsl .pj.ws .pt{font-size:11px}
.pf{list-style:none;margin:6px 0 0;padding:0;display:grid;gap:8px}
.pf li{display:flex;gap:10px;align-items:baseline;font-size:14.5px;color:#3a3d41}
.pf li::before{content:"";width:6px;height:6px;border-radius:50%;background:#E2A811;flex:none;translate:0 -2px}
.wsl .pj.ws .pa{font-size:15px;margin-top:14px;padding:12px 20px;border-radius:99px;background:#111214;color:#fff;justify-self:start;transition:background-color .3s}
.wsl .pj.ws:hover .pa{background:#1A7AA3}
.wsl .pj-space .lg.sp{font-size:clamp(64px,7vw,104px)}.wsl .pj-space .cap{font-size:11px}
.wsl .pj-rafiq .rmk{width:clamp(64px,6vw,84px);height:auto;border-radius:20px}.wsl .pj-rafiq .lg.rf{font-size:clamp(38px,4.2vw,56px)}
.wsl .pj-osama .lg.os{font-size:clamp(58px,6.4vw,92px)}.wsl .pj-osama .os-en{font-size:12px}
.wsl .tsl{width:clamp(150px,15vw,220px)}
.wnav{width:clamp(56px,5vw,72px);aspect-ratio:1;border-radius:50%;border:0;background:#111214;color:#fff;display:grid;place-items:center;cursor:pointer;transition:background-color .3s,opacity .4s,transform .25s,box-shadow .3s;box-shadow:0 12px 30px rgba(17,18,20,.18)}
.wnav svg{width:42%;height:42%}
.wnav:hover:not(:disabled){transform:scale(1.06)}
.wnav:active:not(:disabled){transform:scale(.94);background:#E2A811;color:#111214}
.wnav.lit{background:#E2A811;color:#111214;box-shadow:0 12px 34px rgba(226,168,17,.45)}
.wnav:disabled{opacity:.22;cursor:default;box-shadow:none}
[dir=rtl] .wnav svg{transform:scaleX(-1)}
.wft{grid-column:1/-1;display:flex;justify-content:center;align-items:center;gap:18px;font:500 13px Unbounded,sans-serif;color:var(--mut)}
.wct b{color:var(--fg);font-weight:500}
.wdots{display:flex;gap:6px}.wdots i{width:6px;height:6px;border-radius:99px;background:rgba(var(--ln),.22);transition:width .4s,background-color .4s}.wdots i.on{width:24px;background:var(--dot)}
@media(max-width:860px){
  .wsl{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
  .wvp{grid-column:1/-1;grid-row:1}
  .wsl .pj.ws{grid-template-columns:minmax(0,1fr);grid-template-rows:44% 56%;height:clamp(560px,150vw,640px)}
  .wsl .pj.ws .pv{border-inline-end:0;border-bottom:1px solid rgba(17,18,20,.08)}
  .wsl .pj.ws .pb{align-content:start;padding:22px}
  .wnav.prev{grid-row:2;justify-self:end}.wnav.next{grid-row:2;justify-self:start}
  .wft{grid-row:3}
}
@media (prefers-reduced-motion:reduce){.wtr{transition:none}}""")

# ---------- 6. scripts: drop the old tab, step and excuse scenes; add the film and the slider ----------
cut("/* ---------- content (data-driven) ---------- */", "/* ---------- library carousel", "")
cut("/* ---------- Arabic excuses: scroll drives them, last one stays ---------- */", "/* ---------- scroll-linked scenes ---------- */", "")
rep("const prob=$('#problem'),pls=$$('#problem .ph');\n", "")
rep("if(RM){$('#hero').classList.add('freeze');sayAt(9e9)}", "if(RM){$('#hero').classList.add('freeze')}")
cut("/* ---------- problem: plays each time it comes into view ---------- */", "sizeTails();D.fonts", """/* ---------- film: opens and plays by itself once per visitor; after that, the gold button plays it ---------- */
{const film=$('#film'),v=$('#fv'),FK='oos_film_seen';let auto=false;
 const load=()=>{if(!v.src)v.src=v.dataset.src};
 const open=(withSound)=>{load();film.classList.add('open');v.muted=!withSound;film.classList.toggle('muted',v.muted);v.currentTime=0;const p=v.play();if(p&&p.catch)p.catch(()=>{v.muted=true;film.classList.add('muted');v.play().catch(()=>close())})};
 const close=()=>{v.pause();film.classList.remove('open','muted');auto=false;$('#fcap').textContent=$('#fcap').dataset.again||'Watch again · 20 seconds'};
 $('#fplay').onclick=()=>{auto=false;open(true)};
 $('#fx').onclick=close;
 $('#fsnd').onclick=()=>{v.muted=false;film.classList.remove('muted')};
 v.addEventListener('click',()=>{if(v.muted){v.muted=false;film.classList.remove('muted')}else if(v.paused)v.play();else v.pause()});
 v.addEventListener('ended',close);
 addEventListener('keydown',e=>{if(e.key==='Escape'&&film.classList.contains('open'))close()});
 let seen=false;try{seen=!!localStorage.getItem(FK)}catch(e){}
 new IntersectionObserver(es=>es.forEach(e=>{
   if(e.isIntersecting&&e.intersectionRatio>=.6&&!seen&&!RM){seen=true;try{localStorage.setItem(FK,'1')}catch(_){}auto=true;open(false)}
   else if(!e.isIntersecting&&film.classList.contains('open'))close()}),{threshold:[0,.6]}).observe($('.fbox'))}

/* ---------- work: one project at a time; the left button lights up once there is something to go back to ---------- */
{const tr=$('#wtr'),cards=[...tr.children],prev=$('#wPrev'),next=$('#wNext'),ct=$('#wct b'),dots=[...$('#wdots').children],rtl=root.dir==='rtl';let i=0;
 const go=n=>{i=Math.max(0,Math.min(cards.length-1,n));tr.style.transform=`translateX(${(rtl?1:-1)*i*100}%)`;
   prev.disabled=i===0;next.disabled=i===cards.length-1;prev.classList.toggle('lit',i>0);ct.textContent=two(i+1);
   dots.forEach((d,k)=>d.classList.toggle('on',k===i));cards.forEach((c,k)=>{c.inert=k!==i;c.setAttribute('aria-hidden',k!==i)})};
 prev.onclick=()=>go(i-1);next.onclick=()=>go(i+1);
 $('#wsl').addEventListener('keydown',e=>{if(e.key==='ArrowRight'){e.preventDefault();go(i+(rtl?-1:1))}if(e.key==='ArrowLeft'){e.preventDefault();go(i+(rtl?1:-1))}});
 let x0=null;tr.addEventListener('touchstart',e=>{x0=e.touches[0].clientX},{passive:true});
 tr.addEventListener('touchend',e=>{if(x0==null)return;const dx=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(dx)>50)go(i+((dx<0)!==rtl?1:-1))},{passive:true});
 go(0)}
""")
# ---------- 7. small copy fix: the reply promise matches the footer ----------
rep("We'll reply within one working day, Sunday to Thursday.", "We'll reply within two working days.")
open(p, 'w', encoding='utf-8').write(s)
print('ok', len(s))
