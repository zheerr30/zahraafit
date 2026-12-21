#!/usr/bin/env python3
"""Concept 2 add-ons: secret reward, choose-your-path, rescue cards, dice workout."""
import io, pathlib, segno

HERE = pathlib.Path(__file__).parent
AR = "٠١٢٣٤٥٦٧٨٩"
def ar(n): return "".join(AR[int(c)] if c.isdigit() else c for c in str(n))

src = open(HERE / "gen2.py", encoding="utf-8").read()
ns = {"__file__": str(HERE / "gen2.py")}
exec(compile(src.split("html = f'<!doctype")[0], "gen2", "exec"), ns)
css = ns["css"]

css += """
.env{position:relative;margin-top:5mm;height:84mm;border-radius:4mm;background:#101B34;overflow:hidden}
.env .flap{position:absolute;inset:0 0 auto 0;height:46mm;background:#16234A;clip-path:polygon(0 0,100% 0,50% 100%)}
.env .wax{position:absolute;left:50%;top:38mm;transform:translate(-50%,-50%);width:22mm;height:22mm;border-radius:50%;background:#E8602C;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:8pt;text-align:center;line-height:1.25;box-shadow:0 0 0 1.2mm rgba(232,96,44,.35)}
.env .qr{position:absolute;bottom:6mm;right:6mm;background:#fff;border-radius:2.5mm;padding:2mm;width:27mm;height:27mm}
.env .qr svg{width:100%;height:100%}
.env .txt{position:absolute;bottom:7mm;left:7mm;right:38mm;color:#fff;font-size:8pt;line-height:1.75}
.env .txt b{color:#E8602C}
.perks{display:grid;grid-template-columns:1fr 1fr 1fr;gap:2.5mm;margin-top:3mm}
.perks div{border:.3mm solid #E4E7EC;border-radius:3mm;padding:3mm 2mm;text-align:center;font-size:7.5pt;color:#6B7280}
.perks b{display:block;font-size:12pt;color:#101B34;margin-bottom:1mm}
.flow{display:flex;flex-direction:column;align-items:center;gap:0;margin-top:4mm}
.q{background:#101B34;color:#fff;border-radius:3mm;padding:3mm 6mm;font-weight:700;font-size:10pt}
.arrow{width:.4mm;height:6mm;background:#101B34}
.branches{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;width:100%}
.br{border:.35mm solid #101B34;border-radius:3mm;padding:3mm;font-size:7.5pt;text-align:center;position:relative}
.br .h{font-weight:700;font-size:9pt;margin-bottom:1mm}
.br .go{margin-top:2.5mm;background:#FDF0EB;color:#E8602C;border-radius:10mm;padding:1mm 2mm;font-weight:700;font-size:7.5pt}
.br:before{content:"";position:absolute;top:-6.4mm;left:50%;width:.4mm;height:6mm;background:#101B34}
.hline{height:.4mm;background:#101B34;width:68%}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:3.5mm;margin-top:4mm}
.card{border:.35mm dashed #9AA1AD;border-radius:3.5mm;padding:3.5mm;height:52mm;position:relative;font-size:7.5pt;line-height:1.6}
.card .ic{font-size:15pt}
.card .t{font-weight:700;font-size:10pt;margin:1mm 0}
.card ol{padding-right:4mm;color:#374151}
.card .cut{position:absolute;top:-2.6mm;left:3mm;background:#fff;padding:0 1mm;font-size:7pt;color:#9AA1AD}
.dice{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin-top:3mm}
.die{border:.35mm solid #E4E7EC;border-radius:3mm;padding:3mm;display:flex;gap:2.5mm;align-items:center;font-size:8pt}
.die svg{width:11mm;height:11mm;flex:none}
.die b{display:block;font-size:8.5pt}
.die span{color:#6B7280;font-size:7pt}
"""

def footer(label, n):
    return f'<div class="ft"><span>زهراء فت · خريطة جسمك</span><span>{label} · {ar(n)}</span></div>'

def qr_svg(url):
    b = io.BytesIO(); segno.make(url, error="m").save(b, kind="svg", border=0, dark="#101B34", xmldecl=False, svgns=True)
    import re
    v = b.getvalue().decode()
    w = re.search(r'width="(\d+)"', v).group(1); h = re.search(r'height="(\d+)"', v).group(1)
    return re.sub(r'<svg ', f'<svg viewBox="0 0 {w} {h}" ', re.sub(r' (width|height)="\d+"', '', v, count=2), count=1)

reward = f'''<section class="pg">
<span class="tag">مختوم · المستوى ١</span><h1>جائزتك مقفلة</h1>
<div class="sub">لا تمسح الكود إلا بعد ما تخلص مهمات المستوى وتلوّن شارته.</div>
<div class="env"><div class="flap"></div><div class="wax">افتحه<br>بعد<br>المستوى</div>
<div class="qr">{qr_svg("https://zahraafit.com/")}</div>
<div class="txt">ورا هالكود <b>رسالة فيديو من المدربة</b> تشرح لك وش جاي في المستوى ٢، و<b>كود خصم</b> لجدولك الجاي.</div></div>
<h2>كل مستوى يفتح لك شي</h2>
<div class="perks"><div><b>١٢</b>فيديو من المدربة</div><div><b>١٢</b>كود خصم يزيد كل مستوى</div><div><b>٤</b>تمارين سرية بمستويات متقدمة</div></div>
<div class="sub" style="margin-top:3mm;font-size:7pt">الكود اللي هنا مؤقت في النموذج، يودي للصفحة الرئيسية.</div>
{footer("المستوى ١", 6)}</section>'''

