# SPACE demo page (/space/ and /ar/space/). Imported by build.py.
import json, html
e = html.escape

SP = {
 'en': {
  'k': 'Built by OOS · Live demo', 'h': 'SPACE', 'sub': 'Your loyalty system.',
  'lead': 'A rewards system a busy shop runs from the counter. No app store, no plastic cards, no monthly fee. One rule anyone can repeat: every 1 JOD is 1 star.',
  'b1': 'Follow one customer', 'b2': '2-page guide (PDF)',
  'rk': 'The rules', 'rh': 'Five rules. That is the whole system',
  'rules': [('1 JOD = 1 star', 'Every purchase, rounded down.'), ('Back within 21 days: +3', 'Rewards the habit, not the spend.'), ('Quiet hours: double stars', 'Fills the slow hours you choose.'), ('Bring a friend: +25 / +15', 'You get 25, your friend gets 15.'), ('60 stars = a free coffee', 'New members start with 10. Bigger rewards at 150 and 300.')],
  'wk': 'Walk-through', 'wh': 'Follow one customer, step by step', 'wp': 'Lina, a regular at a small café in Amman. Press Next.',
  'next': 'Next', 'back': 'Back', 'again': 'Start again', 'step': 'Step', 'of': 'of',
  'staff': 'What the staff tap', 'pass': 'Lina’s pass', 'stars': 'stars', 'to': 'to a free coffee', 'ready': 'Free coffee ready', 'hist': 'History',
  'steps': [
   {'h': 'Lina joins at the counter', 'p': 'She scans the QR code by the till. Her pass opens on her phone and installs like an app, with 10 welcome stars. Nothing to download.', 'tap': 'New member → type her phone number', 'add': 10, 'log': 'Joined: welcome gift'},
   {'h': 'She buys a coffee and a cake: 6 JOD', 'p': 'The staff type the amount. Six JOD is six stars. That is the only sum anyone needs to know.', 'tap': 'Lina → type 6 → Confirm', 'add': 6, 'log': 'Purchase 6 JOD'},
   {'h': 'She comes back five days later: 4 JOD', 'p': 'Four stars for the coffee, plus 3 for coming back within 21 days. The system adds the bonus by itself.', 'tap': 'Lina → type 4 → Confirm', 'add': 7, 'log': 'Purchase 4 JOD + return bonus 3'},
   {'h': 'She drops in at 3 pm, a quiet hour: 5 JOD', 'p': 'The owner chose 2 to 5 pm as quiet hours. Stars are doubled, so Lina gets 10. Slow hours start to fill.', 'tap': 'Lina → type 5 → Confirm', 'add': 10, 'log': 'Purchase 5 JOD × 2 (quiet hour)'},
   {'h': 'She brings her friend Dana', 'p': 'Dana joins with Lina’s invite code. Dana starts with 15 stars, Lina gets 25. A new customer, brought by an old one.', 'tap': 'New member → Dana → invite code LINA25', 'add': 25, 'log': 'Invited Dana +25'},
   {'h': 'Two more visits: 12 JOD in total', 'p': 'Lina now has 70 stars. Her pass shows that a free coffee is ready.', 'tap': 'Lina → type 12 → Confirm', 'add': 12, 'log': 'Purchases 12 JOD'},
   {'h': 'She uses the reward', 'p': 'The staff tap Use. 60 stars come off, Lina gets her coffee, and keeps the other 10 for next time.', 'tap': 'Lina → Rewards → Free coffee → Use', 'add': -60, 'log': 'Used: free coffee −60'},
  ],
  'endh': 'What the owner got', 'end': [('4', 'visits in three weeks, instead of one'), ('1', 'new customer, brought by Lina'), ('27 JOD', 'spent by Lina'), ('1 coffee', 'the cost of the reward')],
  'tk': 'Try it', 'th': 'Now you run the counter', 'tp': 'Type an amount and add stars. Sample data only: nothing is saved or sent.',
  'amt': 'Amount (JOD)', 'quiet': 'Quiet hour (double stars)', 'add': 'Add stars', 'use': 'Use reward', 'reset': 'Start over', 'rw': [(60, 'Free coffee'), (150, 'Free lunch'), (300, 'Premium treat')], 'next_rw': 'Next reward',
  'gk': 'What you get', 'gh': 'Simple for staff, clear for the owner',
  'gets': [('For customers', 'A pass on their phone that shows stars and the next reward. Arabic and English.'), ('For staff', 'Two taps at the counter: find the customer, type the amount. A PIN keeps it safe.'), ('For the owner', 'All data in a Google Sheet you own: who comes back, who brought whom, which rewards work.')],
  'sk': 'Setup', 'sh': 'Live in four weeks',
  'setup': [('Week 1', 'We agree your rules: earning rate, rewards, quiet hours.'), ('Week 2', 'We set up the pass, the staff screen and your sheet.'), ('Week 3', 'We train the staff and print the QR posters.'), ('Week 4', 'Launch, then a review after the first month.')],
  'ch': 'Want SPACE for your business', 'cp': 'Cafés, salons, barbers, gyms, clinics: any business with regulars.', 'cb': 'Let’s talk', 'pf': 'See all our work',
 },
 'ar': {
  'k': 'من شغل OOS · نسخة تجريبية شغّالة', 'h': 'SPACE', 'sub': 'نظام الولاء تبعكم.',
  'lead': 'نظام مكافآت بيشتغل من الكاونتر بأي محل مشغول. بدون متجر تطبيقات، بدون بطاقات، وبدون اشتراك شهري. قاعدة وحدة أي حدا بيقدر يعيدها: كل دينار بنجمة.',
  'b1': 'تابعوا عميلة وحدة', 'b2': 'دليل من صفحتين (PDF)',
  'rk': 'القواعد', 'rh': 'خمس قواعد. وهاد كل النظام',
  'rules': [('1 دينار = 1 نجمة', 'بكل شراء، بدون كسور.'), ('رجعتوا خلال 21 يوم: +3', 'منكافئ العادة، مش المبلغ.'), ('الساعات الهادية: نجوم دبل', 'بتعبّي الساعات الهادية اللي بتختاروها.'), ('جيبوا صاحب: +25 / +15', 'انتو بتاخذوا 25، وصاحبكم 15.'), ('60 نجمة = قهوة ببلاش', 'العضو الجديد بيبلّش بـ 10. ومكافآت أكبر عند 150 و300.')],
  'wk': 'خطوة بخطوة', 'wh': 'تابعوا عميلة وحدة، خطوة بخطوة', 'wp': 'لينا، زبونة دايمة بكافيه صغير بعمّان. اضغطوا التالي.',
  'next': 'التالي', 'back': 'رجوع', 'again': 'من الأول', 'step': 'خطوة', 'of': 'من',
  'staff': 'شو بيضغط الموظف', 'pass': 'بطاقة لينا', 'stars': 'نجمة', 'to': 'للقهوة المجانية', 'ready': 'القهوة المجانية جاهزة', 'hist': 'السجل',
  'steps': [
   {'h': 'لينا بتشترك عالكاونتر', 'p': 'بتعمل سكان للـ QR جنب الكاشير. بطاقتها بتفتح على موبايلها وبتنزل زي التطبيق، ومعها 10 نجوم هدية ترحيب. ما في إشي تنزّله.', 'tap': 'عضو جديد ← رقم موبايلها', 'add': 10, 'log': 'اشتركت: هدية ترحيب'},
   {'h': 'بتشتري قهوة وكيكة: 6 دنانير', 'p': 'الموظف بيكتب المبلغ. ستة دنانير يعني ست نجوم. وهاي الحسبة الوحيدة اللي لازم حدا يعرفها.', 'tap': 'لينا ← يكتب 6 ← تأكيد', 'add': 6, 'log': 'شراء 6 دنانير'},
   {'h': 'بترجع بعد خمس أيام: 4 دنانير', 'p': 'أربع نجوم للقهوة، و3 زيادة لأنها رجعت خلال 21 يوم. النظام بيضيف البونص لحاله.', 'tap': 'لينا ← يكتب 4 ← تأكيد', 'add': 7, 'log': 'شراء 4 دنانير + بونص رجعة 3'},
   {'h': 'بتمرق الساعة 3، وقت هادي: 5 دنانير', 'p': 'صاحب الكافيه اختار من 2 لـ 5 العصر ساعات هادية. النجوم دبل، فلينا بتاخذ 10. والساعات الهادية بتبلّش تتعبّى.', 'tap': 'لينا ← يكتب 5 ← تأكيد', 'add': 10, 'log': 'شراء 5 دنانير × 2 (وقت هادي)'},
   {'h': 'بتجيب صاحبتها دانا', 'p': 'دانا بتشترك بكود الدعوة تبع لينا. دانا بتبلّش بـ 15 نجمة، ولينا بتاخذ 25. زبونة جديدة، جابتها زبونة قديمة.', 'tap': 'عضو جديد ← دانا ← كود LINA25', 'add': 25, 'log': 'دعت دانا +25'},
   {'h': 'زيارتين كمان: 12 دينار', 'p': 'صار مع لينا 70 نجمة. بطاقتها بتورجيها إنو القهوة المجانية جاهزة.', 'tap': 'لينا ← يكتب 12 ← تأكيد', 'add': 12, 'log': 'شراء 12 دينار'},
   {'h': 'بتستعمل المكافأة', 'p': 'الموظف بيضغط استعمال. بتنقص 60 نجمة، لينا بتاخذ قهوتها، وبيضل معها 10 للمرة الجاية.', 'tap': 'لينا ← المكافآت ← قهوة ببلاش ← استعمال', 'add': -60, 'log': 'استعملت: قهوة ببلاش −60'},
  ],
  'endh': 'شو استفاد صاحب الكافيه', 'end': [('4', 'زيارات بثلاث أسابيع، بدل وحدة'), ('1', 'زبونة جديدة، جابتها لينا'), ('27 دينار', 'صرفتهم لينا'), ('قهوة وحدة', 'كلفة المكافأة')],
  'tk': 'جرّبوا', 'th': 'هلأ انتو عالكاونتر', 'tp': 'اكتبوا مبلغ وضيفوا نجوم. بيانات تجريبية: ما في إشي بينحفظ أو بينبعت.',
  'amt': 'المبلغ (دينار)', 'quiet': 'وقت هادي (نجوم دبل)', 'add': 'ضيفوا نجوم', 'use': 'استعملوا المكافأة', 'reset': 'من الأول', 'rw': [(60, 'قهوة ببلاش'), (150, 'غدا ببلاش'), (300, 'هدية مميزة')], 'next_rw': 'المكافأة الجاية',
  'gk': 'شو بتاخذوا', 'gh': 'سهل للموظف، وواضح لصاحب الشغل',
  'gets': [('للعملاء', 'بطاقة عالموبايل بتورجي النجوم والمكافأة الجاية. عربي وإنجليزي.'), ('للموظفين', 'ضغطتين عالكاونتر: يلاقي العميل، ويكتب المبلغ. ورمز سري بيحمي النظام.'), ('لصاحب الشغل', 'كل البيانات بـ Google Sheet ملككم: مين بيرجع، مين جاب مين، وأي مكافآت بتزبط.')],
  'sk': 'التجهيز', 'sh': 'شغّال بأربع أسابيع',
  'setup': [('الأسبوع 1', 'منتفق على قواعدكم: نسبة النجوم، المكافآت، والساعات الهادية.'), ('الأسبوع 2', 'منجهّز البطاقة، شاشة الموظف، والشيت تبعكم.'), ('الأسبوع 3', 'مندرّب الموظفين ومنطبع بوسترات الـ QR.'), ('الأسبوع 4', 'الإطلاق، ومراجعة بعد أول شهر.')],
  'ch': 'بدكم SPACE لشغلكم', 'cp': 'كافيهات، صالونات، حلاقين، جيم، عيادات: أي شغل إله زبائن دايمين.', 'cb': 'خلّينا نحكي', 'pf': 'شوفوا كل شغلنا',
 }}

