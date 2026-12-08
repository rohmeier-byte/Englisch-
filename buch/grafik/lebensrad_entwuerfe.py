"""Vier Entwürfe für das Lebensrad in Kapitel 2, in Graustufen für den Schwarz-Weiß-Druck."""
import math, pathlib

OUT = pathlib.Path(__file__).parent
AREAS = [
    ("Gesundheit", "und Energie", "Kapitel 3"),
    ("Beruf", "und Geld", "Kapitel 4"),
    ("Beziehungen", "", "Kapitel 5"),
    ("Zuhause", "", "Kapitel 6"),
    ("Persönliche", "Entwicklung", "Kapitel 7"),
    ("Achtsamkeit", "und Manifestation", "Kapitel 8 und 9"),
]
GREYS = ["#f4f4f4", "#e6e6e6", "#f4f4f4", "#e6e6e6", "#f4f4f4", "#e6e6e6"]
CX, CY = 300, 330
FONT = "font-family='Arial, Helvetica, sans-serif'"
HEAD = "font-family='Arial Black, Arial, sans-serif' font-weight='900'"


def pt(r, deg):
    a = math.radians(deg - 90)
    return CX + r * math.cos(a), CY + r * math.sin(a)


def sector(r0, r1, a0, a1, fill, stroke="#222", sw=1.2):
    x0, y0 = pt(r1, a0); x1, y1 = pt(r1, a1)
    x2, y2 = pt(r0, a1); x3, y3 = pt(r0, a0)
    large = 1 if a1 - a0 > 180 else 0
    return (f"<path d='M{x0:.1f},{y0:.1f} A{r1},{r1} 0 {large} 1 {x1:.1f},{y1:.1f} "
            f"L{x2:.1f},{y2:.1f} A{r0},{r0} 0 {large} 0 {x3:.1f},{y3:.1f} Z' "
            f"fill='{fill}' stroke='{stroke}' stroke-width='{sw}'/>")


def label(r, deg, area, size=15):
    x, y = pt(r, deg)
    anchor = "middle"
    if 20 < deg % 360 < 160: anchor = "start"
    if 200 < deg % 360 < 340: anchor = "end"
    l1, l2, kap = area
    s = f"<text x='{x:.1f}' y='{y:.1f}' text-anchor='{anchor}' {FONT} font-size='{size}' font-weight='bold' fill='#111'>{l1}"
    dy = size + 2
    if l2:
        s += f"<tspan x='{x:.1f}' dy='{dy}'>{l2}</tspan>"
    s += f"<tspan x='{x:.1f}' dy='{dy}' font-weight='normal' font-size='{size-3}' fill='#666'>{kap}</tspan></text>"
    return s


def hub(r, title="DU", sub=("Werte und Wirkung", "Kapitel 10")):
    return (f"<circle cx='{CX}' cy='{CY}' r='{r}' fill='#fff' stroke='#111' stroke-width='2.5'/>"
            f"<text x='{CX}' y='{CY-4}' text-anchor='middle' {HEAD} font-size='22' fill='#111'>{title}</text>"
            f"<text x='{CX}' y='{CY+14}' text-anchor='middle' {FONT} font-size='10' fill='#444'>{sub[0]}</text>"
            f"<text x='{CX}' y='{CY+27}' text-anchor='middle' {FONT} font-size='9' fill='#888'>{sub[1]}</text>")


def page(svg_body, name, hint):
    # Buchseite 6,125 x 9,25 Zoll, Satzspiegel als Rahmen
    html = f"""<!DOCTYPE html><html><head><meta charset='utf-8'><style>
body{{margin:0;background:#fff}}
.p{{width:612px;height:925px;box-sizing:border-box;padding:120px 50px 0;font-family:Arial,Helvetica,sans-serif;color:#111}}
h1{{font-family:'Arial Black',Arial,sans-serif;font-weight:900;font-size:24px;letter-spacing:1px;text-align:center;margin:0 0 6px}}
p{{font-size:13px;line-height:1.45;text-align:center;margin:0 0 4px;color:#333}}
.e{{font-size:11px;color:#888;text-align:center;margin-top:6px}}
</style></head><body><div class='p'>
<h1>DEIN LEBENSRAD</h1>
<p>{hint}</p>
<svg viewBox='-110 30 820 620' width='512' height='387' style='display:block;margin:8px auto 0'>{svg_body}</svg>
<div class='e' style='margin-top:40px'>1 = läuft gar nicht · 10 = könnte nicht besser sein</div>
</div></body></html>"""
    (OUT / f"{name}.html").write_text(html, encoding="utf-8")


