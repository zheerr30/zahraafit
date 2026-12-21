#!/usr/bin/env python3
"""Concept 2: «خريطة جسمك» — gamified, body-map fitness planner (A5, RTL)."""
import math, pathlib

HERE = pathlib.Path(__file__).parent
AR = "٠١٢٣٤٥٦٧٨٩"
def ar(n): return "".join(AR[int(c)] if c.isdigit() else c for c in str(n))

N, O, S, L, M = "#101B34", "#E8602C", "#FDF0EB", "#E4E7EC", "#6B7280"

css = open(HERE / "gen.py", encoding="utf-8").read().split('css = """', 1)[1].split('"""', 1)[0]
css += """
.dark{background:#0B1328;color:#fff}
.dark .ft{color:rgba(255,255,255,.5)}
.big{font-size:30pt;font-weight:700;line-height:1.1}
.o{color:#E8602C}
.legend{display:flex;gap:3mm;font-size:7pt;color:#6B7280;align-items:center;flex-wrap:wrap}
.legend b{display:inline-block;width:5mm;height:3.5mm;border:.3mm solid #101B34;border-radius:1mm;vertical-align:middle;margin-left:1mm}
.bodies{display:flex;justify-content:space-evenly;align-items:flex-start;margin-top:2mm}
.bodies figure{text-align:center;font-size:7.5pt;color:#6B7280}
.gauge{display:flex;align-items:center;gap:2mm;font-size:7.5pt}
.gauge .bar{flex:1;height:5mm;border:.3mm solid #101B34;border-radius:3mm;position:relative;background:repeating-linear-gradient(90deg,transparent 0 calc(10% - .3mm),#E4E7EC calc(10% - .3mm) 10%)}
.gauge .bar:after{content:"";position:absolute;left:50%;top:-1.5mm;bottom:-1.5mm;width:.5mm;background:#E8602C}
.xp{display:grid;grid-template-columns:repeat(10,1fr);gap:1.4mm;margin-top:2mm}
.xp span{aspect-ratio:1;border:.3mm solid #101B34;border-radius:50%;font-size:5.5pt;display:flex;align-items:center;justify-content:center;color:#6B7280}
.quest{display:flex;gap:2.5mm;align-items:flex-start;border:.3mm solid #E4E7EC;border-radius:3mm;padding:2.6mm 3mm;margin-bottom:2mm;font-size:8pt}
.quest i{flex:none;width:4mm;height:4mm;border:.35mm solid #101B34;border-radius:1mm;margin-top:.6mm}
.quest em{margin-right:auto;font-style:normal;color:#E8602C;font-weight:700;font-size:7.5pt;white-space:nowrap}
.boss{background:#101B34;color:#fff;border-radius:4mm;padding:4mm 5mm;margin-top:3mm;position:relative;overflow:hidden}
.boss small{color:#E8602C;font-weight:700;font-size:7.5pt}
.boss div{font-size:12pt;font-weight:700;margin:1mm 0}
.boss p{font-size:7.5pt;opacity:.75}
.seal{border:.4mm dashed #C9CED6;border-radius:4mm;height:96mm;margin-top:4mm;position:relative;padding:5mm;font-size:8pt;color:#6B7280}
.seal .stamp{position:absolute;left:50%;bottom:-9mm;transform:translateX(-50%);width:20mm;height:20mm;border-radius:50%;background:#E8602C;color:#fff;display:flex;align-items:center;justify-content:center;font-size:7pt;font-weight:700;text-align:center;line-height:1.3;box-shadow:0 0 0 1.5mm #fff}
"""

def footer(label, n, dark=False):
    return f'<div class="ft"><span>زهراء فت · خريطة جسمك</span><span>{label} · {ar(n)}</span></div>'

# ---------- cover: body made of a path of 52 dots ----------
def cover():
    return f'''<section class="pg dark" style="padding:0">
<svg viewBox="0 0 148 210" style="position:absolute;inset:0;width:100%;height:100%">
<g fill="none" stroke="#1E2A4A" stroke-width=".35">{''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="210"/>' for x in range(0,149,8))}{''.join(f'<line x1="0" y1="{y}" x2="148" y2="{y}"/>' for y in range(0,211,8))}</g>
{body_front(52, 26, 1.05, cover=True)}
</svg>
<div style="position:absolute;right:12mm;top:16mm;left:12mm">
<div style="font-size:8.5pt;letter-spacing:.4mm;opacity:.7">ZAHRAA FITNESS</div></div>
<div style="position:absolute;right:12mm;bottom:22mm;width:62mm">
<div class="big">خريطة<br><span class="o">جسمك</span></div>
<p style="font-size:8.5pt;opacity:.8;margin-top:3mm;line-height:1.75">دفتر تلوّن فيه كل عضلة تمرنها.<br>بعد ٥٢ أسبوع، يصير عندك خريطة سنتك كاملة.</p>
<div style="margin-top:6mm;font-size:7.5pt;opacity:.6">١٢ مستوى · ٥٢ أسبوع · بدون تواريخ</div></div>
</section>'''

