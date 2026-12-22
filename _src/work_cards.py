"""Minimal project cards for the home page (EN hand-made home and AR generated home).
Each card shows the project's own look and links straight to the project. No portfolio page."""
import html
e = html.escape
TRI = '<svg viewBox="0 0 20 22" aria-hidden="true"><path d="M10 0 20 22H0Z" fill="#f4efe6"/><path d="M10 7 15 22H5Z" fill="#f28c1b"/></svg>'
CARDS = [
 {'id': 'space', 'u': {'en': '/space/', 'ar': '/ar/space/'}, 'ext': False,
  'vis': f'<span class="lg sp">SP{TRI}CE</span><span class="cap">BARBERSHOP · STARS</span>',
  'en': ('Loyalty system', 'Stars for regulars, run from the counter.', 'Take the guided tour'),
  'ar': ('نظام ولاء', 'نجوم للزباين الدايمين، من الكاونتر.', 'خذوا الجولة')},
 {'id': 'rafiq', 'u': {'en': 'https://oshakkman.github.io/Rafiq-by-OOS/guide/', 'ar': 'https://oshakkman.github.io/Rafiq-by-OOS/guide/ar.html'}, 'ext': True,
  'vis': '<svg class="ring" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="20" fill="none" stroke="currentColor" stroke-opacity=".16" stroke-width="3"/><circle cx="24" cy="24" r="20" fill="none" stroke="#E2A811" stroke-width="3" stroke-linecap="round" stroke-dasharray="88 126" transform="rotate(-90 24 24)"/></svg><span class="lg rf">rafiq<i>.</i></span>',
  'en': ('Money coach app', 'Plan the month. Know what you can spend today.', 'See the app'),
  'ar': ('تطبيق مدرّب مصاري', 'خطّطوا الشهر، واعرفوا قديش بتقدروا تصرفوا اليوم.', 'شوفوا التطبيق')},
 {'id': 'osama', 'u': {'en': 'https://osamashakman.net', 'ar': 'https://osamashakman.net'}, 'ext': True,
  'vis': '<span class="lg os">Osama Shakman</span><span class="cap">READS · GUIDES</span>',
  'en': ('Writer’s website', 'A quiet digital library, made for reading.', 'Visit the site'),
  'ar': ('موقع كاتب', 'مكتبة رقمية هادية، معمولة للقراءة.', 'زوروا الموقع')},
 {'id': 'trasana', 'u': {'en': 'https://trasana.netlify.app', 'ar': 'https://trasana.netlify.app'}, 'ext': True,
  'vis': '<span class="br" aria-hidden="true"><i></i><i></i><i></i></span><span class="lg ts">tra.sana</span>',
  'en': ('Client website', 'Breath, practice and writing, in two languages.', 'Visit the site'),
  'ar': ('موقع عميلة', 'تنفّس وتمرين وكتابة، بلغتين.', 'زوروا الموقع')},
]
ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
EXT = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M5 11 11 5M6 5h5v5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
NAMES = {'space': 'SPACE', 'rafiq': 'RAFIQ', 'osama': 'osamashakman.net', 'trasana': 'tra.sana'}

def work_cards(lang):
    out = []
    for c in CARDS:
        t, d, cta = c[lang]
        ext = ' target="_blank" rel="noopener"' if c['ext'] else ''
        out.append(f'<a class="pj pj-{c["id"]}" href="{c["u"][lang]}"{ext} aria-label="{e(NAMES[c["id"]])}: {e(cta)}">'
                   f'<span class="pv" dir="ltr">{c["vis"]}</span>'
                   f'<span class="pb"><span class="pt">{e(t)}</span><b class="pn" dir="ltr" lang="en">{e(NAMES[c["id"]]).replace(".net", "<wbr>.net")}</b><span class="pd">{e(d)}</span>'
                   f'<span class="pa">{e(cta)}{EXT if c["ext"] else ARROW}</span></span></a>')
    return '<div class="pjs">' + ''.join(out) + '</div>'
