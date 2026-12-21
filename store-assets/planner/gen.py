#!/usr/bin/env python3
"""Build the sample fitness planner HTML (A5, RTL)."""
import pathlib

HERE = pathlib.Path(__file__).parent
AR = "٠١٢٣٤٥٦٧٨٩"
def ar(n): return "".join(AR[int(c)] if c.isdigit() else c for c in str(n))

css = """
@font-face{font-family:P;font-weight:400;src:url(fonts/ibm-plex-sans-arabic-arabic-400-normal.woff2)}
@font-face{font-family:P;font-weight:500;src:url(fonts/ibm-plex-sans-arabic-arabic-500-normal.woff2)}
@font-face{font-family:P;font-weight:700;src:url(fonts/ibm-plex-sans-arabic-arabic-700-normal.woff2)}
@font-face{font-family:P;font-weight:400;src:url(fonts/ibm-plex-sans-arabic-latin-400-normal.woff2);unicode-range:U+0000-00FF}
@font-face{font-family:P;font-weight:700;src:url(fonts/ibm-plex-sans-arabic-latin-700-normal.woff2);unicode-range:U+0000-00FF}
@page{size:148mm 210mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
:root{--n:#101B34;--o:#E8602C;--s:#FDF0EB;--l:#E4E7EC;--m:#6B7280}
body{font-family:P,sans-serif;color:var(--n);direction:rtl}
.pg{width:148mm;height:210mm;padding:12mm 11mm 10mm;position:relative;overflow:hidden;page-break-after:always;background:#fff}
.pg:last-child{page-break-after:auto}
.ft{position:absolute;bottom:6mm;left:11mm;right:11mm;display:flex;justify-content:space-between;font-size:7pt;color:var(--m)}
.tag{display:inline-block;background:var(--s);color:var(--o);font-weight:700;font-size:7.5pt;padding:1mm 3mm;border-radius:10mm;margin-bottom:2mm}
h1{font-size:20pt;font-weight:700;line-height:1.25}
h2{font-size:10.5pt;font-weight:700;margin:4.5mm 0 2mm;display:flex;align-items:center;gap:2mm}
h2:before{content:"";width:1.4mm;height:4mm;background:var(--o);border-radius:1mm}
.sub{font-size:8.5pt;color:var(--m);margin-top:1mm}
.ln{border-bottom:.25mm solid var(--l);height:7mm}
.box{border:.3mm solid var(--l);border-radius:3mm;padding:3mm}
table{width:100%;border-collapse:collapse;font-size:7.5pt}
th{background:var(--n);color:#fff;font-weight:500;padding:1.6mm 1mm}
th:first-child{border-radius:0 2mm 0 0}th:last-child{border-radius:2mm 0 0 0}
td{border:.25mm solid var(--l);height:6.6mm;padding:0 1.5mm}
td.k{background:#F7F8FA;font-weight:500;white-space:nowrap}
.chips{display:flex;flex-wrap:wrap;gap:2mm;font-size:8pt}
.chip{border:.3mm solid var(--l);border-radius:10mm;padding:1.2mm 3mm;display:flex;align-items:center;gap:1.5mm}
.chip i{width:3mm;height:3mm;border:.35mm solid var(--n);border-radius:.8mm;display:inline-block}
/* cover */
.cover{background:var(--n);color:#fff;padding:0}
.cover .in{position:absolute;inset:0;padding:16mm 13mm;display:flex;flex-direction:column}
.cover .brand{font-size:9pt;letter-spacing:.3mm;opacity:.8}
.cover h1{font-size:34pt;margin-top:auto;line-height:1.15}
.cover h1 b{color:var(--o)}
.cover p{font-size:10pt;opacity:.85;margin-top:3mm;line-height:1.7}
.cover .meta{display:flex;gap:3mm;margin-top:8mm}
.cover .meta span{border:.3mm solid rgba(255,255,255,.35);border-radius:10mm;padding:1.5mm 4mm;font-size:8pt}
.cover .own{margin-top:12mm;border-top:.3mm solid rgba(255,255,255,.3);padding-top:4mm;font-size:8.5pt;opacity:.8}
.rings{position:absolute;top:-30mm;left:-30mm;width:120mm;height:120mm}
/* month */
.mhead{background:var(--s);border-radius:4mm;padding:6mm 6mm 5mm;position:relative;overflow:hidden}
.mhead .num{font-size:44pt;font-weight:700;color:var(--o);line-height:1}
.mhead .th{font-size:13pt;font-weight:700;margin-top:1mm}
.mhead .q{font-size:8.5pt;color:var(--m);margin-top:2mm;line-height:1.7}
.mhead svg{position:absolute;left:5mm;top:5mm;width:26mm;height:26mm}
.hab td{height:5.4mm;padding:0;text-align:center;font-size:6pt;color:var(--m)}
.hab td.k{text-align:right;padding:0 1.5mm;font-size:7pt;color:var(--n)}
.hab th{font-size:6pt;padding:1mm 0}
/* daily */
.cups{display:flex;gap:2mm}
.cup{width:7mm;height:9mm;border:.35mm solid var(--n);border-radius:0 0 2mm 2mm;border-top-width:.6mm}
.scale{display:flex;gap:1.5mm}
.scale span{width:6.5mm;height:6.5mm;border:.3mm solid var(--l);border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:7pt;color:var(--m)}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:3mm}
.lbl{font-size:7.5pt;color:var(--m);margin-bottom:1.5mm}
.photo{border:.35mm dashed #C9CED6;border-radius:3mm;height:40mm;display:flex;align-items:flex-end;justify-content:center;padding-bottom:2mm;font-size:7.5pt;color:var(--m)}
.wk td{height:5.7mm}
.stars{font-size:14pt;color:#D5D9E0;letter-spacing:1.5mm}
"""