# ---------- body silhouettes (simple geometric, colourable regions) ----------
R = 'fill="#fff" stroke="#101B34" stroke-width=".45" stroke-linejoin="round"'
def body_front(cx, top, s=1.0, cover=False):
    st = 'fill="none" stroke="#E8602C" stroke-width=".5"' if cover else R
    def t(x, y): return f"{cx + x*s:.1f},{top + y*s:.1f}"
    def rr(x, y, w, h, r, lab=None):
        return f'<rect x="{cx+x*s:.1f}" y="{top+y*s:.1f}" width="{w*s:.1f}" height="{h*s:.1f}" rx="{r*s:.1f}" {st}/>'
    def el(x, y, rx, ry): return f'<ellipse cx="{cx+x*s:.1f}" cy="{top+y*s:.1f}" rx="{rx*s:.1f}" ry="{ry*s:.1f}" {st}/>'
    def poly(*pts): return f'<polygon points="{" ".join(t(*p) for p in pts)}" {st}/>'
    g = [el(0, 7, 6, 7.5)]                                            # head
    g += [poly((-4,15),(-14,20),(-4,21)), poly((4,15),(14,20),(4,21))]  # traps
    g += [el(-17, 25, 5, 5.5), el(17, 25, 5, 5.5)]                    # delts
    g += [rr(-12.5, 21.5, 12, 11, 3), rr(0.5, 21.5, 12, 11, 3)]        # chest
    for r in range(3):                                                # abs
        for c in (-6.5, 0.5):
            g.append(rr(c, 34 + r*6.3, 6, 5.6, 1.6))
    g += [poly((-12.5,34),(-7.5,34),(-7.5,53),(-11,51)), poly((12.5,34),(7.5,34),(7.5,53),(11,51))]  # obliques
    g += [el(-20, 37, 3.6, 7), el(20, 37, 3.6, 7)]                    # biceps
    g += [el(-22, 53, 3, 8), el(22, 53, 3, 8)]                        # forearms
    g += [poly((-11,55),(0,57),(11,55),(0,62))]                       # hip
    g += [rr(-12, 61, 11, 26, 5), rr(1, 61, 11, 26, 5)]               # quads
    g += [el(-7, 98, 4.2, 9), el(7, 98, 4.2, 9)]                      # shins/calves
    return "".join(g)

def body_back(cx, top, s=1.0):
    st = R
    def t(x, y): return f"{cx + x*s:.1f},{top + y*s:.1f}"
    def rr(x, y, w, h, r): return f'<rect x="{cx+x*s:.1f}" y="{top+y*s:.1f}" width="{w*s:.1f}" height="{h*s:.1f}" rx="{r*s:.1f}" {st}/>'
    def el(x, y, rx, ry): return f'<ellipse cx="{cx+x*s:.1f}" cy="{top+y*s:.1f}" rx="{rx*s:.1f}" ry="{ry*s:.1f}" {st}/>'
    def poly(*pts): return f'<polygon points="{" ".join(t(*p) for p in pts)}" {st}/>'
    g = [el(0, 7, 6, 7.5)]
    g += [poly((0,14),(-14,20),(0,34),(14,20))]                       # traps (diamond)
    g += [el(-17, 25, 5, 5.5), el(17, 25, 5, 5.5)]                    # rear delts
    g += [poly((-12,24),(-1,34),(-1,46),(-9,44)), poly((12,24),(1,34),(1,46),(9,44))]  # lats
    g += [rr(-8.5, 46, 17, 8, 2.5)]                                    # lower back
    g += [el(-20, 37, 3.6, 7), el(20, 37, 3.6, 7)]                    # triceps
    g += [el(-22, 53, 3, 8), el(22, 53, 3, 8)]
    g += [el(-6, 61, 6.3, 6), el(6, 61, 6.3, 6)]                      # glutes
    g += [rr(-12, 68, 11, 20, 5), rr(1, 68, 11, 20, 5)]               # hamstrings
    g += [el(-7, 98, 4.6, 9.5), el(7, 98, 4.6, 9.5)]                  # calves
    return "".join(g)