# A: Klassisch mit Ringen von 1 bis 10
def design_a():
    s = []
    R0, R1 = 52, 230
    for i, a in enumerate(AREAS):
        a0, a1 = i * 60, (i + 1) * 60
        s.append(sector(R0, R1, a0, a1, GREYS[i], sw=2))
    for k in range(1, 10):
        r = R0 + (R1 - R0) * k / 10
        s.append(f"<circle cx='{CX}' cy='{CY}' r='{r:.1f}' fill='none' stroke='#999' stroke-width='0.7' stroke-dasharray='3 3'/>")
    for i in range(6):
        x, y = pt(R1, i * 60); x0, y0 = pt(R0, i * 60)
        s.append(f"<line x1='{x0:.1f}' y1='{y0:.1f}' x2='{x:.1f}' y2='{y:.1f}' stroke='#222' stroke-width='2'/>")
    for k in range(1, 11):
        x, y = pt(R0 + (R1 - R0) * k / 10 - 9, 30)
        s.append(f"<text x='{x:.1f}' y='{y+4:.1f}' text-anchor='middle' {FONT} font-size='10' fill='#555'>{k}</text>")
    s.append(f"<circle cx='{CX}' cy='{CY}' r='{R1}' fill='none' stroke='#111' stroke-width='3'/>")
    for i, a in enumerate(AREAS):
        s.append(label(R1 + 26, i * 60 + 30, a))
    s.append(hub(R0))
    return "".join(s)


# B: Speichenrad zum Verbinden der Punkte
def design_b():
    s = []
    R0, R1 = 52, 230
    s.append(f"<circle cx='{CX}' cy='{CY}' r='{R1+8}' fill='none' stroke='#111' stroke-width='6'/>")
    s.append(f"<circle cx='{CX}' cy='{CY}' r='{R1+16}' fill='none' stroke='#111' stroke-width='1'/>")
    for i in range(6):
        deg = i * 60 + 30
        x0, y0 = pt(R0, deg); x1, y1 = pt(R1, deg)
        s.append(f"<line x1='{x0:.1f}' y1='{y0:.1f}' x2='{x1:.1f}' y2='{y1:.1f}' stroke='#222' stroke-width='2.2'/>")
        for k in range(1, 11):
            x, y = pt(R0 + (R1 - R0) * k / 10, deg)
            s.append(f"<circle cx='{x:.1f}' cy='{y:.1f}' r='5.5' fill='#fff' stroke='#222' stroke-width='1.3'/>")
            if i == 0:
                s.append(f"<text x='{x+10:.1f}' y='{y+4:.1f}' {FONT} font-size='9' fill='#777'>{k}</text>")
    # Beispiel als gestrichelte Form
    ex = [7, 5, 8, 4, 6, 3]
    pts = " ".join(f"{pt(R0+(R1-R0)*v/10, i*60+30)[0]:.1f},{pt(R0+(R1-R0)*v/10, i*60+30)[1]:.1f}" for i, v in enumerate(ex))
    s.append(f"<polygon points='{pts}' fill='#d9d9d9' fill-opacity='0.5' stroke='#666' stroke-width='1.2' stroke-dasharray='5 4'/>")
    for i, a in enumerate(AREAS):
        s.append(label(R1 + 40, i * 60 + 30, a))
    s.append(hub(R0))
    s.append(f"<text x='{CX}' y='650' text-anchor='middle' {FONT} font-size='11' fill='#777'>Gestrichelt: ein Beispiel. Markiere deine Punkte und verbinde sie.</text>")
    return "".join(s)


