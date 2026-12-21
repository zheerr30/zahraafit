#!/usr/bin/env python3
"""«خريطة جسمك» — full 52-week planner, with internal links (A5, RTL)."""
import pathlib

HERE = pathlib.Path(__file__).parent
ns = {"__file__": str(HERE / "gen3.py")}
src = open(HERE / "gen3.py", encoding="utf-8").read()
exec(compile(src.split("reward = f'''")[0], "gen3", "exec"), ns)
for _k, _v in ns["ns"].items(): ns.setdefault(_k, _v)
css, ar, body_front, body_back, qr_svg, cover = ns["css"], ns["ar"], ns["body_front"], ns["body_back"], ns["qr_svg"], ns["cover"]

css += """
a{color:inherit;text-decoration:none}
.toc{display:grid;grid-template-columns:1fr 1fr;gap:2.5mm;margin-top:3mm}
.toc a{display:flex;align-items:center;gap:2mm;border:.3mm solid #E4E7EC;border-radius:3mm;padding:1.4mm 2.5mm;font-size:8pt}
.toc a .n{width:6mm;height:6mm;border-radius:50%;background:#101B34;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:8pt;flex:none}
.toc a small{margin-right:auto;color:#9AA1AD;font-size:7pt}
.toc2{display:grid;grid-template-columns:1fr 1fr;column-gap:6mm}.toc2 a{display:flex;justify-content:space-between;border-bottom:.25mm dotted #C9CED6;padding:1.4mm 0;font-size:8pt}
.how{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin-top:3mm}
.how div{background:#FDF0EB;border-radius:3mm;padding:3.5mm;font-size:7.5pt;line-height:1.7}
.how b{display:block;font-size:9pt;margin-bottom:1mm}
.how i{font-style:normal;color:#E8602C;font-weight:700;font-size:13pt;display:block}
.lvhero{background:#101B34;color:#fff;border-radius:4mm;padding:6mm;position:relative;overflow:hidden}
.lvhero .k{color:#E8602C;font-weight:700;font-size:8pt}
.lvhero .nm{font-size:24pt;font-weight:700;line-height:1.15;margin:1mm 0}
.lvhero p{font-size:8pt;opacity:.8;line-height:1.7;max-width:80mm}
.lvhero svg{position:absolute;left:6mm;top:6mm;width:24mm;height:24mm}
.wk-strip{display:flex;gap:1.5mm;margin-top:3mm;font-size:7pt;color:#6B7280;align-items:center}
.wk-strip a{border:.3mm solid #101B34;border-radius:10mm;padding:.8mm 2.6mm;color:#101B34}
.nav{position:absolute;top:5mm;left:11mm;font-size:7pt;color:#9AA1AD;display:flex;gap:3mm}
.nav a{border:.25mm solid #E4E7EC;border-radius:10mm;padding:.6mm 2.4mm}
.dark .nav a{border-color:rgba(255,255,255,.2)}
.minis{display:grid;grid-template-columns:repeat(4,1fr);gap:2.5mm;margin-top:3mm}
.minis figure{border:.3mm solid #E4E7EC;border-radius:3mm;padding:1.5mm;text-align:center;font-size:7pt;color:#6B7280}
.minis svg{width:100%;height:30mm}
.badges{display:grid;grid-template-columns:repeat(4,1fr);gap:4mm;margin-top:4mm}
.badge{aspect-ratio:1;border:.35mm dashed #9AA1AD;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:7pt;text-align:center;gap:1mm}
.badge svg{width:11mm;height:11mm}
.badge b{font-size:8pt}
.cert{border:1mm solid #101B34;border-radius:5mm;height:150mm;margin-top:4mm;padding:10mm 8mm;text-align:center;position:relative}
.cert:before{content:"";position:absolute;inset:2mm;border:.3mm solid #E8602C;border-radius:3.5mm}
.cert h3{font-size:9pt;color:#E8602C;letter-spacing:.3mm}
.cert .who{border-bottom:.3mm solid #101B34;margin:10mm 6mm 2mm;height:9mm}
.cert p{font-size:8.5pt;color:#374151;line-height:1.8}
.cert .big2{font-size:22pt;font-weight:700;margin-top:4mm}
"""