def footer(label, n):
    return f'<div class="ft"><span>زهراء فت · دفتر لياقتي</span><span>{label} · {ar(n)}</span></div>'

rings = '''<svg class="rings" viewBox="0 0 120 120"><g fill="none" stroke="#E8602C" stroke-width=".5" opacity=".55">
<circle cx="60" cy="60" r="20"/><circle cx="60" cy="60" r="32"/><circle cx="60" cy="60" r="44"/><circle cx="60" cy="60" r="56"/></g>
<path d="M60 4 A56 56 0 0 1 116 60" fill="none" stroke="#E8602C" stroke-width="2.2" stroke-linecap="round"/></svg>'''

cover = f'''<section class="pg cover">{rings}<div class="in">
<div class="brand">ZAHRAA FITNESS</div>
<h1>دفتر<br><b>لياقتي</b></h1>
<p>تمرينك، أكلك، نومك، وقياساتك.. في مكان واحد.<br>اكتب كل يوم، وشوف الفرق كل شهر.</p>
<div class="meta"><span>١٢ شهر</span><span>بدون تواريخ</span><span>ابدأ أي وقت</span></div>
<div class="own">هذا الدفتر يخص: ..............................................</div>
</div></section>'''

meas = ["الوزن", "الخصر", "الورك", "الصدر", "الذراع", "الفخذ"]
start = f'''<section class="pg">
<span class="tag">قبل ما تبدأ</span><h1>بداية الرحلة</h1>
<div class="sub">اكتبها بصدق، هذي الصفحة بترجع لها بعد سنة.</div>
<h2>هدفي الأساسي</h2>
<div class="chips">{''.join(f'<span class="chip"><i></i>{g}</span>' for g in ["نزول وزن","بناء عضل","شد وتنسيق","لياقة وتحمل","صحة عامة"])}</div>
<h2>ليش أبدأ الحين؟</h2>
<div class="ln"></div><div class="ln"></div><div class="ln"></div>
<h2>قياساتي</h2>
<table><tr><th>القياس</th><th>البداية</th><th>بعد ٣ شهور</th><th>بعد ٦ شهور</th><th>بعد سنة</th></tr>
{''.join(f'<tr><td class="k">{m}</td><td></td><td></td><td></td><td></td></tr>' for m in meas)}</table>
<h2>وعد لنفسي</h2>
<div class="box" style="height:20mm;font-size:8pt;color:var(--m)">أنا ملتزم/ـة إني ...</div>
{footer("البداية", 2)}</section>'''