def labels(cx, top, s, items):
    out = []
    for x, y, txt, side in items:
        px, py = cx + x*s, top + y*s
        lx = cx + (31 if side > 0 else -31) * s
        anchor = "start" if side > 0 else "end"
        out.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{lx:.1f}" y2="{py:.1f}" stroke="#C9CED6" stroke-width=".25"/>'
                   f'<text x="{lx + (1 if side>0 else -1):.1f}" y="{py+1:.1f}" font-size="3.7" fill="#101B34" text-anchor="{anchor}">{txt}</text>')
    return "".join(out)

# ---------- year map: winding trail of 52 weeks, 12 camps ----------
def year_map():
    pts = []
    rows = 7
    for i in range(52):
        r = i // 8; k = i % 8
        x = 14 + ((7 - k) * 15.3 if r % 2 == 0 else k * 15.3)
        y = 182 - r * 23.5 - (math.sin(k / 7 * math.pi) * 3)
        pts.append((x * 0.97, y * 0.82))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    camps = {round(i * 52 / 12) + 3: n for n, i in enumerate(range(12), 1)}
    dots = []
    for i, (x, y) in enumerate(pts):
        if i in camps:
            n = camps[i]
            dots.append(f'<g><circle cx="{x:.1f}" cy="{y:.1f}" r="4.4" fill="#101B34"/><text x="{x:.1f}" y="{y+1.3:.1f}" font-size="3.4" fill="#fff" text-anchor="middle" font-weight="700">{ar(n)}</text></g>')
        else:
            dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="#fff" stroke="#101B34" stroke-width=".4"/><text x="{x:.1f}" y="{y+.9:.1f}" font-size="2" fill="#9AA1AD" text-anchor="middle">{ar(i+1)}</text>')
    sx, sy = pts[-1]
    flag = f'<g transform="translate({sx-2:.1f},{sy-14:.1f})"><line x1="0" y1="0" x2="0" y2="12" stroke="#101B34" stroke-width=".6"/><polygon points="0,0 9,2.6 0,5.2" fill="#E8602C"/></g>'
    start = f'<text x="{pts[0][0]:.1f}" y="{pts[0][1]+8:.1f}" font-size="3" fill="#E8602C" text-anchor="middle" font-weight="700">البداية</text>'
    return f'''<svg viewBox="0 0 126 160" style="width:100%;height:150mm;margin-top:2mm">
<path d="{d}" fill="none" stroke="#E8602C" stroke-width="1.1" stroke-dasharray="1.6 1.6" stroke-linecap="round"/>
{''.join(dots)}{flag}{start}</svg>'''

def mappage():
    return f'''<section class="pg">
<span class="tag">خريطة السنة</span><h1>٥٢ أسبوع، ١٢ مستوى</h1>
<div class="sub">كل أسبوع تخلص تمارينه، لوّن دائرته. الدوائر الكحلية مستويات: إذا وصلتها افتح تحدي المستوى.</div>
{year_map()}
<div class="legend"><span><b style="background:#E8602C"></b>أسبوع كامل</span><span><b style="background:#FBC9B3"></b>أسبوع ناقص</span><span><b></b>ما تمرنت</span></div>
{footer("الخريطة", 2)}</section>'''