LEVELS = [
 ("الأساس", "ما تحتاج تكون مثالي، تحتاج تبدأ. هالمستوى نبني العادة قبل أي شي.",
  [("تمرن ٣ أيام كل أسبوع لمدة ٤ أسابيع", 40), ("اشرب ٨ أكواب ماء ٢٠ يوم", 20), ("صوّر نفسك أول المستوى بنفس المكان والإضاءة", 10), ("جرّب تمرين جديد ما سويته قبل", 10), ("نم ٧ ساعات ١٥ ليلة", 20)],
  "٥٠ سكوات بدون توقف", "trend"),
 ("الثبات", "أصعب شي مو البداية، أصعب شي الأسبوع الخامس. هالمستوى نثبّت.",
  [("ولا أسبوع أقل من ٣ أيام تمرين", 40), ("سجّل أكلك ١٠ أيام", 20), ("امشِ ٧٠٠٠ خطوة ١٥ يوم", 20), ("لوّن كل عضلة مرة وحدة على الأقل", 20)],
  "بلانك دقيقة كاملة", "anchor"),
 ("القوة", "العضلة تقوى لما تطلب منها أكثر شوي من الأسبوع اللي قبله.",
  [("زد وزن أو تكرار في تمرين كل أسبوع", 40), ("بروتين في كل وجبة ٢٠ يوم", 30), ("سجل السحب يساوي الدفع أو أكثر ٤ أسابيع", 30)],
  "١٠ ضغط كامل بدون توقف", "dumbbell"),
 ("التوازن", "جسم متوازن يعني إصابات أقل. هالمستوى نشتغل على العضلات المنسية.",
  [("لوّن الظهر والمؤخرة كل أسبوع", 30), ("أضف تمرين رجل وحدة لجدولك", 20), ("تمارين إطالة ١٠ دقايق ٣ مرات بالأسبوع", 30), ("نم ٧ ساعات ٢٠ ليلة", 20)],
  "وقوف على رجل وحدة ٦٠ ثانية لكل رجل", "scale"),
 ("التحمل", "القلب عضلة بعد. نرفع نفسك ونخلي الدرج سهل.",
  [("كارديو ٢٠ دقيقة مرتين بالأسبوع", 40), ("٨٠٠٠ خطوة ٢٠ يوم", 30), ("اشرب ماء قبل كل وجبة", 30)],
  "١٠٠٠٠ خطوة ٧ أيام ورا بعض", "pulse"),
 ("نص الطريق", "وصلت النص. وقف وشوف وين كنت ووين صرت.",
  [("أعد قياساتك وقارنها بالبداية", 30), ("صوّر نفسك بنفس مكان صورة المستوى ١", 20), ("اكتب ٣ أشياء تغيرت فيك غير الوزن", 20), ("تمرن ٣ أيام كل أسبوع", 30)],
  "أعد تحدي المستوى ١ وقارن", "half"),
 ("المرونة", "الجسم اللي يتحرك براحة يتمرن أحسن ويتعب أقل.",
  [("إطالة ٥ دقايق بعد كل تمرين", 40), ("يوجا أو حركة خفيفة يوم بالأسبوع", 30), ("لوّن كل العضلات خلال أسبوعين", 30)],
  "المس أصابع رجولك والركبة مفرودة", "wave"),
 ("السرعة", "نفس التمرين بوقت أقل. هالمستوى نلعب مع الساعة.",
  [("سوِّ تمرين الحظ مرتين بالأسبوع", 30), ("سجل وقتك في تمرين واحد كل أسبوع وحاول تكسره", 40), ("تحدي صديق مرة وحدة على الأقل", 30)],
  "١٠٠ قفزة نجمة بأقل وقت", "bolt"),
 ("العادات", "التمرين ساعة، والباقي ٢٣ ساعة. هالمستوى نرتب اليوم كله.",
  [("بدون سكر مضاف ١٤ يوم", 40), ("نوم وصحيان بنفس الوقت ١٤ يوم", 30), ("حضّر أكلك يومين بالأسبوع", 30)],
  "٢١ يوم بدون مشروبات غازية", "repeat"),
 ("التحدي", "صرت أقوى من أول. حان وقت تجرب حدودك.",
  [("تمرن ٤ أيام بالأسبوع لمدة أسبوعين", 40), ("جرّب الطريق الصعب في «اختر طريقك»", 30), ("زد وزن في تمرينين", 30)],
  "٣ جولات: ٢٠ سكوات، ١٥ لنجز، ١٠ ضغط، ٣٠ ث بلانك", "flame"),
 ("القمة", "كل اللي سويته يوصل هنا. ركز على أداء صحيح وأثقل شوي.",
  [("سجل أفضل رقم لك في ٣ تمارين", 40), ("ولا أسبوع بدون تلوين الظهر", 30), ("بروتين كافي ٢٠ يوم", 30)],
  "أثقل وزن ترفعه بأداء صحيح في السكوات", "mountain"),
 ("النسخة الجديدة", "آخر مستوى. مو نهاية، بداية سنة ثانية بنسخة أقوى منك.",
  [("أعد كل تحديات المستويات وقارن", 40), ("قياسات وصور آخر السنة", 30), ("افتح رسالتك القديمة", 30)],
  "أعد تحدي المستوى ١ وشوف الفرق", "star"),
]
assert all(sum(p for _, p in q) == 100 for _, _, q, _, _ in LEVELS)
WEEKS = [5 if i in (0, 3, 6, 9) else 4 for i in range(12)]  # 52 weeks
assert sum(WEEKS) == 52

