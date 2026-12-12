"""Zeichnet den Glow-up-Balken für 10 bis 100 Prozent als SVG (graustufig)."""
import math
from pathlib import Path

HIER = Path(__file__).parent
FONT = (HIER.parent / "satz" / "fonts" / "Inter-Bold.ttf").resolve().as_uri()
B, H = 900, 150
X0, X1, Y, DICK = 40, 680, 78, 20


def stern(cx, cy, r_aussen, r_innen):
    pkt = []
    for i in range(10):
        r = r_aussen if i % 2 == 0 else r_innen
        w = -math.pi / 2 + i * math.pi / 5
        pkt.append(f"{cx + r * math.cos(w):.1f},{cy + r * math.sin(w):.1f}")
    return " ".join(pkt)


def svg(prozent):
    xe = X0 + (X1 - X0) * prozent / 100
    teile = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{B}" height="{H}" viewBox="0 0 {B} {H}">',
             f'<style>@font-face{{font-family:I;src:url("{FONT}")}} text{{font-family:I,Arial,sans-serif}}</style>',
             f'<rect width="{B}" height="{H}" fill="white"/>',
             f'<rect x="{X0}" y="{Y - DICK / 2}" width="{X1 - X0}" height="{DICK}" rx="{DICK / 2}" fill="#E4E4E4"/>',
             f'<rect x="{X0}" y="{Y - DICK / 2}" width="{xe - X0}" height="{DICK}" rx="{DICK / 2}" fill="#3A3A3A"/>']
    for k in range(1, 10):
        x = X0 + (X1 - X0) * k / 10
        if x < xe - 4:
            teile.append(f'<circle cx="{x}" cy="{Y}" r="2.6" fill="#FFFFFF" opacity="0.55"/>')
        elif x > xe + 30:
            teile.append(f'<circle cx="{x}" cy="{Y}" r="2.6" fill="#B5B5B5"/>')
    teile.append(f'<polygon points="{stern(xe, Y, 34, 14)}" fill="#111111" stroke="white" stroke-width="5" stroke-linejoin="round"/>')
    teile.append(f'<text x="{B - 40}" y="{Y + 17}" text-anchor="end" font-size="46" font-weight="700" fill="#111111">{prozent} %</text>')
    teile.append('</svg>')
    return "\n".join(teile)


if __name__ == "__main__":
    for p in range(10, 101, 10):
        (HIER / f"glowup_{p:03d}.svg").write_text(svg(p), encoding="utf-8")