CSS = '''<style>
.sph{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(28px,5vw,72px);align-items:center}
.sph .wm{font:700 clamp(64px,10vw,150px)/.9 Unbounded,sans-serif;letter-spacing:-.05em;direction:ltr;text-align:start}
.sph .wm i{color:#E2A811;font-style:normal}.sph .sb{font:600 clamp(22px,2.6vw,34px)/1.2 Unbounded,sans-serif;margin:10px 0 18px}
[dir=rtl] .sph .sb{font-family:Alexandria,sans-serif}
.pcard{background:#1A7AA3;color:#fff;border-radius:26px;padding:26px;box-shadow:10px 10px 0 #E2A811;display:grid;gap:16px;max-width:380px;justify-self:center;width:100%}
.pcard .r1{display:flex;justify-content:space-between;align-items:center;font:600 12px Unbounded,sans-serif;letter-spacing:.12em;text-transform:uppercase}
.pcard .big{font:700 64px/1 Unbounded,sans-serif;direction:ltr;text-align:start}.pcard .big small{font:500 16px "Readex Pro",sans-serif;margin-inline-start:8px}
.pbar{height:12px;border-radius:99px;background:rgba(255,255,255,.25);overflow:hidden}.pbar i{display:block;height:100%;width:0;background:#E2A811;transition:width .6s}
.pcard .lab{font-size:14px;opacity:.9}.pcard.ok{background:#111214}
.pcard .bump{animation:bump .5s}@keyframes bump{40%{transform:scale(1.12)}}
.rules{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:22px;overflow:hidden}
.rules li{list-style:none;background:var(--bg);padding:22px;display:grid;gap:8px;align-content:start}
.rules b{font:600 18px/1.25 Unbounded,sans-serif}[dir=rtl] .rules b{font-family:Alexandria,sans-serif}
.rules .n{font:700 13px Unbounded,sans-serif;color:#1A7AA3}
.walk{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:clamp(24px,4vw,56px);align-items:start}
.wstep{border:2px solid var(--fg);border-radius:22px;padding:clamp(20px,3vw,32px);display:grid;gap:14px;min-height:330px;align-content:start;background:var(--bg)}
.wstep .cnt{font:600 12px Unbounded,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#1A7AA3}
.wstep h3{font-size:clamp(24px,2.6vw,34px);line-height:1.15}
.wstep .tap{background:var(--card,#F4F2ED);border-radius:14px;padding:14px 16px;font-size:15px;display:grid;gap:4px}.wstep .tap span{font:600 11px Unbounded,sans-serif;letter-spacing:.12em;text-transform:uppercase;opacity:.7}
.dots{display:flex;gap:6px}.dots i{width:28px;height:5px;border-radius:9px;background:var(--line)}.dots i.on{background:#E2A811}
.wnav{display:flex;gap:12px;flex-wrap:wrap;margin-top:auto}
.hist{list-style:none;margin:6px 0 0;padding:0;display:grid;gap:6px;font-size:14px;max-height:190px;overflow:auto}
.hist li{display:flex;justify-content:space-between;gap:10px;border-bottom:1px solid rgba(255,255,255,.2);padding-bottom:6px}.hist b{direction:ltr}
.endg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:28px}
.endg div{border-top:3px solid #E2A811;padding-top:12px}.endg b{display:block;font:700 clamp(26px,3vw,40px)/1.1 Unbounded,sans-serif}
.try{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,4vw,56px);align-items:start}
.try .form{display:grid;gap:14px}.try .chk{display:flex;gap:10px;align-items:center;font-size:16px}.try .chk input{width:20px;height:20px;accent-color:#1A7AA3}
.g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}.g3 div{border:1px solid var(--line);border-radius:20px;padding:24px;display:grid;gap:8px;align-content:start}
.g3 b{font:600 20px Unbounded,sans-serif}[dir=rtl] .g3 b{font-family:Alexandria,sans-serif}
@media(max-width:1000px){.rules{grid-template-columns:1fr 1fr}.endg{grid-template-columns:1fr 1fr}}
@media(max-width:860px){.sph,.walk,.try,.g3{grid-template-columns:1fr}}
@media(max-width:520px){.rules{grid-template-columns:1fr}}
</style>'''