ICON = {
 "trend": '<path d="M3 20 L9 13 L13 16 L22 6"/><path d="M17 6 H22 V11"/>',
 "anchor": '<circle cx="13" cy="5" r="2.5"/><path d="M13 7.5 V22 M6 14 C6 19 9 22 13 22 C17 22 20 19 20 14 M9 11 H17"/>',
 "dumbbell": '<path d="M7 13 H19 M4 9 V17 M7 7 V19 M19 7 V19 M22 9 V17"/>',
 "scale": '<path d="M13 4 V22 M7 22 H19 M5 8 H21 M5 8 L2 15 H8 Z M21 8 L18 15 H24 Z"/>',
 "pulse": '<path d="M2 13 H7 L9 8 L13 19 L16 10 L18 13 H24"/>',
 "half": '<circle cx="13" cy="13" r="9"/><path d="M13 4 V22 M13 4 A9 9 0 0 1 13 22" fill="#E8602C"/>',
 "wave": '<path d="M2 10 C6 6 9 14 13 10 S20 6 24 10 M2 17 C6 13 9 21 13 17 S20 13 24 17"/>',
 "bolt": '<path d="M14 2 L5 15 H12 L10 24 L21 10 H14 Z"/>',
 "repeat": '<path d="M5 11 A8 8 0 0 1 19 7 L21 5 V11 H15 M21 15 A8 8 0 0 1 7 19 L5 21 V15 H11"/>',
 "flame": '<path d="M13 23 C8 23 5 19.5 5 15.5 C5 11 9 9 9 4 C12 6 13 9 13 11 C14 9.5 15 9 16 7 C19 10 21 12.5 21 15.5 C21 19.5 18 23 13 23 Z"/>',
 "mountain": '<path d="M2 22 L10 8 L14 14 L17 10 L24 22 Z M17 10 V4 L21 5.5 L17 7"/>',
 "star": '<path d="M13 3 L16 10 L23.5 10.5 L17.8 15.3 L19.6 22.7 L13 18.8 L6.4 22.7 L8.2 15.3 L2.5 10.5 L10 10 Z"/>',
}
def icon(name, color="#E8602C", w=1.3):
    return f'<svg viewBox="0 0 26 26"><g fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{ICON[name]}</g></svg>'

# ---------------- page plan ----------------
plan = []  # (id, builder)
def add(pid, fn): plan.append((pid, fn))

def week_of(lv):  # first week number of level lv (0-based)
    return sum(WEEKS[:lv]) + 1

def F(label, n):
    return f'<div class="ft"><span>زهراء فت · خريطة جسمك</span><span>{label} · {ar(n)}</span></div>'
def NAV(dark=False):
    return '<div class="nav"><a href="#toc">الفهرس</a><a href="#map">الخريطة</a></div>'

P = {}  # id -> page number (filled after plan)

def pg_cover(n): return cover().replace('<section class="pg dark" style="padding:0">', '<section class="pg dark" id="cover" style="padding:0">', 1)

