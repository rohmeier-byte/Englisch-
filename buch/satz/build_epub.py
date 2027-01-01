"""Baut das Kindle E-Book als EPUB aus denselben Kapiteldateien wie das Taschenbuch.

Fließtext ohne feste Seiten, ohne Leerseiten und ohne Seitenzahlen. Die Schrift wählt die Leserin am Gerät.
Aufruf: python3 build_epub.py
"""
import re
import subprocess
from pathlib import Path
from PIL import Image

HIER = Path(__file__).resolve().parent
KAP = HIER.parent / "kapitel"
GRAFIK = HIER.parent / "grafik"
OUT = HIER.parent / "druck_kdp"
TMP = HIER / "tmp_epub"
TITEL = "High-Tech, High Vibes, Happy Life"
UNTERTITEL = "Glow-up für dein Leben mit Köpfchen und KI"
ZIEL = OUT / "High_Tech_High_Vibes_Happy_Life_2027_Kindle.epub"
COVER = OUT / "High_Tech_High_Vibes_Happy_Life_2027_Kindle_Cover.jpg"

CSS = """
body { margin: 0 3%; }
p { margin: 0 0 0.8em 0; text-indent: 0; }
h1.unlisted { display: none; }
img { max-width: 100%; height: auto; }
nav ol { list-style-type: none; padding-left: 0; }
nav li { margin: 0 0 0.4em 0; }
h1 { font-size: 1.6em; line-height: 1.2; margin: 1.5em 0 0.3em 0; page-break-before: always; }
h2 { font-size: 1.25em; line-height: 1.25; margin: 1.4em 0 0.5em 0; page-break-after: avoid; }
h3 { font-size: 0.95em; text-transform: uppercase; letter-spacing: 0.08em; color: #444444; margin: 1.2em 0 0.4em 0; page-break-after: avoid; }
p.kicker { font-size: 0.8em; letter-spacing: 0.15em; color: #777777; margin: 2em 0 0 0; }
p.motto { font-style: italic; color: #444444; margin: 0 0 2em 0; }
blockquote { margin: 0.4em 0 1.2em 0; padding: 0.2em 0 0.2em 0.9em; border-left: 0.3em solid #888888; }
blockquote p { margin: 0 0 0.5em 0; }
blockquote p:last-child { margin-bottom: 0; }
div.glowup { text-align: center; margin: 0.5em 0 1.2em 0; }
div.glowup img { width: 80%; max-width: 30em; }
figure, div.bild { text-align: center; margin: 1em 0; }
figure img { width: 100%; max-width: 36em; }
figcaption { font-size: 0.85em; color: #555555; }
ul.checkliste { list-style-type: none; padding-left: 0; }
ul.checkliste li { margin: 0 0 0.4em 0; }
ul.checkliste li:before { content: "\\25A1\\00A0\\00A0"; }
p.titel { font-size: 1.3em; font-weight: bold; text-align: center; margin: 3em 0 0.5em 0; }
p.untertitel { font-size: 1.6em; font-weight: bold; text-align: center; line-height: 1.25; margin: 0 0 0.8em 0; }
p.untertitel2 { text-align: center; color: #555555; margin: 0 0 3em 0; }
p.autorinnen { text-align: center; margin: 0 0 3em 0; }
p.impressum { font-size: 0.85em; text-align: center; color: #555555; }
"""


def bilder_vorbereiten():
    """Verkleinert die Grafiken, damit die Datei klein bleibt (KDP berechnet die Auslieferung nach Größe)."""
    (TMP / "bilder").mkdir(parents=True, exist_ok=True)
    for f in list(GRAFIK.glob("glowup_*.png")) + [GRAFIK / "lebensrad_bluete.png"]:
        im = Image.open(f)
        breite = 900 if f.name.startswith("glowup") else 1400
        if im.width > breite:
            im = im.resize((breite, round(im.height * breite / im.width)), Image.LANCZOS)
        im.save(TMP / "bilder" / f.name, optimize=True)


