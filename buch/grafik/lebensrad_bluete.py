"""Lebensrad als Blüte (Entwurf C), druckfertig in Graustufen."""
import math, pathlib, subprocess
OUT = pathlib.Path(__file__).parent
AREAS = [("Gesundheit","und Energie","Kapitel 3"),("Beruf","und Geld","Kapitel 4"),("Beziehungen","","Kapitel 5"),
         ("Zuhause","","Kapitel 6"),("Persönliche","Entwicklung","Kapitel 7"),("Achtsamkeit","und Manifestation","Kapitel 8 und 9")]
CX, CY, R0, R1, W = 400, 380, 58, 250, 25
F = "font-family='Arial, Helvetica, sans-serif'"
def pt(r, d):
    a = math.radians(d - 90); return CX + r*math.cos(a), CY + r*math.sin(a)
def sector(r0, r1, a0, a1, fill, stroke, sw):
    x0,y0=pt(r1,a0);x1,y1=pt(r1,a1);x2,y2=pt(r0,a1);x3,y3=pt(r0,a0)
    return f"<path d='M{x0:.1f},{y0:.1f} A{r1},{r1} 0 0 1 {x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} A{r0},{r0} 0 0 0 {x3:.1f},{y3:.1f} Z' fill='{fill}' stroke='{stroke}' stroke-width='{sw}'/>"
s=[]
for i,(l1,l2,kap) in enumerate(AREAS):
    d=i*60+30
    for k in range(10,0,-1):
        r=R0+(R1-R0)*k/10
        s.append(sector(R0,r,d-W,d+W,"#ffffff" if k%2 else "#ececec","#b5b5b5",0.7))
    a,b=pt(R0,d-W),pt(R1,d-W);c,e=pt(R1,d+W),pt(R0,d+W);t=pt(R1+95,d)
    s.append(f"<path d='M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f} Q{t[0]:.1f},{t[1]:.1f} {c[0]:.1f},{c[1]:.1f} L{e[0]:.1f},{e[1]:.1f}' fill='none' stroke='#111' stroke-width='2.6' stroke-linejoin='round'/>")
    x,y=pt(R1+80,d); anc="middle"
    if 20<d<160: anc="start"
    if 200<d<340: anc="end"
    txt=f"<text x='{x:.1f}' y='{y:.1f}' text-anchor='{anc}' {F} font-size='17' font-weight='bold' fill='#111'>{l1}"
    if l2: txt+=f"<tspan x='{x:.1f}' dy='20'>{l2}</tspan>"
    txt+=f"<tspan x='{x:.1f}' dy='19' font-weight='normal' font-size='13' fill='#666'>{kap}</tspan></text>"
    s.append(txt)
# Skala 1 bis 10 entlang des ersten Blütenblatts
for k in range(1,11):
    x,y=pt(R0+(R1-R0)*k/10-(R1-R0)/20,30+W+4)
    s.append(f"<text x='{x:.1f}' y='{y+4:.1f}' text-anchor='middle' {F} font-size='11' fill='#666'>{k}</text>")
s.append(f"<circle cx='{CX}' cy='{CY}' r='{R0}' fill='#fff' stroke='#111' stroke-width='2.6'/>"
         f"<text x='{CX}' y='{CY-4}' text-anchor='middle' font-family='Arial Black, Arial, sans-serif' font-weight='900' font-size='26' fill='#111'>DU</text>"
         f"<text x='{CX}' y='{CY+15}' text-anchor='middle' {F} font-size='11' fill='#444'>Werte und Wirkung</text>"
         f"<text x='{CX}' y='{CY+29}' text-anchor='middle' {F} font-size='10' fill='#888'>Kapitel 10</text>")
svg=f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='-60 30 920 720' width='920' height='720'><rect x='-60' y='30' width='920' height='720' fill='#fff'/>{''.join(s)}</svg>"
(OUT/"lebensrad_bluete.svg").write_text(svg,encoding="utf-8")