def pg_how(n):
    steps = [("١", "كل أسبوع", "بعد كل تمرين لوّن العضلات اللي اشتغلت في صفحة الأسبوع."),
             ("٢", "كل مستوى", "خلص المهمات واجمع ١٠٠ نقطة، وجرّب التحدي أول المستوى وآخره."),
             ("٣", "آخر المستوى", "جاوب «اختر طريقك» وروح للصفحة اللي تناسب وضعك."),
             ("٤", "الجائزة", "امسح كود الظرف المختوم: فيديو من المدربة وكود خصم."),
             ("٥", "الخريطة", "لوّن دائرة الأسبوع في خريطة السنة."),
             ("٦", "لما تخرب الخطة", "روح لصفحة الإنقاذ أو بطاقات الطوارئ، ولا توقف.")]
    return f'''<section class="pg" id="how">{NAV()}
<span class="tag">قبل ما تبدأ</span><h1>كيف تلعبها؟</h1>
<div class="sub">هذا مو دفتر تكتب فيه وبس. هذي لعبة مدتها سنة، والجائزة جسمك.</div>
<div class="how">{''.join(f'<div><i>{a}</i><b>{b}</b>{c}</div>' for a,b,c in steps)}</div>
<h2>اللي تحتاجه</h2>
<div class="chips">{''.join(f'<span class="chip"><i></i>{x}</span>' for x in ["ألوان: فاتح ووسط وغامق","قلم","شريط قياس","جوالك للكود"])}</div>
<div class="sub" style="margin-top:4mm;font-size:7pt">على الآيباد: كل رقم صفحة وزر في الدفتر تقدر تضغط عليه وينقلك.</div>
{F("البداية", n)}</section>'''

def pg_toc(n):
    lv = "".join(f'<a href="#lv{i+1}"><span class="n">{ar(i+1)}</span>{LEVELS[i][0]}<small>ص{ar(P[f"lv{i+1}"])}</small></a>' for i in range(12))
    extra = [("start","بداية الرحلة"),("map","خريطة السنة"),("letter","رسالة لك بعد سنة"),("rescue","صفحة الإنقاذ"),("bonus","التحدي الإضافي"),
             ("forgot","العضلة المنسية"),("cards","بطاقات الطوارئ"),("dice","ارمِ الزهر"),("badges","شارات المستويات"),("poster","لوحة السنة"),("final","قياسات آخر السنة"),("cert","شهادة الإتمام")]
    ex = "".join(f'<a href="#{k}"><span>{t}</span><span>{ar(P[k])}</span></a>' for k, t in extra)
    return f'''<section class="pg" id="toc"><span class="tag">الفهرس</span><h1>١٢ مستوى</h1>
<div class="toc">{lv}</div><h2>صفحات مهمة</h2><div class="toc2">{ex}</div>{F("الفهرس", n)}</section>'''

meas = ["الوزن", "الخصر", "الورك", "الصدر", "الذراع", "الفخذ"]
def pg_start(n):
    return f'''<section class="pg" id="start">{NAV()}
<span class="tag">قبل ما تبدأ</span><h1>بداية الرحلة</h1>
<div class="sub">اكتبها بصدق، هذي الصفحة بترجع لها بعد سنة.</div>
<h2>هدفي الأساسي</h2>
<div class="chips">{''.join(f'<span class="chip"><i></i>{g}</span>' for g in ["نزول وزن","بناء عضل","شد وتنسيق","لياقة وتحمل","صحة عامة"])}</div>
<h2>ليش أبدأ الحين؟</h2><div class="ln"></div><div class="ln"></div>
<h2>قياساتي</h2>
<table><tr><th>القياس</th><th>البداية</th><th>نص الطريق</th><th>آخر السنة</th></tr>
{''.join(f'<tr><td class="k">{m}</td><td></td><td></td><td></td></tr>' for m in meas)}</table>
<h2>تحدياتي قبل لا أبدأ</h2>
<table><tr><th>التحدي</th><th>أول يوم</th></tr>
{''.join(f'<tr><td class="k">{t}</td><td></td></tr>' for t in ["سكوات بدون توقف","بلانك (ثواني)","ضغط بدون توقف"])}</table>
<div class="sub" style="margin-top:3mm">📸 صورة البداية: صوّر نفسك من قدام ومن الجنب، وخلها في ألبوم اسمه «خريطة جسمك».</div>
{F("البداية", n)}</section>'''

def pg_map(n):
    m = ns["year_map"]()
    # link each camp to its level page
    for i in range(12, 0, -1):
        pass
    return f'''<section class="pg" id="map"><div class="nav"><a href="#toc">الفهرس</a></div>
<span class="tag">خريطة السنة</span><h1>٥٢ أسبوع، ١٢ مستوى</h1>
<div class="sub">كل أسبوع تخلص تمارينه، لوّن دائرته. الدوائر الكحلية بدايات المستويات.</div>
{m.replace("height:150mm","height:140mm")}
<div class="legend"><span><b style="background:#E8602C"></b>أسبوع كامل</span><span><b style="background:#FBC9B3"></b>أسبوع ناقص</span><span><b></b>ما تمرنت</span></div>
<div class="wk-strip" style="flex-wrap:wrap">روح للمستوى: {''.join(f'<a href="#lv{i}">{ar(i)}</a>' for i in range(1,13))}</div>
{F("الخريطة", n)}</section>'''