path = f'''<section class="pg">
<span class="tag">نهاية الأسبوع ٤</span><h1>اختر طريقك</h1>
<div class="sub">الدفتر يتغير على حسب أسبوعك. جاوب بصدق، وروح للصفحة اللي يقولك عليها.</div>
<div class="flow"><div class="q">كم يوم تمرنت هالأسبوع؟</div><div class="arrow"></div><div class="hline"></div>
<div class="branches" style="margin-top:6mm">
<div class="br"><div class="h">٠–١ يوم</div>صار شي ووقفت؟ عادي، كلنا نمر فيها.<div class="go">صفحة الإنقاذ ← ص٢٠</div></div>
<div class="br"><div class="h">٢–٣ أيام</div>ماشي صح. كمّل بنفس الريتم.<div class="go">الأسبوع ٥ ← ص٢٢</div></div>
<div class="br"><div class="h">٤ أيام وأكثر</div>طاقتك عالية؟ جرب الطريق الصعب.<div class="go">التحدي الإضافي ← ص٢٤</div></div>
</div></div>
<div class="flow" style="margin-top:9mm"><div class="q">وش العضلة اللي ما لونتها ولا مرة؟</div><div class="arrow"></div>
<div class="box" style="width:100%;font-size:8pt;line-height:1.9">اكتبها هنا: ............................... &nbsp; وروح لصفحة <b style="color:#E8602C">«العضلة المنسية»</b> ص٢٦، فيها ٣ تمارين لها تضيفها الأسبوع الجاي.</div></div>
{footer("الأسبوع ٤", 7)}</section>'''

cards = [("⏱", "ما عندي وقت", ["٢٠ سكوات", "١٠ ضغط على الركبة", "٣٠ ثانية بلانك", "كرر ٣ مرات، خلصت في ١٠ دقايق"]),
         ("✈", "مسافر", ["تمرن في الغرفة: ٣ جولات", "مشي ٨٠٠٠ خطوة", "اختار بروتين في كل وجبة", "لا تعوض بعدين، كمّل عادي"]),
         ("🍽", "عزومة اليوم", ["ابدأ بالبروتين والسلطة", "نص الصحن خضار", "حلا؟ قطعة وحدة بدون ذنب", "بكرة ترجع لجدولك عادي"]),
         ("☁", "مالي خلق", ["البس ملابس التمرين بس", "تمرن ٥ دقايق، وبعدها قرر", "غالبًا بتكمل", "وإذا ما كملت، ٥ دقايق أحسن من صفر"])]
cards_html = "".join(f'<div class="card"><span class="cut">✂ قص هنا</span><div class="ic">{i}</div><div class="t">{t}</div><ol>{"".join(f"<li>{x}</li>" for x in xs)}</ol></div>' for i, t, xs in cards)
rescue = f'''<section class="pg">
<span class="tag">بطاقات الطوارئ</span><h1>لما الخطة تخرب</h1>
<div class="sub">اطبعها وقصها وخلها في محفظتك أو شنطة النادي. أو صورها وخلها خلفية لجوالك.</div>
<div class="cards">{cards_html}</div>
{footer("الطوارئ", 20)}</section>'''

def die(n):
    pos = {1:[(15,15)],2:[(9,9),(21,21)],3:[(8,8),(15,15),(22,22)],4:[(9,9),(21,9),(9,21),(21,21)],
           5:[(8,8),(22,8),(15,15),(8,22),(22,22)],6:[(9,8),(21,8),(9,15),(21,15),(9,22),(21,22)]}[n]
    return f'<svg viewBox="0 0 30 30"><rect x="1" y="1" width="28" height="28" rx="6" fill="#fff" stroke="#101B34" stroke-width="1.2"/>{"".join(f"<circle cx=\"{x}\" cy=\"{y}\" r=\"2.6\" fill=\"#E8602C\"/>" for x,y in pos)}</svg>'
moves = [("سكوات", "١٥ مرة"), ("ضغط", "١٠ مرات"), ("لنجز", "١٢ لكل رجل"), ("بلانك", "٤٠ ثانية"), ("جسر المؤخرة", "١٥ مرة"), ("قفز نجمة", "٣٠ مرة")]
dice = f'''<section class="pg">
<span class="tag">تمرين الحظ</span><h1>ارمِ الزهر</h1>
<div class="sub">مليت من نفس الجدول؟ ارمِ زهر (أو اطلب من جوالك رقم من ١ لـ٦) ٨ مرات، وسوِّ اللي يطلع لك.</div>
<div class="dice">{''.join(f'<div class="die">{die(i+1)}<div><b>{m}</b><span>{r}</span></div></div>' for i,(m,r) in enumerate(moves))}</div>
<h2>سجل رمياتك</h2>
<table><tr>{''.join(f'<th>{ar(i)}</th>' for i in range(1,9))}</tr><tr>{'<td style="height:12mm"></td>'*8}</tr></table>
<h2>تحدي الصديق</h2>
<div class="box" style="font-size:8pt;line-height:1.9">صور هالصفحة وأرسلها لصديق، وكل واحد يرمي ٨ مرات. اللي يخلص أول يكسب. اكتب هنا مين كسب: ...................</div>
<div class="g2" style="margin-top:4mm"><div><div class="lbl">وقتي</div><div class="box" style="height:10mm"></div></div><div><div class="lbl">وقت صديقي</div><div class="box" style="height:10mm"></div></div></div>
{footer("المستوى ١", 9)}</section>'''

html = f'<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><style>{css}</style><body>{reward}{path}{rescue}{dice}</body></html>'
(HERE / "planner3.html").write_text(html, encoding="utf-8")
print("ok")