habits = ["تمرين", "ماء ٨ أكواب", "نوم ٧ ساعات", "٨٠٠٠ خطوة", "بروتين كافي"]
days = 31
hab_head = "<tr><th style='width:22mm'>العادة</th>" + "".join(f"<th>{ar(d)}</th>" for d in range(1, days + 1)) + "</tr>"
hab_rows = "".join(f"<tr><td class='k'>{h}</td>" + "<td></td>" * days + "</tr>" for h in habits)
hab_rows += "<tr><td class='k' style='color:var(--m)'>..........</td>" + "<td></td>" * days + "</tr>"
icon = '''<svg viewBox="0 0 26 26"><g fill="none" stroke="#E8602C" stroke-width="1.2" stroke-linecap="round">
<path d="M3 20 L9 13 L13 16 L22 6"/><path d="M17 6 H22 V11"/></g></svg>'''
month = f'''<section class="pg">
<div class="mhead">{icon}<div class="num">الشهر ١</div><div class="th">البداية: خطوة صغيرة كل يوم</div>
<div class="q">ما تحتاج تكون مثالي، تحتاج تكون مستمر.<br>هالشهر ركز على عادة وحدة وثبتها.</div></div>
<h2>هدف الشهر</h2><div class="ln"></div><div class="ln"></div>
<h2>متتبع العادات</h2>
<div class="sub" style="margin:-1mm 0 2mm">ظلل المربع إذا سويتها.</div>
<table class="hab">{hab_head}{hab_rows}</table>
<div class="g2" style="margin-top:4mm">
<div><div class="lbl">الوزن أول الشهر</div><div class="box" style="height:11mm"></div></div>
<div><div class="lbl">مكافأتي إذا التزمت</div><div class="box" style="height:11mm"></div></div></div>
{footer("الشهر ١", 3)}</section>'''

wd = ["السبت","الأحد","الإثنين","الثلاثاء","الأربعاء","الخميس","الجمعة"]
rows = ""
for d in wd:
    rows += f"<tr><td class='k' rowspan='3' style='width:15mm'>{d}</td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td></tr>"
week = f'''<section class="pg">
<span class="tag">أسبوعي</span><h1>سجل التمارين</h1>
<div class="sub">الأسبوع: .......... &nbsp; من ...../..... إلى ...../.....</div>
<table class="wk" style="margin-top:3mm"><tr><th>اليوم</th><th style="width:34mm">التمرين</th><th>مجموعات × تكرار</th><th>الوزن</th><th>ملاحظة</th></tr>{rows}</table>
<div class="g2" style="margin-top:3mm">
<div><div class="lbl">أقوى تمرين هالأسبوع</div><div class="box" style="height:10mm"></div></div>
<div><div class="lbl">وش أزيد الأسبوع الجاي؟</div><div class="box" style="height:10mm"></div></div></div>
{footer("الشهر ١", 4)}</section>'''

meals = ["الفطور", "الغداء", "العشاء", "سناك"]
day = f'''<section class="pg">
<span class="tag">يومي</span><h1>يومي اليوم</h1>
<div class="sub">التاريخ: ...../...../..... &nbsp;&nbsp; اليوم: ..........</div>
<h2>الأكل</h2>
<table><tr><th>الوجبة</th><th style="width:48mm">وش أكلت؟</th><th>السعرات</th><th>البروتين</th></tr>
{''.join(f'<tr><td class="k" rowspan="2">{m}</td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td></tr>' for m in meals)}
<tr><td class="k">المجموع</td><td></td><td></td><td></td></tr></table>
<h2>الماء</h2><div class="cups">{'<span class="cup"></span>' * 8}</div>
<div class="g2" style="margin-top:4mm">
<div><div class="lbl">ساعات النوم</div><div class="box" style="height:10mm"></div></div>
<div><div class="lbl">الخطوات</div><div class="box" style="height:10mm"></div></div></div>
<div class="g2" style="margin-top:3mm">
<div><div class="lbl">طاقتي اليوم</div><div class="scale">{''.join(f'<span>{ar(i)}</span>' for i in range(1,6))}</div></div>
<div><div class="lbl">مزاجي اليوم</div><div class="scale">{''.join(f'<span>{ar(i)}</span>' for i in range(1,6))}</div></div></div>
<h2>شي فخور فيه اليوم</h2><div class="ln"></div><div class="ln"></div>
{footer("الشهر ١", 5)}</section>'''

review = f'''<section class="pg">
<span class="tag">آخر الشهر</span><h1>مراجعة الشهر ١</h1>
<h2>قياساتي هالشهر</h2>
<table><tr>{''.join(f'<th>{m}</th>' for m in meas)}</tr><tr>{'<td style="height:9mm"></td>' * 6}</tr></table>
<h2>صور التقدم</h2>
<div class="g2"><div class="photo">من قدام</div><div class="photo">من الجنب</div></div>
<div class="g2">
<div><h2>وش نجح معي؟</h2><div class="ln"></div><div class="ln"></div><div class="ln"></div></div>
<div><h2>وش أحسّن؟</h2><div class="ln"></div><div class="ln"></div><div class="ln"></div></div></div>
<h2>تقييمي للشهر</h2><div class="stars">★★★★★</div>
{footer("الشهر ١", 6)}</section>'''

html = f'<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><style>{css}</style><body>{cover}{start}{month}{week}{day}{review}</body></html>'
(HERE / "planner.html").write_text(html, encoding="utf-8")
print("ok")