def pg_letter(n):
    return ns["letterpage"]().replace('<section class="pg">', '<section class="pg" id="letter">' + NAV(), 1).replace(ns["footer"]("الرسالة", 5), F("الرسالة", n))

def pg_level(i):
    name, intro, quests, boss, ic = LEVELS[i]
    w0 = week_of(i); wn = w0 + WEEKS[i] - 1
    def b(n):
        return f'''<section class="pg" id="lv{i+1}">{NAV()}
<div class="lvhero">{icon(ic)}<div class="k">المستوى {ar(i+1)} من ١٢ · الأسابيع {ar(w0)}–{ar(wn)}</div><div class="nm">{name}</div><p>{intro}</p></div>
<h2>مهمات المستوى</h2>
{''.join(f'<div class="quest"><i></i><span>{q}</span><em>+{ar(p)}</em></div>' for q, p in quests)}
<h2>عدّاد النقاط</h2>
<div class="xp">{''.join(f'<span>{ar(k*5)}</span>' for k in range(1, 21))}</div>
<div class="boss"><small>تحدي نهاية المستوى</small><div style="font-size:{11 if len(boss)<30 else 9}pt">{boss}</div>
<p>أول يوم: ........ &nbsp;&nbsp; آخر يوم: ........</p></div>
<div class="wk-strip">أسابيع المستوى: {''.join(f'<a href="#w{w}">{ar(w)}</a>' for w in range(w0, wn+1))}<a href="#path{i+1}" style="margin-right:auto">اختر طريقك</a><a href="#gift{i+1}">الجائزة</a></div>
{F(f"المستوى {ar(i+1)}", n)}</section>'''
    return b

DAYS = ["سبت","أحد","إثنين","ثلاثاء","أربعاء","خميس","جمعة"]
def pg_week(w, lv):
    def b(n):
        s = 1.18
        return f'''<section class="pg" id="w{w}">{NAV()}
<span class="tag">الأسبوع {ar(w)} · المستوى {ar(lv+1)}</span><h1>لوّن اللي تمرنته</h1>
<div class="bodies">
<figure><svg viewBox="0 0 68 136" style="width:40mm">{body_front(34, 4, s)}</svg><figcaption>من قدام</figcaption></figure>
<figure><svg viewBox="0 0 68 136" style="width:40mm">{body_back(34, 4, s)}</svg><figcaption>من ورا</figcaption></figure></div>
<div class="legend" style="margin-top:1mm"><span><b style="background:#FBC9B3"></b>١–٤ مجموعات</span><span><b style="background:#F28A5F"></b>٥–٩</span><span><b style="background:#E8602C"></b>١٠ وأكثر</span></div>
<h2>أيام التمرين</h2>
<table><tr>{''.join(f'<th>{d}</th>' for d in DAYS)}</tr><tr>{'<td style="height:10mm"></td>'*7}</tr></table>
<div class="g2" style="margin-top:3mm">
<div><div class="lbl">ميزان الأسبوع</div><div class="gauge"><span>دفع</span><div class="bar"></div><span>سحب</span></div></div>
<div><div class="lbl">أكواب الماء (متوسط اليوم)</div><div class="cups" style="gap:1.2mm">{'<span class="cup" style="width:5mm;height:6.5mm"></span>'*8}</div></div></div>
<div class="g2" style="margin-top:3mm">
<div><div class="lbl">أحسن لحظة هالأسبوع</div><div class="box" style="height:10mm"></div></div>
<div><div class="lbl">نقاط هالأسبوع</div><div class="box" style="height:10mm"></div></div></div>
{F(f"الأسبوع {ar(w)}", n)}</section>'''
    return b

SECOND = [("وش العضلة اللي ما لونتها ولا مرة؟", "forgot", "«العضلة المنسية»"),
          ("كم ليلة نمت ٧ ساعات؟ أقل من النص؟", "rescue", "«صفحة الإنقاذ» قسم النوم"),
          ("خلصت التحدي قبل آخر المستوى؟", "bonus", "«التحدي الإضافي»")]