# C: Glow-up-Blüte, sechs Blütenblätter mit zehn Stufen
def design_c():
    s = []
    R0, R1 = 52, 225
    for i, a in enumerate(AREAS):
        deg = i * 60 + 30
        for k in range(10, 0, -1):
            r = R0 + (R1 - R0) * k / 10
            w = 26 + 0 * k
            # Blütenblatt als Kreisbogenstück mit runder Spitze
            s.append(sector(R0, r, deg - w, deg + w, "#fff" if k % 2 else "#efefef", stroke="#bbb", sw=0.6))
        x1, y1 = pt(R1, deg - 26); x2, y2 = pt(R1, deg + 26); xt, yt = pt(R1 + 22, deg)
        s.append(f"<path d='M{pt(R0,deg-26)[0]:.1f},{pt(R0,deg-26)[1]:.1f} L{x1:.1f},{y1:.1f} Q{xt:.1f},{yt:.1f} {x2:.1f},{y2:.1f} L{pt(R0,deg+26)[0]:.1f},{pt(R0,deg+26)[1]:.1f}' fill='none' stroke='#111' stroke-width='2.4' stroke-linejoin='round'/>")
        s.append(label(R1 + 46, deg, a))
    for k in (5, 10):
        x, y = pt(R0 + (R1 - R0) * k / 10 - 8, 60)
        s.append(f"<text x='{x:.1f}' y='{y:.1f}' text-anchor='middle' {FONT} font-size='10' fill='#777'>{k}</text>")
    s.append(hub(R0))
    return "".join(s)


# D: Glow-Sonne, Strahlen mit zehn Kästchen zum Ausmalen
def design_d():
    s = []
    R0, R1 = 70, 232
    for i in range(36):
        x0, y0 = pt(R0 + 2, i * 10); x1, y1 = pt(R0 + 12, i * 10)
        s.append(f"<line x1='{x0:.1f}' y1='{y0:.1f}' x2='{x1:.1f}' y2='{y1:.1f}' stroke='#bbb' stroke-width='1.2'/>")
    for i, a in enumerate(AREAS):
        deg = i * 60 + 30
        for k in range(1, 11):
            r0 = R0 + 18 + (R1 - R0 - 18) * (k - 1) / 10
            r1 = R0 + 18 + (R1 - R0 - 18) * k / 10 - 3
            half = 5 + k * 1.1
            s.append(sector(r0, r1, deg - half, deg + half, "#fff", stroke="#222", sw=1.1))
        x, y = pt(R0 + 18 + (R1 - R0 - 18) * 0.05, deg + 16)
        s.append(label(R1 + 30, deg, a))
    s.append(f"<circle cx='{CX}' cy='{CY}' r='{R0}' fill='#f0f0f0' stroke='#111' stroke-width='3'/>")
    s.append(f"<text x='{CX}' y='{CY-6}' text-anchor='middle' {HEAD} font-size='26' fill='#111'>DU</text>"
             f"<text x='{CX}' y='{CY+14}' text-anchor='middle' {FONT} font-size='11' fill='#444'>Werte und Wirkung</text>"
             f"<text x='{CX}' y='{CY+28}' text-anchor='middle' {FONT} font-size='10' fill='#888'>Kapitel 10</text>")
    return "".join(s)


page(design_a(), "A_klassisch", "Mal jedes Feld von innen bis zu deiner Zahl aus. Je runder dein Rad, desto ruhiger rollt dein Leben.")
page(design_b(), "B_speichen", "Setz auf jeder Speiche einen Punkt bei deiner Zahl und verbinde alle sechs. Wo die Form eine Delle hat, wartet dein nächstes Glow-up.")
page(design_c(), "C_bluete", "Mal jedes Blütenblatt bis zu deiner Zahl aus. Am Ende siehst du, wo deine Blüte schon offen ist und wo sie noch Sonne braucht.")
page(design_d(), "D_sonne", "Mal auf jedem Strahl so viele Kästchen aus, wie dein Wert hat. Der längste Strahl zeigt, wo du schon leuchtest.")

if False:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 612, "height": 925}, device_scale_factor=2)
        for n in ["A_klassisch", "B_speichen", "C_bluete", "D_sonne"]:
            pg.goto((OUT / f"{n}.html").as_uri()); pg.screenshot(path=str(OUT / f"lebensrad_{n}.png"), full_page=True)
        b.close()