JS = r'''<script>
(()=>{const S=JSON.parse(document.getElementById('spd').textContent);const $=s=>document.querySelector(s);
function card(root,stars,goal,lab){root.querySelector('.big span').textContent=stars;const ok=stars>=goal;root.classList.toggle('ok',ok);
 root.querySelector('.pbar i').style.width=Math.min(100,stars/goal*100)+'%';root.querySelector('.lab').textContent=ok?S.ready:(goal-stars)+' '+S.stars+' '+lab;
 const b=root.querySelector('.big');b.classList.remove('bump');void b.offsetWidth;b.classList.add('bump')}
/* walk-through */
let k=0;const W=S.steps,N=W.length;const pc=$('#wpass'),hl=$('#whist');
function draw(){const st=W[k];let t=0,log=[];for(let i=0;i<=k;i++){t+=W[i].add;log.push([W[i].log,(W[i].add>0?'+':'')+(W[i].add||'')])}
 $('#wcnt').textContent=S.step+' '+(k+1)+' '+S.of+' '+N;$('#wh').textContent=st.h;$('#wp').textContent=st.p;$('#wtap').textContent=st.tap;
 document.querySelectorAll('#wdots i').forEach((d,i)=>d.classList.toggle('on',i<=k));
 card(pc,t,60,S.to);hl.innerHTML=log.reverse().map(([a,b])=>`<li><span>${a}</span><b>${b}</b></li>`).join('');
 $('#wback').disabled=k===0;$('#wnext').hidden=k===N-1;$('#wagain').hidden=k!==N-1;$('#wend').hidden=k!==N-1}
$('#wnext').onclick=()=>{if(k<N-1){k++;draw()}};$('#wback').onclick=()=>{if(k>0){k--;draw()}};$('#wagain').onclick=()=>{k=0;draw()};draw();
/* try it */
let s=0;const tc=$('#tpass'),th=$('#thist');const RW=S.rw;
function tdraw(){const av=RW.filter(r=>r[0]<=s).pop(),nx=RW.find(r=>r[0]>s);card(tc,s,nx?nx[0]:s||1,'');
 const togo=nx?(nx[0]-s)+' '+S.stars+' '+S.togo+' '+nx[1]:'';tc.classList.toggle('ok',!!av);
 tc.querySelector('.lab').textContent=av?(S.ready_t+' '+av[1]+(nx?' · '+togo:'')):togo;$('#tuse').disabled=!av}
$('#tadd').onclick=()=>{const a=Math.floor(parseFloat($('#tamt').value)||0);if(a<=0)return;const q=$('#tq').checked;const add=q?a*2:a;s+=add;
 th.insertAdjacentHTML('afterbegin',`<li><span>${a} JOD${q?' × 2':''}</span><b>+${add}</b></li>`);tdraw()};
$('#tuse').onclick=()=>{const g=RW.filter(r=>r[0]<=s).pop();if(!g)return;s-=g[0];th.insertAdjacentHTML('afterbegin',`<li><span>${g[1]}</span><b>−${g[0]}</b></li>`);tdraw()};
$('#treset').onclick=()=>{s=0;th.innerHTML='';tdraw()};tdraw();
})();
</script>'''