def pg_path(i):
    def b(n):
        nxt = f"lv{i+2}" if i < 11 else "final"
        nxt_t = f"المستوى {ar(i+2)}" if i < 11 else "قياسات آخر السنة"
        q, k, t = SECOND[i % 3]
        return f'''<section class="pg" id="path{i+1}">{NAV()}
<span class="tag">نهاية المستوى {ar(i+1)}</span><h1>اختر طريقك</h1>
<div class="sub">الدفتر يتغير على حسب وضعك. جاوب بصدق، واضغط على الصفحة أو روح لها.</div>
<div class="flow"><div class="q">متوسط أيام تمرينك بالأسبوع في هالمستوى؟</div><div class="arrow"></div><div class="hline"></div>
<div class="branches" style="margin-top:6mm">
<a class="br" href="#rescue"><div class="h">٠–١ يوم</div>صار شي ووقفت؟ عادي، كلنا نمر فيها.<div class="go">صفحة الإنقاذ ← ص{ar(P["rescue"])}</div></a>
<a class="br" href="#gift{i+1}"><div class="h">٢–٣ أيام</div>ماشي صح. افتح جائزتك وكمّل.<div class="go">الجائزة ← ص{ar(P[f"gift{i+1}"])}</div></a>
<a class="br" href="#bonus"><div class="h">٤ وأكثر</div>طاقتك عالية؟ جرب الطريق الصعب.<div class="go">التحدي الإضافي ← ص{ar(P["bonus"])}</div></a>
</div></div>
<div class="flow" style="margin-top:9mm"><div class="q">{q}</div><div class="arrow"></div>
<a class="box" href="#{k}" style="width:100%;font-size:8pt;line-height:1.9;display:block">اكتب جوابك: ............................... &nbsp; وروح لـ<b style="color:#E8602C">{t}</b> ص{ar(P[k])}</a></div>
<h2>كم نقطة جمعت؟</h2>
<div class="g2"><div class="box" style="height:12mm"></div><a class="box" href="#{nxt}" style="height:12mm;display:flex;align-items:center;justify-content:center;font-size:8pt;font-weight:700">بعدها: {nxt_t} ←</a></div>
{F(f"المستوى {ar(i+1)}", n)}</section>'''
    return b

def pg_gift(i):
    def b(n):
        pct = [5,5,10,10,10,15,15,15,20,20,25,30][i]
        return f'''<section class="pg" id="gift{i+1}">{NAV()}
<span class="tag">مختوم · المستوى {ar(i+1)}</span><h1>جائزة {LEVELS[i][0]}</h1>
<div class="sub">لا تمسح الكود إلا بعد ما تخلص مهمات المستوى وتلوّن شارته.</div>
<div class="env"><div class="flap"></div><div class="wax">افتحه<br>بعد<br>المستوى {ar(i+1)}</div>
<div class="qr">{qr_svg(f"https://zahraafit.com/?level={i+1}")}</div>
<div class="txt">ورا هالكود <b>رسالة فيديو من المدربة</b>{' عن المستوى ' + ar(i+2) if i < 11 else ' لآخر السنة'}، و<b>كود خصم {ar(pct)}٪</b> على جدولك الجاي.</div></div>
<div style="display:flex;gap:3mm;align-items:center;margin-top:5mm;font-size:8pt">
<div class="badge" style="width:24mm;flex:none">{icon(LEVELS[i][4], "#101B34", 1)}<b>{LEVELS[i][0]}</b></div>
<span>خلصت المستوى؟ لوّن الشارة واكتب التاريخ: ...../...../.....<br><span style="color:#6B7280;font-size:7pt">وتقدر تقص الشارة من صفحة الشارات ص{ar(P["badges"])}.</span></span></div>
<div class="sub" style="margin-top:4mm;font-size:6.5pt">الكود في هالنسخة مؤقت ويودي للمتجر.</div>
{F(f"المستوى {ar(i+1)}", n)}</section>'''
    return b

def pg_rescue(n):
    return f'''<section class="pg" id="rescue">{NAV()}
<span class="tag">صفحة الإنقاذ</span><h1>وقفت؟ ارجع من هنا</h1>
<div class="sub">التوقف جزء من الطريق. المهم ترجع بسرعة، مو ترجع مثالي.</div>
<h2>خطة الرجوع (٧ أيام)</h2>
<table><tr><th>اليوم</th><th>المطلوب بس</th><th>✓</th></tr>
{''.join(f'<tr><td class="k">{ar(d)}</td><td>{t}</td><td style="width:10mm"></td></tr>' for d,t in enumerate(["امشِ ١٥ دقيقة","تمرين ١٠ دقايق من بطاقة «ما عندي وقت»","امشِ ٢٠ دقيقة واشرب ٨ أكواب","تمرين كامل بنص الأوزان","راحة ونوم بدري","تمرين كامل","لوّن خريطة الأسبوع وارجع للمستوى"],1))}</table>
<h2>ليش وقفت؟</h2>
<div class="chips">{''.join(f'<span class="chip"><i></i>{x}</span>' for x in ["ضغط ووقت","سفر","تعب أو مرض","ملل","ما شفت نتيجة"])}</div>
<h2>النوم</h2><div class="sub">نم وصحّ بنفس الوقت ٥ أيام، وبعّد الجوال قبل النوم بنص ساعة. النوم القليل يرفع الجوع ويقلل طاقتك للتمرين.</div>
<div class="box" style="margin-top:3mm;font-size:8pt">برجع للمستوى ...... الأسبوع ...... &nbsp; وأول تمرين بيكون يوم ............</div>
{F("الإنقاذ", n)}</section>'''

