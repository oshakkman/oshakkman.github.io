"""Builds the Arabic home (ar/index.html) from the English home (index.html), so both always share one design.
Every English line is swapped for its Arabic (spoken Jordanian, plural, gender-neutral). If a line in index.html
changes and is no longer found here, the build stops and names it, so nothing is left in English by accident.
Run on its own:  python3 _src/home_ar.py      (build.py also runs it)"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

HEAD = [
 ('<html lang="en">', '<html lang="ar" dir="rtl">'),
 ('<title>OOS — Order of Systems</title>', '<title>OOS — ترتيب الأنظمة</title>'),
 ('content="OOS, Order of Systems: an Amman-based practice for risk management, operations and governance, digital enablement, and workflow and systems setup. engineering change."',
  'content="OOS، ترتيب الأنظمة: استوديو بعمّان لإدارة المخاطر، العمليات والحوكمة، التمكين الرقمي، وإعداد سير العمل والأنظمة. engineering change."'),
 ('<meta property="og:title" content="OOS — Order of Systems">', '<meta property="og:title" content="OOS — ترتيب الأنظمة">'),
 ('<meta property="og:description" content="Structure brought to scattered work. engineering change.">', '<meta property="og:description" content="ترتيب للشغل المبعثر. engineering change.">'),
 ('<link rel="canonical" href="https://oshakkman.github.io/">', '<link rel="canonical" href="https://oshakkman.github.io/ar/">'),
]

# (English, Arabic). Order matters: longer or more specific lines first.
BODY = [
 # header and staggered menu
 ('<a class="sk" href="#start">Skip to the contact form</a>', '<a class="sk" href="#start">انتقلوا لنموذج التواصل</a>'),
 ('aria-label="OOS, Order of Systems, back to top"', 'aria-label="OOS، ترتيب الأنظمة، لفوق"'),
 ('<span>Order of Systems</span>', '<span>ترتيب الأنظمة</span>'),
 ('<a class="hw" href="/ar/" lang="ar" hreflang="ar">العربية</a>', '<a class="hw" href="/" lang="en" hreflang="en">English</a>'),
 ('<a href="/ar/" lang="ar" hreflang="ar">العربية</a>', '<a href="/" lang="en" hreflang="en">English</a>'),
 (">Let's talk</a>", '>خلّينا نحكي</a>'),
 ('>Let’s talk</a>', '>خلّينا نحكي</a>'),
 ('<span>Menu</span><span>Close</span>', '<span>القائمة</span><span>سكّروا</span>'),
 ('aria-label="Open menu"', 'aria-label="افتحوا القائمة"'),
 ("smt.dataset.close||'Close menu':smt.dataset.open||'Open menu'", "'سكّروا القائمة':'افتحوا القائمة'"),
 ('aria-label="Menu"', 'aria-label="القائمة"'),
 ('<span class="sm-lb">Definition</span>', '<span class="sm-lb">التعريف</span>'),
 ('<span class="sm-lb">Our story</span>', '<span class="sm-lb">قصّتنا</span>'),
 ('<span class="sm-lb">About</span>', '<span class="sm-lb">عنّا</span>'),
 ('<span class="sm-lb">Capabilities</span>', '<span class="sm-lb">قدراتنا</span>'),
 ('<span class="sm-lb">Portfolio</span>', '<span class="sm-lb">أعمالنا</span>'),
 ("<span class=\"sm-lb\">Let's talk</span>", '<span class="sm-lb">خلّينا نحكي</span>'),
 ('<a href="#about">Who we are</a><a href="#how">How we work</a>', '<a href="#about">مين إحنا</a><a href="#how">كيف منشتغل</a>'),
 ('<p class="sm-h">Elsewhere</p>', '<p class="sm-h">كمان</p>'),
 # section names (side guide)
 ('data-name="Order of Systems"', 'data-name="ترتيب الأنظمة"'),
 ('data-name="Our story"', 'data-name="قصّتنا"'),
 ('data-name="About"', 'data-name="عنّا"'),
 ('data-name="Capabilities"', 'data-name="قدراتنا"'),
 ('data-name="Portfolio"', 'data-name="أعمالنا"'),
 ('data-name="Let\'s talk"', 'data-name="خلّينا نحكي"'),
 # hero
 ('aria-label="OOS: Order of Systems"', 'aria-label="OOS: ترتيب الأنظمة"'),
 ('<p class="meta tl1">Amman · Jordan</p>', '<p class="meta tl1">عمّان · الأردن</p>'),
 ('<del class="was">noun<', '<del class="was">اسم<'),
 ('<ins class="now2">verb</ins>', '<ins class="now2">فعل</ins>'),
 ('>Structure brought to scattered work.<', '>ترتيب للشغل المبعثر.<'),
 ('>The right foundations, in the right sequence.<', '>الأساس الصح، بالترتيب الصح.<'),
 ('>Every part connected, with engineering precision.<', '>وكل جزء مربوط بالثاني، بدقة هندسية.<'),
 ('See our work <svg', 'شوفوا شغلنا <svg'),
 # our story (full-screen film)
 ('<p class="kk rv">Our story</p>', '<p class="kk rv">قصّتنا</p>'),
 ('>Why we started OOS, in 25 seconds<', '>ليش بلّشنا <span class="lat">OOS</span>، بخمسة وعشرين ثانية<'),
 ('/assets/film/oos-film-en', '/assets/film/oos-film-ar', 3),
 ('aria-label="OOS film: why we started OOS"', 'aria-label="فيلم OOS: ليش بلّشنا"'),
 ('aria-label="Close the film"', 'aria-label="سكّروا الفيلم"'),
 ('</svg>Tap for sound</button>', '</svg>اضغطوا للصوت</button>'),
 ('aria-label="Play the 25-second film, full screen"', 'aria-label="شغّلوا الفيلم على كامل الشاشة، 25 ثانية"'),
 ('>Play the film · 25 seconds<', '>شغّلوا الفيلم · 25 ثانية<'),
 ('data-again="Watch again · 25 seconds"', 'data-again="شوفوه كمان مرة · 25 ثانية"'),
 # about: who we are + how we work
 ('<p class="kk">About · Who we are</p>', '<p class="kk">عنّا · مين إحنا</p>'),
 ('>A systems studio in Amman<', '>استوديو أنظمة بعمّان<'),
 ('We bring order to the work behind a business: how decisions get made, how tasks move, how risk is handled, and which tools hold it all together. Then we hand it over, so it runs without us.',
  'بنرتّب الشغل اللي ورا أي بزنس: كيف بتنأخذ القرارات، كيف بتمشي المهام، كيف بنتعامل مع المخاطر، وأي أدوات بتربط كل هالإشي ببعض. وبعدين بنسلّمكم إياه، عشان يمشي من دوننا.'),
 ('<li>English and Arabic</li>', '<li>عربي وإنجليزي</li>'),
 ('<li>Built to be owned, not rented</li>', '<li>إلكم، مش بالإيجار</li>'),
 ('<li>Real projects, running today</li>', '<li>مشاريع حقيقية، شغّالة اليوم</li>'),
 ('id="howT">How we work</p>', 'id="howT">كيف منشتغل</p>'),
 ('aria-label="Step 1"', 'aria-label="خطوة 1"'), ('aria-label="Step 2"', 'aria-label="خطوة 2"'),
 ('aria-label="Step 3"', 'aria-label="خطوة 3"'), ('aria-label="Step 4"', 'aria-label="خطوة 4"'),
 ('>Step 1 of 4<', '>خطوة 1 من 4<'), ('>Step 2 of 4<', '>خطوة 2 من 4<'), ('>Step 3 of 4<', '>خطوة 3 من 4<'), ('>Step 4 of 4<', '>خطوة 4 من 4<'),
 ('>Listen to the work<', '>بنسمع للشغل<'),
 ('>We watch how things really run before we suggest anything. No forms to fill, no long workshops.<', '>بنشوف كيف الأمور ماشية فعلاً قبل ما نقترح أي إشي. بدون نماذج تعبّوها، وبدون ورشات طويلة.<'),
 ('>Find the one rule<', '>بنلاقي القاعدة<'),
 ('>Every good system has a rule people can repeat. We look for it first, then build around it.<', '>كل نظام منيح إله قاعدة الناس بتحفظها. بندوّر عليها أول، وبعدين منبني حواليها.<'),
 ('>Build the smallest thing that holds<', '>بنبني أصغر إشي بيصمد<'),
 ('>Simple tools you own, in the apps you already use. Nothing you have to rent.<', '>أدوات بسيطة إلكم، بالتطبيقات اللي أصلاً بتستعملوها. ولا إشي بالإيجار.<'),
 ('>Hand it over<', '>بنسلّمكم إياه<'),
 ('>Guides, training and a check-in, so it keeps running without us. Ready to start? Tell us where it gets messy.<', '>أدلّة وتدريب ومتابعة، عشان يضل ماشي من دوننا. جاهزين؟ احكولنا وين الشغل بيتلخبط.<'),
 ('id="stpBack" hidden>Back</button>', 'id="stpBack" hidden>رجوع</button>'),
 ('data-next="Continue" data-done="Let\'s talk">Continue</button>', 'data-next="كمّلوا" data-done="خلّينا نحكي">كمّلوا</button>'),
 # capabilities
 ('<p class="kk">Capabilities</p>', '<p class="kk">قدراتنا</p>'),
 ('>Three ways we bring order<', '>ثلاث طرق منرتّب فيها الشغل<'),
 ('>The thinking banks and big firms pay for, made simple enough for a small business to own.<', '>التفكير اللي البنوك والشركات الكبيرة بتدفع عليه، بشكل بسيط بيقدر أي بزنس صغير يملكه.<'),
 ('>Risk management &amp; operational excellence<', '>إدارة المخاطر والتميّز التشغيلي<'),
 ('>Know what could cost you money, time or trust before it happens, and run the day without firefighting. We turn worries into a short list with owners, and daily work into steps anyone can follow.<',
  '>اعرفوا شو ممكن يكلّفكم مصاري أو وقت أو ثقة قبل ما يصير، ومشّوا يومكم بدون إطفاء حرايق. منحوّل القلق لقائمة قصيرة إلها أصحاب، والشغل اليومي لخطوات أي حدا بيقدر يمشي عليها.<'),
 ('>Digital clarity: enablement &amp; transformation<', '>وضوح رقمي: تمكين وتحوّل<'),
 ('>The right tools, and the habits to actually use them. We pick what fits how you already work, move it over one step at a time, and train the team until it sticks.<',
  '>الأدوات الصح، والعادات اللي بتخلّيكم فعلاً تستعملوها. منختار اللي بيناسب طريقة شغلكم، منقل الشغل خطوة بخطوة، ومندرّب الفريق لحد ما تثبت.<'),
 ('>Workflow, governance &amp; systems setup<', '>سير العمل والحوكمة وإعداد الأنظمة<'),
 ('>A clear path from request to done, and a clear answer to who decides what. We map how work really flows, set the roles and sign-offs, and build simple systems that keep it on track.<',
  '>طريق واضح من الطلب لحد ما يخلص، وجواب واضح مين بيقرّر شو. منرسم كيف الشغل ماشي فعلاً، منحدّد الأدوار والموافقات، ومنبني أنظمة بسيطة بتخلّيه ماشي صح.<'),
 # portfolio
 ('<p class="kk">Portfolio</p>', '<p class="kk">أعمالنا</p>'),
 ('>Built by OOS, running today<', '>من شغل <span class="lat">OOS</span>، وشغّال اليوم<'),
 ('aria-roledescription="carousel" aria-label="Portfolio"', 'aria-roledescription="عرض" aria-label="أعمالنا"'),
 ('aria-label="Previous project"', 'aria-label="المشروع اللي قبل"'),
 ('aria-label="Next project"', 'aria-label="المشروع اللي بعد"'),
 ('href="https://oshakkman.github.io/Rafiq/guide/"', 'href="https://oshakkman.github.io/Rafiq/guide/ar.html"'),
 ('aria-label="RAFIQ: See the app"', 'aria-label="RAFIQ: شوفوا التطبيق"'),
 ('>Plan the month. Know what you can spend today.<', '>خطّطوا الشهر، واعرفوا قديش بتقدروا تصرفوا اليوم.<'),
 ('See the app <span', 'شوفوا التطبيق <span'),
 ('aria-label="osamashakman.net: Visit the site"', 'aria-label="osamashakman.net: زوروا الموقع"'),
 ('>A quiet digital library, made for reading.<', '>مكتبة رقمية هادية، معمولة للقراءة.<'),
 ('Visit the site <span', 'زوروا الموقع <span', 2),
 ('href="/space/"', 'href="/ar/space/"'),
 ('aria-label="SPACE: Take the guided tour"', 'aria-label="SPACE: خذوا الجولة"'),
 ('>Stars for regulars, run from the counter.<', '>نجوم للزباين الدايمين، من الكاونتر.<'),
 ('Take the guided tour <span', 'خذوا الجولة <span'),
 ('aria-label="tra.sana: Visit the site"', 'aria-label="tra.sana: زوروا الموقع"'),
 ('>Breath, practice and writing, in two languages.<', '>تنفّس وتمرين وكتابة، بلغتين.<'),
 ('<a href="#capabilities">Capabilities</a><a href="#portfolio">Portfolio</a>', '<a href="#capabilities">قدراتنا</a><a href="#portfolio">أعمالنا</a>'),
 # let's talk
 ('<small>minutes</small>', '<small>دقيقة</small>'),
 ("<h2>Let's talk<", '<h2>خلّينا نحكي<'),
 ('>Tell us where it gets messy.<', '>احكولنا وين الشغل بيتلخبط.<'),
 ('<label for="fn">Name</label>', '<label for="fn">الاسم</label>'),
 ('<label for="fe">Email</label>', '<label for="fe">الإيميل</label>'),
 ('<label for="fc">Company <span class="opt">(optional)</span></label>', '<label for="fc">الشركة <span class="opt">(اختياري)</span></label>'),
 ('<label for="fm">Message</label>', '<label for="fm">الرسالة</label>'),
 ('>A few lines is enough.<', '>كم سطر بكفّوا.<'),
 ('type="submit">Send</button>', 'type="submit">ابعتوا</button>'),
 ('>We reply within two working days.<', '>منرد عليكم خلال يومين عمل.<'),
 ("'Please add your name.'", "'ضيفوا اسمكم لو سمحتوا.'"),
 ("'That email looks incomplete. Try name@company.com.'", "'الإيميل مش كامل. جرّبوا name@company.com.'"),
 ("'Please add your email so we can reply.'", "'ضيفوا إيميلكم عشان نرد عليكم.'"),
 ("'A little more, please: at least 10 characters.'", "'كمان شوي لو سمحتوا: 10 أحرف على الأقل.'"),
 ("'Tell us briefly what needs to improve.'", "'احكولنا باختصار شو بدّه تحسين.'"),
 ("`Please fix ${bad.length} fields above.`:'Please fix the field above.'", "`صلّحوا ${bad.length} خانات فوق لو سمحتوا.`:'صلّحوا الخانة اللي فوق لو سمحتوا.'"),
 ("btn.textContent='Sending…'", "btn.textContent='عم نبعت…'"),
 ("st.textContent='Sending your message…'", "st.textContent='عم نبعت رسالتكم…'"),
 ("btn.textContent='Try again'", "btn.textContent='جرّبوا كمان مرة'"),
 ("\"Sending isn't switched on yet. Your message is kept on this device. Please try again soon.\"", "'الإرسال مش شغّال لهلأ. رسالتكم محفوظة على جهازكم. جرّبوا بعد شوي.'"),
 ("_subject:'New message from the OOS website'", "_subject:'رسالة جديدة من موقع OOS (عربي)'"),
 ("\"That didn't send. Your message is still here. Please try again.\"", "'ما انبعتت. رسالتكم لسّا هون. جرّبوا كمان مرة.'"),
 ("mk('h3','','Received')", "mk('h3','','وصلت')"),
 ("mk('button','btn ghost','Send another')", "mk('button','btn ghost','ابعتوا وحدة كمان')"),
 ("btn.textContent='Send'", "btn.textContent='ابعتوا'"),
 ("`Thanks, ${name}. We'll reply within two working days.`", "`شكراً ${name}. منرد عليكم خلال يومين عمل.`"),
 # footer
 ('<p class="ft-name">Order of Systems<i>.</i></p>', '<p class="ft-name">ترتيب الأنظمة<i>.</i></p>'),
 ('<p class="ft-h">Explore</p>', '<p class="ft-h">تصفّحوا</p>'),
 ('aria-label="Explore"', 'aria-label="تصفّحوا"'),
 ('<p class="ft-h">Studio</p>', '<p class="ft-h">الاستوديو</p>'),
 ('<span>Amman, Jordan</span>', '<span>عمّان، الأردن</span>'),
 ('class="ft-cta">Let’s talk <span aria-hidden="true">→</span>', 'class="ft-cta">خلّينا نحكي <span aria-hidden="true">←</span>'),
 ('Every message is read by a person. Reply within two working days.', 'كل رسالة بيقراها إنسان. منرد خلال يومين عمل.'),
 ('OOS · Amman, Jordan', 'OOS · عمّان، الأردن'),
 ('No cookies. We only count visits, never who you are.', 'بدون كوكيز. منعدّ الزيارات بس، مش مين انتو.'),
 ('Back to top', 'لفوق'),
]

# Arabic type: brand Arabic faces for headings and labels; no letter-spacing on Arabic; the name stays in English
RTL_CSS = """<style>
html[dir=rtl] body{font-family:"Readex Pro",Alexandria,sans-serif}
html[dir=rtl] :is(h2,h3,.kk,.k,.fcap,.pt,.ft-h,.ft-name,.film h2,.sv h3,.steps h3,.lead,.big small,label,.btn,.hw,.lk,.ghost2,.aft .slg span,.meta,.sm-lb,.sm-h,.smt,.stp-k,.ss-k,.ac-go,.stp-next,.stp-back){font-family:Alexandria,"Readex Pro",sans-serif!important;letter-spacing:0!important;text-transform:none!important}
html[dir=rtl] :is(h2,.film h2){font-weight:800!important;line-height:1.25!important}
html[dir=rtl] .sm-lb{font-weight:800!important;line-height:1.3!important}
html[dir=rtl] :is(.sv h3,.steps h3,.cp h3,.ss h3){font-weight:700!important;line-height:1.4!important}
html[dir=rtl] .wm,html[dir=rtl] .wm2,html[dir=rtl] .pv,html[dir=rtl] .wct{direction:ltr}
html[dir=rtl] .dict{text-align:right}
html[dir=rtl] .lat{font-family:Unbounded,sans-serif;font-weight:500;letter-spacing:-.01em}
html[dir=rtl] .slg b,html[dir=rtl] .ft-slg,html[dir=rtl] .ft-name+p{unicode-bidi:isolate}
html[dir=rtl] .slg b{direction:ltr;display:inline-block}
html[dir=rtl] .sm-slg{direction:ltr;text-align:right}
html[dir=rtl] :is(.ghost2,.btn,.pa,.ft-cta) svg{transform:scaleX(-1)}
html[dir=rtl] .kk::before{order:0}
html[dir=rtl] .sm-lb{transform-origin:100% 100%}
html[dir=rtl] .sm-n,html[dir=rtl] .cp-n{font-family:Unbounded,sans-serif}
</style>
"""


def build():
    src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    i = src.index('<body')
    head, body = src[:i], src[i:]
    for a, b in HEAD:
        assert head.count(a) == 1, 'head: ' + a[:70]
        head = head.replace(a, b)
    for row in BODY:
        a, b = row[0], row[1]
        n = row[2] if len(row) > 2 else None
        c = body.count(a)
        assert c and (n is None or c == n), f'not found ({c}): {a[:80]}'
        body = body.replace(a, b)
    head = head.replace('</head>', RTL_CSS + '</head>', 1)
    out = head + body
    os.makedirs(os.path.join(ROOT, 'ar'), exist_ok=True)
    open(os.path.join(ROOT, 'ar', 'index.html'), 'w', encoding='utf-8').write(out)
    return out


if __name__ == '__main__':
    o = build()
    print('built ar/index.html', len(o))