def kapitel_md(name):
    s = (KAP / f"{name}.md").read_text(encoding="utf-8").replace("⟦", "").replace("⟧", "")
    vor, rest = s.split("\n# ", 1)
    motto = " ".join(l.strip() for l in vor.strip().splitlines()).strip("*").strip()
    kopf, rumpf = rest.split("\n", 1)
    m = re.match(r"Kapitel (\d+): (.*)", kopf)
    if m:
        kicker, titel = f"KAPITEL {int(m.group(1))}", m.group(2)
    else:
        stich, titel = kopf.split(": ", 1) if ": " in kopf else ("Einleitung", kopf)
        kicker = stich.upper()
    # Checklisten
    def checkliste(mm):
        punkte = re.findall(r"^- \[ \] (.*)$", mm.group(0), flags=re.M)
        return '\n<ul class="checkliste">\n' + "".join(f"<li>{p}</li>\n" for p in punkte) + "</ul>\n"
    rumpf = re.sub(r"(?:^- \[ \] .*\n?)+", checkliste, rumpf, flags=re.M)
    rumpf = rumpf.replace("](../grafik/", "](" + str(TMP / "bilder") + "/")
    rumpf = re.sub(r"<!--\s*GLOWUP\s+(\d+)\s*-->",
                   lambda mm: f'\n<div class="glowup"><img src="{TMP}/bilder/glowup_{int(mm.group(1)):03d}.png" alt="Glow-up-Level {int(mm.group(1))} Prozent" /></div>\n', rumpf)
    rumpf = re.sub(r"<!--.*?-->", "", rumpf, flags=re.S)
    # Stellen, die im E-Book anders funktionieren als auf Papier
    rumpf = rumpf.replace("Kopiere sie, tausche die Beispielangaben", "Tipp sie ab oder sprich sie ein, tausche die Beispielangaben")
    rumpf = rumpf.replace("\nNimm einen Stift. Jedes Blütenblatt",
        "\n*Du liest das E-Book? Dann zeichne die Blüte mit sechs Blättern auf ein Blatt Papier oder notiere dir für jeden Bereich einfach eine Zahl von 1 bis 10 im Notizbuch oder am Handy.*\n\nNimm einen Stift. Jedes Blütenblatt")
    # Impressum im E-Book: die ISBN gehört zum Taschenbuch
    rumpf = rumpf.replace("ISBN: 9798283578439", "ISBN der Taschenbuchausgabe: 9798283578439")
    teile = [f"# {kopf.strip()}\n"]
    if motto:
        teile.append(f'<p class="motto">{motto}</p>\n')
    teile.append(rumpf)
    return "\n".join(teile)


def titelei():
    return (
        '<p class="titel">HIGH-TECH, HIGH VIBES, HAPPY LIFE</p>\n'
        f'<p class="untertitel">{UNTERTITEL}</p>\n'
        '<p class="untertitel2">Wie moderne Technik deinen Alltag leichter und schöner macht</p>\n'
        '<p class="autorinnen">Nicole Rohmeier-Schlass<br />&amp;<br />Diana Becker-Rohmeier</p>\n'
        '<p class="impressum">Copyright © 2025, aktualisierte Ausgabe 2027<br />Alle Rechte vorbehalten.</p>\n'
    )


def main():
    bilder_vorbereiten()
    namen = sorted(p.stem for p in KAP.glob("[0-9][0-9]_*.md"))
    md = []
    for n in namen:
        md.append(kapitel_md(n))
    (TMP / "buch.md").write_text("# Titelei {.unlisted}\n\n" + titelei() + "\n\n" + "\n\n".join(md), encoding="utf-8")
    (TMP / "titel.html").write_text(titelei(), encoding="utf-8")
    (TMP / "stil.css").write_text(CSS, encoding="utf-8")
    meta = TMP / "meta.yaml"
    meta.write_text(
        "---\n"
        f"title:\n- type: main\n  text: \"{TITEL}\"\n- type: subtitle\n  text: \"{UNTERTITEL}\"\n"
        "creator:\n- role: author\n  text: Nicole Rohmeier-Schlass\n- role: author\n  text: Diana Becker-Rohmeier\n"
        "lang: de-DE\n"
        "date: 2027-01-01\n"
        "rights: Copyright © 2025, aktualisierte Ausgabe 2027. Alle Rechte vorbehalten.\n"
        "toc-title: Inhalt\n"
        "---\n", encoding="utf-8")
    subprocess.run([
        "pandoc", str(meta), str(TMP / "buch.md"),
        "-f", "markdown-implicit_figures+raw_html",
        "-o", str(ZIEL),
        "--toc", "--toc-depth=1",
        "--split-level=1",
        "--epub-cover-image=" + str(COVER),
        "--epub-title-page=false",
        "--css", str(TMP / "stil.css"),
    ], check=True)
    titelei_vor_inhalt()
    print(ZIEL, ZIEL.stat().st_size)


def titelei_vor_inhalt():
    """Reihenfolge wie im gedruckten Buch: Cover, Titelei, Inhalt, Kapitel."""
    import zipfile
    alt = zipfile.ZipFile(ZIEL)
    teile = {n: alt.read(n) for n in alt.namelist()}
    alt.close()
    opf = teile["EPUB/content.opf"].decode()
    opf = opf.replace('<itemref idref="nav" />\n    <itemref idref="ch001_xhtml" />',
                      '<itemref idref="ch001_xhtml" />\n    <itemref idref="nav" />')
    teile["EPUB/content.opf"] = opf.encode()
    with zipfile.ZipFile(ZIEL, "w") as neu:
        neu.writestr(zipfile.ZipInfo("mimetype"), teile.pop("mimetype"), compress_type=zipfile.ZIP_STORED)
        for n, d in teile.items():
            neu.writestr(n, d, compress_type=zipfile.ZIP_DEFLATED)


if __name__ == "__main__":
    main()