def pg_bonus(n):
    rows = [("سكوات بأوزان أو حقيبة", "٤×١٢"), ("ضغط بطيء (٣ ثواني نزول)", "٣×٨"), ("لنجز ماشي", "٣×٢٠ خطوة"), ("صعود درج سريع", "٥ دقايق"), ("بلانك جانبي", "٣×٣٠ ث لكل جهة")]
    return f'''<section class="pg" id="bonus">{NAV()}
<span class="tag">التحدي الإضافي</span><h1>الطريق الصعب</h1>
<div class="sub">لأصحاب ٤ أيام وأكثر. أضف هالتمرين يوم بالأسبوع، وكل مرة تخلصه ترسم نجمة.</div>
<table style="margin-top:3mm"><tr><th>التمرين</th><th>المطلوب</th><th>١</th><th>٢</th><th>٣</th><th>٤</th></tr>
{''.join(f'<tr><td class="k">{a}</td><td>{b}</td><td></td><td></td><td></td><td></td></tr>' for a,b in rows)}</table>
<h2>نجومك</h2><div class="stars" style="font-size:20pt">☆☆☆☆☆☆☆☆☆☆☆☆</div>
<div class="boss" style="margin-top:5mm"><small>انتبه</small><div style="font-size:10pt">الأداء الصحيح أهم من الصعوبة</div><p>إذا حسيت بألم غير تعب العضلة، وقف وارجع للطريق العادي.</p></div>
{F("التحدي الإضافي", n)}</section>'''

def pg_forgot(n):
    groups = [("الظهر", ["سحب بالمطاط أو الحبل", "تجديف بقارورة أو دمبل", "سوبرمان على الأرض"]),
              ("المؤخرة", ["جسر المؤخرة", "ركلة للخلف على الأربع", "سكوات واسع"]),
              ("الكتف", ["رفع جانبي بقوارير", "ضغط كتف", "مشي الدب"]),
              ("البطن", ["بلانك", "دراجة بالأرض", "رفع رجول"]),
              ("الفخذ الخلفي", ["رومانيان ديدلفت", "جسر برجل وحدة", "سحب بالمنشفة على الأرض"]),
              ("الساق", ["رفع على أطراف الأصابع", "قفز حبل", "مشي على الأطراف"])]
    return f'''<section class="pg" id="forgot">{NAV()}
<span class="tag">العضلة المنسية</span><h1>رجّعها للخريطة</h1>
<div class="sub">لقيت عضلة ما لونتها؟ اختار تمرين لها وأضفه الأسبوع الجاي.</div>
<div class="g2" style="margin-top:3mm">{''.join(f'<div class="box" style="font-size:7.5pt;line-height:1.8"><b style="font-size:9pt">{g}</b><br>{"<br>".join("○ "+x for x in xs)}</div>' for g,xs in groups)}</div>
<h2>وعد الأسبوع الجاي</h2><div class="box" style="font-size:8pt">بضيف تمرين ............................ يوم ............</div>
{F("العضلة المنسية", n)}</section>'''

def pg_from_gen3(name, pid, label):
    src_html = (HERE / "planner3.html").read_text(encoding="utf-8")
    body = src_html.split("<body>", 1)[1]
    secs = body.split("<section ")
    def b(n):
        for s in secs:
            if name in s:
                html = "<section " + s.split("</section>")[0] + "</section>"
                html = html.replace('<section class="pg">', f'<section class="pg" id="{pid}">' + NAV(), 1)
                import re
                html = re.sub(r'<div class="ft">.*?</div>', F(label, n).replace("\\", ""), html, count=1, flags=re.S)
                return html
        raise SystemExit("missing " + name)
    return b

