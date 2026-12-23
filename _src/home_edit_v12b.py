"""One-time edit (v12b) of index.html: the hero no longer grows letters out of OOS.
OOS. fades and softens away while "Order of Systems." rises in as three whole words, each from behind a mask."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:80], s.count(a))
    s = s.replace(a, b)


# markup: a second, finished wordmark that the words rise into
rep('<i aria-hidden="true">.</i></h1></div>',
    '<i aria-hidden="true">.</i></h1>'
    '<p class="wm2" aria-hidden="true"><span class="w"><b>Order</b></span><span class="w"><b>of</b></span><span class="w"><b>Systems<i>.</i></b></span></p></div>')
# styles
rep(".wm i{font-style:normal;color:var(--gold)}",
    """.wm i{font-style:normal;color:var(--gold)}
/* OOS. stays OOS.: no letters grow out of it. It fades and softens as the full name rises in. */
.wm .tl,.wm .mo .L{display:none}.wm .mo .U{opacity:1;transform:none}
.wm{opacity:calc(1 - var(--k,0));filter:blur(calc(14px*var(--k,0)));transform:translateY(calc(-19svh*var(--c,0))) scale(calc(1 + .18*var(--k,0)))!important}
.wm2{position:absolute;left:50%;top:50%;margin:0;display:flex;align-items:baseline;white-space:nowrap;font:700 clamp(56px,17vw,176px)/1 Unbounded,sans-serif;letter-spacing:-.01em;color:var(--soft);transform:translate(-50%,-50%) translateY(calc(-19svh*var(--c,0))) scale(var(--fit,.4));pointer-events:none}
.wm2 .w{display:inline-block;overflow:hidden;padding:.06em .02em .16em;margin:-.06em 0 -.16em}
.wm2 .w+.w{margin-inline-start:.3em}
.wm2 .w b{display:inline-block;font-weight:inherit;transform:translateY(calc(115%*(1 - var(--a,0))));opacity:calc(.2 + .8*var(--a,0))}
.wm2 i{font-style:normal;color:var(--gold)}""")
# the fit is measured on the finished name
rep("function sizeTails(){const wm=$('.wm');wm.classList.add('measure');tls.forEach(t=>t.style.setProperty('--mw',Math.ceil(t.scrollWidth+4)+'px'));",
    "function sizeTails(){const wm=$('.wm');")
rep("  const full=wm.scrollWidth;wm.classList.remove('measure');hstg.style.setProperty('--fit',",
    "  const full=$('.wm2').scrollWidth;hstg.style.setProperty('--fit',")
# the motion
rep("  tchars.forEach((cs,w)=>cs.forEach((c,k)=>c.style.setProperty('--a',ez(clamp((X-.12-w*.16-k*.012)/.42)))))}",
    "  hstg.style.setProperty('--k',ez(clamp(X/.38)));\n"
    "  w2s.forEach((w,i)=>w.style.setProperty('--a',ez(clamp((X-.22-i*.15)/.45))))}")
rep("const tchars=tls.map(t=>[...t.querySelectorAll('b')]);", "const w2s=$$('.wm2 .w');")
open(p, 'w', encoding='utf-8').write(s)
print('ok')
