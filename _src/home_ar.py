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
 # header and menus
 ('<a class="sk" href="#start">Skip to the contact form</a>', '<a class="sk" href="#start">انتقلوا لنموذج التواصل</a>'),
 ('aria-label="OOS, Order of Systems, back to top"', 'aria-label="OOS، ترتيب الأنظمة، لفوق"'),
 ('<span>Order of Systems</span>', '<span>ترتيب الأنظمة</span>'),
 ('aria-label="Sections"', 'aria-label="الأقسام"'),
 ('<a class="hw" href="/ar/" lang="ar" hreflang="ar">العربية</a>', '<a class="hw" href="/" lang="en" hreflang="en">English</a>'),
 ('<a href="/ar/" lang="ar" hreflang="ar">العربية</a>', '<a href="/" lang="en" hreflang="en">English</a>'),
 ('>What we do</a>', '>شو منعمل</a>'),
 ('>Work</a>', '>شغلنا</a>'),
 (">Let's talk</a>", '>خلّينا نحكي</a>'),
 ('>Let’s talk</a>', '>خلّينا نحكي</a>'),
 ('aria-label="Open menu"', 'aria-label="افتحوا القائمة"'),
 ('aria-label="Menu"', 'aria-label="القائمة"'),
 ('aria-label="Page sections"', 'aria-label="أقسام الصفحة"'),
 ("o?'Close menu':'Open menu'", "o?'سكّروا القائمة':'افتحوا القائمة'"),
 # section names (side guide)
 ('data-name="Order of Systems"', 'data-name="ترتيب الأنظمة"'),
 ('data-name="Why OOS"', 'data-name="ليش OOS"'),
 ('data-name="Who we are"', 'data-name="مين إحنا"'),
 ('data-name="What we do"', 'data-name="شو منعمل"'),
 ('data-name="Work"', 'data-name="شغلنا"'),
 ('data-name="Let\'s talk"', 'data-name="خلّينا نحكي"'),
 # hero
 ('aria-label="OOS: Order of Systems"', 'aria-label="OOS: ترتيب الأنظمة"'),
 ('<p class="meta tl1">Amman · Jordan</p>', '<p class="meta tl1">عمّان · الأردن</p>'),
 ('<em>noun</em>', '<em>اسم</em>'),
 ('</span> · Digital Clarity</p>', '</span> · وضوح رقمي</p>'),
 ('>Structure brought to scattered work.<', '>ترتيب للشغل المبعثر.<'),
 ('>The right foundations, in the right sequence.<', '>الأساس الصح، بالترتيب الصح.<'),
 ('>Every part connected, with engineering precision.<', '>وكل جزء مربوط بالثاني، بدقة هندسية.<'),
 ('<span>Digital clarity, by design.</span>', '<span>وضوح رقمي، بالتصميم.</span>'),
 ('See our work <svg', 'شوفوا شغلنا <svg'),
 # film
 ('<p class="kk rv">Why OOS</p>', '<p class="kk rv">ليش <span class="lat">OOS</span></p>'),
 ('>Why we started OOS, in 20 seconds<', '>ليش بلّشنا <span class="lat">OOS</span>، بعشرين ثانية<'),
 ('/assets/film/oos-film-en.jpg', '/assets/film/oos-film-ar.jpg'),
 ('/assets/film/oos-film-en.mp4', '/assets/film/oos-film-ar.mp4'),
 ('aria-label="OOS film: why we started OOS"', 'aria-label="فيلم OOS: ليش بلّشنا"'),
 ('aria-label="Close the film"', 'aria-label="سكّروا الفيلم"'),
 ('</svg>Tap for sound</button>', '</svg>اضغطوا للصوت</button>'),
 ('aria-label="Play the 20-second film"', 'aria-label="شغّلوا فيلم العشرين ثانية"'),
 ('>Play the film · 20 seconds<', '>شغّلوا الفيلم · 20 ثانية<'),
 ("'Watch again · 20 seconds'", "'شوفوه كمان مرة · 20 ثانية'"),
 # who we are
 ('<p class="kk">Who we are</p>', '<p class="kk">مين إحنا</p>'),
 ('>A systems studio in Amman<', '>استوديو أنظمة بعمّان<'),
 ('We bring order to the work behind a business: how decisions get made, how tasks move, how risk is handled, and which tools hold it all together. Then we hand it over, so it runs without us.',
  'بنرتّب الشغل اللي ورا أي بزنس: كيف بتنأخذ القرارات، كيف بتمشي المهام، كيف بنتعامل مع المخاطر، وأي أدوات بتربط كل هالإشي ببعض. وبعدين بنسلّمكم إياه، عشان يمشي من دوننا.'),
 ('<li>English and Arabic</li>', '<li>عربي وإنجليزي</li>', 2),
 ('<li>Built to be owned, not rented</li>', '<li>إلكم، مش بالإيجار</li>'),
 ('<li>Real projects, running today</li>', '<li>مشاريع حقيقية، شغّالة اليوم</li>'),
 ('aria-label="How we work"', 'aria-label="كيف منشتغل"'),
 ('>Listen to the work<', '>بنسمع للشغل<'),
 ('>We watch how things really run before we suggest anything.<', '>بنشوف كيف الأمور ماشية فعلاً قبل ما نقترح أي إشي.<'),
 ('>Find the one rule<', '>بنلاقي القاعدة<'),
 ('>Every good system has a rule people can repeat. We look for it first.<', '>كل نظام منيح إله قاعدة الناس بتحفظها. بندوّر عليها أول.<'),
 ('>Build the smallest thing that holds<', '>بنبني أصغر إشي بيصمد<'),
 ('>Simple tools you own. Nothing you have to rent.<', '>أدوات بسيطة، إلكم. ولا إشي بالإيجار.<'),
 ('>Hand it over<', '>بنسلّمكم إياه<'),
 ('>Guides, training and a check-in, so it keeps running without us.<', '>أدلّة وتدريب ومتابعة، عشان يضل ماشي من دوننا.<'),
 # what we do
 ('<p class="kk">What we do</p>', '<p class="kk">شو منعمل</p>'),
 ('>Four ways we bring order<', '>أربع طرق منرتّب فيها الشغل<'),
 ('>Diagnose · Govern · Systemise · Sustain<', '>نشخّص · ننظّم · نبني الأنظمة · نضمن الاستمرار<'),
 ('<h3>Risk Management<', '<h3>إدارة المخاطر<'),
 ('<h3>Operations &amp; Governance<', '<h3>العمليات والحوكمة<'),
 ('<h3>Digital Enablement &amp; Transformation<', '<h3>التمكين والتحول الرقمي<'),
 ('<h3>Workflow &amp; Systems Setup<', '<h3>إعداد سير العمل والأنظمة<'),
 ('<p class="k">Typical situation</p>', '<p class="k">الوضع المعتاد</p>', 4),
 ('<p class="k">What we look at</p>', '<p class="k">شو منشوف</p>', 4),
 ('>When the same surprises keep coming back, or big decisions rest on gut feeling alone.<', '>لما نفس المفاجآت بترجع كل مرة، أو القرارات الكبيرة بتنبني على الإحساس بس.<'),
 ('<li>Where things can go wrong</li>', '<li>وين ممكن الأمور تخرب</li>'),
 ('<li>How likely each one is, and what it would cost</li>', '<li>قديش كل وحدة واردة، وقديش بتكلّف</li>'),
 ('<li>Who keeps an eye on what, and how often</li>', '<li>مين بيراقب شو، وكل قديش</li>'),
 ('>When everything waits for one person, and nobody is quite sure who decides what.<', '>لما كل إشي بستنّى شخص واحد، وما حدا متأكد مين بيقرّر شو.<'),
 ('<li>Roles, approvals and sign-offs</li>', '<li>أدوار وموافقات وتواقيع</li>'),
 ('<li>Policies people can actually follow</li>', '<li>سياسات الناس فعلاً بتقدر تمشي عليها</li>'),
 ('<li>Reporting that shows what matters</li>', '<li>تقارير بتورجي الإشي المهم</li>'),
 ('>When the tools are already there, but the work still runs on paper, spreadsheets and chat threads.<', '>لما الأدوات موجودة، بس الشغل لسّا ماشي على ورق وجداول ومحادثات.<'),
 ('<li>Tools that fit how the business works</li>', '<li>أدوات بتناسب طريقة شغل البزنس</li>'),
 ('<li>Moving the work over, one step at a time</li>', '<li>ننقل الشغل، خطوة بخطوة</li>'),
 ('<li>Training, so people actually use them</li>', '<li>تدريب، عشان الناس فعلاً تستعملها</li>'),
 ('>When the same task is done a different way each time, and things get lost at handover.<', '>لما نفس الشغلة بتنعمل بطريقة مختلفة كل مرة، والأشياء بتضيع وقت التسليم.<'),
 ('<li>How work flows today, end to end</li>', '<li>كيف الشغل ماشي اليوم، من أوله لآخره</li>'),
 ('<li>Clear steps and checklists</li>', '<li>خطوات واضحة وقوائم تحقّق</li>'),
 ('<li>Simple systems that keep it on track</li>', '<li>أنظمة بسيطة بتخلّيه ماشي صح</li>'),
 # work
 ('<p class="kk">Work</p>', '<p class="kk">شغلنا</p>'),
 ('>Real work, running today<', '>شغل حقيقي، شغّال اليوم<'),
 ('aria-label="Our work"', 'aria-label="شغلنا"'),
 ('aria-label="Previous project"', 'aria-label="المشروع اللي قبل"'),
 ('aria-label="Next project"', 'aria-label="المشروع اللي بعد"'),
 ('href="https://oshakkman.github.io/Rafiq/guide/"', 'href="https://oshakkman.github.io/Rafiq/guide/ar.html"'),
 ('aria-label="RAFIQ: See the app"', 'aria-label="RAFIQ: شوفوا التطبيق"'),
 ('<span class="pt">Money coach app</span>', '<span class="pt">تطبيق مدرّب مصاري</span>'),
 ('>Plan the month. Know what you can spend today.<', '>خطّطوا الشهر، واعرفوا قديش بتقدروا تصرفوا اليوم.<'),
 ('<li>Free and private</li>', '<li>مجاني وخاص</li>'),
 ('<li>Works offline on any phone</li>', '<li>بيشتغل بدون إنترنت على أي تلفون</li>'),
 ('See the app<svg', 'شوفوا التطبيق<svg'),
 ('aria-label="osamashakman.net: Visit the site"', 'aria-label="osamashakman.net: زوروا الموقع"'),
 ('<span class="pt">Writer’s website</span>', '<span class="pt">موقع كاتب</span>'),
 ('>A quiet digital library, made for reading.<', '>مكتبة رقمية هادية، معمولة للقراءة.<'),
 ('<li>Arabic first, with English</li>', '<li>عربي أول، ومعه إنجليزي</li>'),
 ('<li>Essays, books and lessons</li>', '<li>مقالات وكتب ودروس</li>'),
 ('<li>Monthly newsletter</li>', '<li>نشرة شهرية</li>'),
 ('Visit the site<svg', 'زوروا الموقع<svg', 2),
 ('href="/space/"', 'href="/ar/space/"'),
 ('aria-label="SPACE: Take the guided tour"', 'aria-label="SPACE: خذوا الجولة"'),
 ('<span class="pt">Loyalty system</span>', '<span class="pt">نظام ولاء</span>'),
 ('>Stars for regulars, run from the counter.<', '>نجوم للزباين الدايمين، من الكاونتر.<'),
 ('<li>1 JOD = 1 star</li>', '<li>كل دينار = نجمة</li>'),
 ('<li>Member view and staff desk</li>', '<li>شاشة للعضو وشاشة للموظفين</li>'),
 ('<li>A guided tour shows how it works</li>', '<li>جولة بتفرجيكم كيف بيشتغل</li>'),
 ('Take the guided tour<svg', 'خذوا الجولة<svg'),
 ('aria-label="tra.sana: Visit the site"', 'aria-label="tra.sana: زوروا الموقع"'),
 ('<span class="pt">Client website</span>', '<span class="pt">موقع عميلة</span>'),
 ('>Breath, practice and writing, in two languages.<', '>تنفّس وتمرين وكتابة، بلغتين.<'),
 ('<li>Arabic and English</li>', '<li>عربي وإنجليزي</li>'),
 ('<li>Made for phones first</li>', '<li>معمول للتلفون أول</li>'),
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
html[dir=rtl] :is(h2,h3,.kk,.k,.fcap,.pt,.ft-h,.ft-name,.film h2,.sv h3,.steps h3,.lead,.big small,label,.btn,.hw,.lk,.ghost2,.aft .slg span,.meta){font-family:Alexandria,"Readex Pro",sans-serif!important;letter-spacing:0!important;text-transform:none!important}
html[dir=rtl] :is(h2,.film h2){font-weight:800!important;line-height:1.25!important}
html[dir=rtl] :is(.sv h3,.steps h3){font-weight:700!important;line-height:1.4!important}
html[dir=rtl] .wm,html[dir=rtl] .wm2,html[dir=rtl] .pv,html[dir=rtl] .wct{direction:ltr}
html[dir=rtl] .dict{text-align:right}
html[dir=rtl] .lat{font-family:Unbounded,sans-serif;font-weight:500;letter-spacing:-.01em}
html[dir=rtl] .slg b,html[dir=rtl] .ft-slg,html[dir=rtl] .ft-name+p{unicode-bidi:isolate}
html[dir=rtl] .slg b{direction:ltr;display:inline-block}
html[dir=rtl] :is(.ghost2,.btn,.pa,.ft-cta) svg{transform:scaleX(-1)}
html[dir=rtl] .kk::before{order:0}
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