def pg_badges(n):
    return f'''<section class="pg" id="badges">{NAV()}
<span class="tag">شارات المستويات</span><h1>اجمعها كلها</h1>
<div class="sub">لوّن الشارة لما تخلص المستوى. تقدر تقصها وتلصقها، أو تحطها ملصق في GoodNotes.</div>
<div class="badges">{''.join(f'<div class="badge">{icon(LEVELS[i][4], "#101B34", 1)}<b>{LEVELS[i][0]}</b><span style="color:#9AA1AD">{ar(i+1)}</span></div>' for i in range(12))}</div>
{F("الشارات", n)}</section>'''

def pg_poster(n):
    s = .72
    return f'''<section class="pg" id="poster">{NAV()}
<span class="tag">لوحة السنة</span><h1>سنتك على جسمك</h1>
<div class="sub">آخر كل مستوى لوّن الجسم الصغير بالعضلات اللي ركزت عليها. آخر السنة صوّر الصفحة.. هذي سنتك.</div>
<div class="minis">{''.join(f'<figure><svg viewBox="0 0 68 136">{body_front(34, 6, 1.18)}</svg>{LEVELS[i][0]}</figure>' for i in range(12))}</div>
{F("لوحة السنة", n)}</section>'''

def pg_final(n):
    return f'''<section class="pg" id="final">{NAV()}
<span class="tag">الأسبوع ٥٢</span><h1>شوف وين وصلت</h1>
<h2>القياسات</h2>
<table><tr><th>القياس</th><th>البداية ص{ar(P["start"])}</th><th>الحين</th><th>الفرق</th></tr>
{''.join(f'<tr><td class="k">{m}</td><td></td><td></td><td></td></tr>' for m in meas)}</table>
<h2>التحديات</h2>
<table><tr><th>التحدي</th><th>أول يوم</th><th>الحين</th></tr>
{''.join(f'<tr><td class="k">{t}</td><td></td><td></td></tr>' for t in ["سكوات بدون توقف","بلانك (ثواني)","ضغط بدون توقف"])}</table>
<h2>صورة النهاية</h2><div class="g2"><div class="photo" style="height:28mm">من قدام</div><div class="photo" style="height:28mm">من الجنب</div></div>
<div class="wk-strip" style="margin-top:4mm"><a href="#letter">افتح رسالتك ص{ar(P["letter"])}</a><a href="#cert">شهادتك ص{ar(P["cert"])}</a></div>
{F("النهاية", n)}</section>'''

def pg_cert(n):
    return f'''<section class="pg" id="cert">{NAV()}
<div class="cert"><h3>ZAHRAA FITNESS</h3><div class="big2">شهادة إتمام</div>
<p style="margin-top:4mm">نشهد إن</p><div class="who"></div>
<p>خلص ٥٢ أسبوع و١٢ مستوى من «خريطة جسمك»،<br>ولوّن سنته كاملة بالتعب والالتزام.</p>
<div style="display:flex;justify-content:center;gap:5mm;margin-top:8mm">{''.join(f'<div style="width:9mm">{icon(LEVELS[i][4], "#E8602C", 1.1)}</div>' for i in (0,5,11))}</div>
<p style="margin-top:8mm">التاريخ: ...../...../..... </p></div>
{F("الشهادة", n)}</section>'''

# ---- assemble plan ----
add("cover", lambda n: pg_cover(n))
add("how", pg_how); add("toc", pg_toc); add("start", pg_start); add("map", pg_map); add("letter", pg_letter)
w = 1
for i in range(12):
    add(f"lv{i+1}", pg_level(i))
    for _ in range(WEEKS[i]):
        add(f"w{w}", pg_week(w, i)); w += 1
    add(f"path{i+1}", pg_path(i))
    add(f"gift{i+1}", pg_gift(i))
add("rescue", pg_rescue); add("bonus", pg_bonus); add("forgot", pg_forgot)
add("cards", pg_from_gen3("بطاقات الطوارئ", "cards", "الطوارئ"))
add("dice", pg_from_gen3("ارمِ الزهر", "dice", "تمرين الحظ"))
add("badges", pg_badges); add("poster", pg_poster); add("final", pg_final); add("cert", pg_cert)

for k, (pid, _) in enumerate(plan, 1): P[pid] = k
pages = [fn(P[pid]) for pid, fn in plan]
html = f'<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><style>{css}</style><body>{"".join(pages)}</body></html>'
(HERE / "full.html").write_text(html, encoding="utf-8")
print("pages", len(pages))