def pcard(C, id_, title):
    return (f'<div class="pcard" id="{id_}"><div class="r1"><span>SPACE<i style="color:#E2A811;font-style:normal">.</i></span><span>{e(title)}</span></div>'
            f'<div class="big"><span>0</span><small>{e(C["stars"])}</small></div><div class="pbar"><i></i></div><p class="lab"></p>'
            f'<div><p class="kick" style="color:inherit;opacity:.8">{e(C["hist"])}</p><ul class="hist" id="{id_[0]}hist"></ul></div></div>')


def space_page(lang, head, header, footer, href, A, dot):
    C = SP[lang]; path = '/space/'
    pdf = '/files/space-loyalty-system.pdf'
    rules = ''.join(f'<li><span class="n">0{i+1}</span><b>{e(a)}</b><span class="mut">{e(b)}</span></li>' for i, (a, b) in enumerate(C['rules']))
    dots = ''.join('<i></i>' for _ in C['steps'])
    endg = ''.join(f'<div><b>{e(a)}</b><span class="mut">{e(b)}</span></div>' for a, b in C['end'])
    gets = ''.join(f'<div><b>{e(a)}</b><p class="mut">{e(b)}</p></div>' for a, b in C['gets'])
    setup = ''.join(f'<li><span class="n">0{i+1}</span><b>{e(a)}<i class="d">.</i></b><p class="mut">{e(b)}</p></li>' for i, (a, b) in enumerate(C['setup']))
    data = {'steps': C['steps'], 'stars': C['stars'], 'to': C['to'], 'ready': C['ready'], 'step': C['step'], 'of': C['of'], 'rw': C['rw'],
            'next_rw': C['next_rw'], 'to_next': C['next_rw'], 'ready_t': {'en': 'Ready to use:', 'ar': 'جاهزة للاستعمال:'}[lang], 'togo': {'en': 'to', 'ar': 'لـ'}[lang]}
    redirect = "<script>if(new URLSearchParams(location.search).get('lang')==='ar')location.replace('/ar/space/')</script>" if lang == 'en' else ''
    return head(lang, 'SPACE — ' + C['sub'], C['lead'], path, CSS + redirect) + header(lang, 'port', path) + f'''
<section class="sec lhero t-ink" data-name="SPACE"><div class="wrap sph">
  <div><p class="kick">{e(C['k'])}</p><h1 class="wm" lang="en">SPACE<i>.</i></h1><p class="sb">{e(C['sub'])}</p><p class="lede">{e(C['lead'])}</p>
  <div class="btns" style="margin-top:24px"><a class="btn gold arrow" href="#walk">{e(C['b1'])} </a><a class="btn line" href="{pdf}" download>{e(C['b2'])}</a></div></div>
  <div class="pcard" aria-hidden="true"><div class="r1"><span>SPACE<i style="color:#E2A811;font-style:normal">.</i></span><span>Lina</span></div><div class="big"><span>70</span><small>{e(C['stars'])}</small></div><div class="pbar"><i style="width:100%"></i></div><p class="lab">{e(C['ready'])}</p></div>
</div></section>
<section class="sec t-soft" data-name="{e(C['rk'])}"><div class="wrap"><div class="hd"><p class="kick">{e(C['rk'])}</p><h2>{dot(C['rh'])}</h2></div><ul class="rules" style="padding:0;margin:0">{rules}</ul></div></section>
<section class="sec t-white" id="walk" data-name="{e(C['wk'])}"><div class="wrap">
  <div class="hd"><p class="kick">{e(C['wk'])}</p><h2>{dot(C['wh'])}</h2><p>{e(C['wp'])}</p></div>
  <div class="walk">
    <div class="wstep"><div class="dots" id="wdots">{dots}</div><p class="cnt" id="wcnt"></p><h3 id="wh"></h3><p class="mut" id="wp" style="font-size:17px"></p>
      <div class="tap"><span>{e(C['staff'])}</span><b id="wtap"></b></div>
      <div class="wnav"><button class="btn line" type="button" id="wback">{e(C['back'])}</button><button class="btn gold arrow" type="button" id="wnext">{e(C['next'])} </button><button class="btn gold" type="button" id="wagain" hidden>{e(C['again'])}</button></div></div>
    {pcard(C, 'wpass', C['pass'])}
  </div>
  <div id="wend" hidden><h3 style="margin-top:34px">{dot(C['endh'])}</h3><div class="endg">{endg}</div></div>
</div></section>
<section class="sec t-soft" data-name="{e(C['tk'])}"><div class="wrap">
  <div class="hd"><p class="kick">{e(C['tk'])}</p><h2>{dot(C['th'])}</h2><p>{e(C['tp'])}</p></div>
  <div class="try"><div class="form"><label>{e(C['amt'])}<input id="tamt" type="number" min="1" step="1" value="5" inputmode="numeric" dir="ltr"></label>
    <label class="chk"><input type="checkbox" id="tq"> {e(C['quiet'])}</label>
    <div class="btns"><button class="btn gold" type="button" id="tadd">{e(C['add'])}</button><button class="btn line" type="button" id="tuse">{e(C['use'])}</button><button class="btn line" type="button" id="treset">{e(C['reset'])}</button></div></div>
    {pcard(C, 'tpass', 'Demo')}</div>
</div></section>
<section class="sec t-white" data-name="{e(C['gk'])}"><div class="wrap"><div class="hd"><p class="kick">{e(C['gk'])}</p><h2>{dot(C['gh'])}</h2></div><div class="g3">{gets}</div></div></section>
<section class="sec t-soft" data-name="{e(C['sk'])}"><div class="wrap"><div class="hd"><p class="kick">{e(C['sk'])}</p><h2>{dot(C['sh'])}</h2></div><ol class="prin p3 p4">{setup}</ol></div></section>
<section class="sec t-gold" data-name="{e(C['cb'])}"><div class="wrap"><div class="hd"><h2>{dot(C['ch'])}</h2><p>{e(C['cp'])}</p></div>
  <div class="btns" style="margin-top:22px"><a class="btn arrow" href="{A(lang, 'talk')}">{e(C['cb'])} </a><a class="btn line" href="{pdf}" download>{e(C['b2'])}</a><a class="btn line arrow" href="{A(lang, 'port')}">{e(C['pf'])} </a></div></div></section>
<script type="application/json" id="spd">{json.dumps(data, ensure_ascii=False)}</script>{JS}
''' + footer(lang)
