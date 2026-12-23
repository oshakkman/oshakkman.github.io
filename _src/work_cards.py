"""Minimal project cards for the home page (EN hand-made home and AR generated home).
Each card shows the project's own look and links straight to the project. No portfolio page."""
import html
e = html.escape
TRI = '<svg viewBox="0 0 20 22" aria-hidden="true"><path d="M10 0 20 22H0Z" fill="#f4efe6"/><path d="M10 7 15 22H5Z" fill="#f28c1b"/></svg>'
CARDS = [
 {'id': 'space', 'u': {'en': '/space/', 'ar': '/ar/space/'}, 'ext': False,
  'vis': f'<span class="lg sp">SP{TRI}CE</span><span class="cap">BARBERSHOP</span>',
  'en': ('Loyalty system', 'Stars for regulars, run from the counter.', 'Take the guided tour'),
  'ar': ('نظام ولاء', 'نجوم للزباين الدايمين، من الكاونتر.', 'خذوا الجولة')},
 {'id': 'rafiq', 'u': {'en': 'https://oshakkman.github.io/Rafiq-by-OOS/guide/', 'ar': 'https://oshakkman.github.io/Rafiq-by-OOS/guide/ar.html'}, 'ext': True,
  'vis': '<img class="rmk" src="/assets/rafiq-mark.png" alt="" width="46" height="46"><span class="lg rf">rafiq<i>.</i></span>',
  'en': ('Money coach app', 'Plan the month. Know what you can spend today.', 'See the app'),
  'ar': ('تطبيق مدرّب مصاري', 'خطّطوا الشهر، واعرفوا قديش بتقدروا تصرفوا اليوم.', 'شوفوا التطبيق')},
 {'id': 'osama', 'u': {'en': 'https://osamashakman.net', 'ar': 'https://osamashakman.net'}, 'ext': True,
  'vis': '<span class="lg os" lang="ar" dir="rtl">أسامة شقمان</span><span class="os-en">Captain Osama Shakman</span>',
  'en': ('Writer’s website', 'A quiet digital library, made for reading.', 'Visit the site'),
  'ar': ('موقع كاتب', 'مكتبة رقمية هادية، معمولة للقراءة.', 'زوروا الموقع')},
 {'id': 'trasana', 'u': {'en': 'https://trasana.netlify.app', 'ar': 'https://trasana.netlify.app'}, 'ext': True,
  'vis': '<svg class="tsl" viewBox="72 89 89 50" role="img" aria-label="tra.sana"><g fill="currentColor"><path d="M 145.582031 125.605469 C 135.980469 126.617188 130.667969 117.707031 134.308594 110.605469 C 135.859375 107.574219 138.488281 105.816406 141.917969 106.230469 C 145.511719 106.667969 148.296875 108.566406 149.273438 112.328125 C 150.179688 115.8125 147.402344 118.945312 144.160156 118.152344 C 142.054688 117.636719 141.675781 116.425781 142.667969 114.535156 C 143.132812 113.648438 145.378906 114.957031 144.613281 112.910156 C 144.144531 111.640625 142.824219 111.171875 141.65625 111.027344 C 140.398438 110.871094 139.367188 111.617188 138.6875 112.777344 C 137.183594 115.351562 138.183594 119.292969 141.023438 120.417969 C 144.503906 121.796875 148.28125 122.328125 151.445312 119.769531 C 154.496094 117.300781 155.0625 113.921875 153.734375 110.183594 C 151.972656 105.230469 149.480469 101.207031 143.707031 100.160156 C 137.894531 99.101562 133.402344 101.5 130.347656 105.867188 C 127.039062 110.597656 127.703125 115.722656 130.792969 120.734375 C 133.382812 124.9375 137.078125 127.269531 141.523438 128.863281 C 142.886719 129.351562 144.542969 130.03125 143.984375 131.980469 C 143.390625 134.042969 141.519531 134.160156 139.964844 133.585938 C 127.777344 129.070312 118.941406 116.410156 126.058594 103.277344 C 131.023438 94.109375 143.015625 91.699219 151.214844 98.308594 C 156.242188 102.359375 158.753906 107.890625 159.085938 114.226562 C 159.425781 120.746094 153.503906 125.558594 145.582031 125.605469 "/><path transform="translate(73.639285 128.786858)" d="M 13.8125 -7.875 L 13.8125 -24.328125 L 19.921875 -24.328125 L 19.921875 -28.390625 L 13.8125 -28.390625 L 13.9375 -36.625 L 7.9375 -36.625 L 4.9375 -28.390625 L 0.640625 -27.859375 L 0.640625 -24.328125 L 4.40625 -24.328125 L 4.40625 -13.171875 C 4.40625 -10.875 4.34375 -9.28125 4.34375 -7.234375 C 4.34375 -1.46875 7.46875 0.9375 12.8125 0.9375 C 17.109375 0.9375 19.875 -0.765625 21.390625 -3.765625 L 19.984375 -5.171875 C 18.8125 -4.34375 17.875 -3.875 16.75 -3.875 C 15.046875 -3.875 13.8125 -5.109375 13.8125 -7.875 Z M 13.8125 -7.875 "/><path transform="translate(94.683372 128.786858)" d="M 1.59375 0 L 18.984375 0 L 18.984375 -2.703125 L 14.34375 -3.703125 L 14.21875 -12.34375 L 14.21875 -16.21875 C 14.875 -19.109375 16.453125 -21.6875 18.15625 -23.34375 L 18.515625 -22.859375 C 19.921875 -20.984375 21.34375 -20.15625 23.09375 -20.15625 C 25.453125 -20.15625 27.15625 -21.859375 27.28125 -24.921875 C 26.75 -27.859375 24.6875 -29.265625 22.15625 -29.265625 C 19.21875 -29.265625 15.8125 -26.75 14.21875 -21.625 L 13.703125 -28.625 L 12.703125 -29.265625 L 1.109375 -25.390625 L 1.109375 -23.046875 L 4.703125 -22.515625 C 4.8125 -20.15625 4.875 -18.984375 4.875 -15.75 L 4.875 -12.34375 L 4.765625 -3.40625 L 1.59375 -2.703125 Z M 1.59375 0 "/></g></svg>',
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