def weekpage():
    s = 1.18
    fl = labels(34, 8, s, [(17,25,"الكتف",1),(6,27,"الصدر",1),(20,37,"البايسبس",1),(3,40,"البطن",1),(6,74,"الفخذ الأمامي",1),(7,98,"الساق",1)])
    bl = labels(30, 8, s, [(-10,22,"الترابيس",-1),(-7,36,"الظهر العريض",-1),(-20,37,"الترايسبس",-1),(-5,50,"أسفل الظهر",-1),(-6,61,"المؤخرة",-1),(-6,78,"الفخذ الخلفي",-1)])
    return f'''<section class="pg">
<span class="tag">الأسبوع ١ · المستوى ١</span><h1>لوّن اللي تمرنته</h1>
<div class="sub">بعد كل تمرين، لوّن العضلات اللي اشتغلت. آخر الأسبوع تشوف وش أهملت.</div>
<div class="bodies">
<figure><svg viewBox="0 0 68 136" style="width:44mm">{body_front(34, 4, s)}</svg><figcaption>من قدام</figcaption></figure>
<figure><svg viewBox="0 0 68 136" style="width:44mm">{body_back(34, 4, s)}</svg><figcaption>من ورا</figcaption></figure>
</div>
<div class="legend" style="margin-top:2mm"><span><b style="background:#FBC9B3"></b>١–٤ مجموعات</span><span><b style="background:#F28A5F"></b>٥–٩</span><span><b style="background:#E8602C"></b>١٠ وأكثر</span></div>
<h2>ميزان الأسبوع</h2>
<div class="gauge"><span>دفع</span><div class="bar"></div><span>سحب</span></div>
<div class="sub" style="font-size:7pt">ظلل من النص باتجاه اللي سويت منه أكثر. الهدف: السحب يساوي الدفع أو أكثر.</div>
<h2>أيام التمرين</h2>
<table><tr>{''.join(f'<th>{d}</th>' for d in ["سبت","أحد","إثنين","ثلاثاء","أربعاء","خميس","جمعة"])}</tr><tr>{'<td style="height:11mm"></td>'*7}</tr></table>
{footer("الأسبوع ١", 3)}</section>'''

def levelpage():
    quests = [("تمرن ٣ أيام كل أسبوع، ٤ أسابيع ورا بعض", "+٤٠"),
              ("اشرب ٨ أكواب ماء ٢٠ يوم", "+٢٠"),
              ("صوّر نفسك أول الشهر وآخره بنفس المكان", "+١٠"),
              ("جرّب تمرين جديد ما سويته قبل", "+١٠"),
              ("نم ٧ ساعات ١٥ ليلة", "+٢٠")]
    return f'''<section class="pg">
<span class="tag">المستوى ١ من ١٢</span><h1>الأساس</h1>
<div class="sub">المهمات تعطيك نقاط. اجمع ١٠٠ نقطة عشان تفتح المستوى ٢.</div>
<h2>مهمات المستوى</h2>
{''.join(f'<div class="quest"><i></i><span>{q}</span><em>{p}</em></div>' for q, p in quests)}
<h2>عدّاد النقاط</h2>
<div class="xp">{''.join(f'<span>{ar(i*5)}</span>' for i in range(1, 21))}</div>
<div class="boss"><small>تحدي نهاية المستوى</small><div>٥٠ سكوات بدون توقف</div>
<p>جربه أول يوم واكتب كم وصلت: ........ &nbsp; وآخر يوم: ........</p>
<svg viewBox="0 0 30 30" style="position:absolute;left:4mm;top:3.5mm;width:15mm"><g fill="none" stroke="#E8602C" stroke-width="1.2"><path d="M15 3 L18.5 11 L27 11.5 L20.5 17 L22.5 25.5 L15 21 L7.5 25.5 L9.5 17 L3 11.5 L11.5 11 Z"/></g></svg></div>
<div style="display:flex;gap:3mm;align-items:center;margin-top:4mm;font-size:8pt">
<svg viewBox="0 0 30 30" style="width:15mm;flex:none"><circle cx="15" cy="15" r="13" fill="none" stroke="#101B34" stroke-width=".6" stroke-dasharray="2 1.4"/><text x="15" y="17" font-size="5" text-anchor="middle" fill="#6B7280">لوّنها</text></svg>
<span>خلصت المستوى؟ لوّن الشارة واكتب التاريخ: ...../...../.....</span></div>
{footer("المستوى ١", 4)}</section>'''

def letterpage():
    return f'''<section class="pg">
<span class="tag">لا تفتحها قبل الأسبوع ٥٢</span><h1>رسالة لك بعد سنة</h1>
<div class="sub">اكتب لنفسك: وش تتمنى تكون وصلت له؟ وش تبي تقول لنفسك لو فكرت توقف؟ بعدين اطوِ الصفحة وما تقراها إلا في آخر أسبوع.</div>
<div class="seal">{'<div class="ln"></div>'*11}<div class="stamp">تُفتح<br>الأسبوع ٥٢</div></div>
<div class="g2" style="margin-top:14mm">
<div><div class="lbl">كتبتها في</div><div class="box" style="height:9mm"></div></div>
<div><div class="lbl">فتحتها في</div><div class="box" style="height:9mm"></div></div></div>
{footer("الرسالة", 5)}</section>'''

html = f'<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><style>{css}</style><body>{cover()}{mappage()}{weekpage()}{levelpage()}{letterpage()}</body></html>'
(HERE / "planner2.html").write_text(html, encoding="utf-8")
print("ok")
