import os
"""Baut das ganze Buch als Word Datei im Format 6,125 x 9,25 Zoll mit eingebetteter Schrift Inter.

Ablauf: Kapitel aufbereiten -> pandoc mit eigener Vorlage -> Abschnitte, Fußzeile und Schriften
in die docx einsetzen -> mit LibreOffice als PDF rendern -> Seitenzahlen ins Inhaltsverzeichnis.
Aufruf: python3 build_word.py
"""
import re, subprocess, zipfile, uuid, shutil, pathlib, json

HIER = pathlib.Path(__file__).parent
KAP = HIER.parent / "kapitel"
GRAFIK = HIER.parent / "grafik"
OUT = HIER / "ausgabe"
TMP = HIER / "tmp"
OUT.mkdir(exist_ok=True); TMP.mkdir(exist_ok=True)

DATEIEN = ["00_einleitung", "01_neue_welt", "02_lebensrad", "03_gesundheit", "04_beruf_geld",
           "05_beziehungen", "06_zuhause", "07_entwicklung", "08_achtsamkeit_intuition",
           "09_manifestation", "10_weiblichkeit_werte", "11_zum_schluss", "12_bonus", "13_abschluss"]
# Teilausgabe zum Lesen: AUSWAHL="00_einleitung,01_neue_welt" NAME="Probe"
if os.environ.get("AUSWAHL"):
    DATEIEN = os.environ["AUSWAHL"].split(",")

TITEL = "High Tech, High Vibes, Happy Life"
UNTERTITEL = "Glow-up für dein Leben mit Köpfchen und KI"

# ---------------------------------------------------------------- Markdown aufbereiten

def div(style, text):
    return f'::: {{custom-style="{style}"}}\n{text}\n:::\n'


SHY = "\u00ad"
TRENNSTELLEN = {w.replace("|", ""): w.replace("|", SHY) for w in [
    "geld|entscheidung", "geld|ent|scheidungen", "spar|ziel", "geld|routine", "geld|glaubens|satz", "gehalts|gespräch",
    "lebens|bereich", "glaubens|satz", "ziel|setzung", "kontoauszüge", "abend|routine", "morgen|routine"]}


def kapitel_md(name):
    s = (KAP / f"{name}.md").read_text(encoding="utf-8")
    # Änderungsmarkierung: ⟦Text⟧ wird in der Lesefassung gelb hinterlegt, sonst nur entfernt
    kopfzeile = re.search(r"^# .*$", s, flags=re.M)
    s = s[:kopfzeile.start()] + kopfzeile.group(0).replace("⟦", "").replace("⟧", "") + s[kopfzeile.end():]
    if os.environ.get("MARKIERT") == "1":
        s = re.sub(r"⟦(.+?)⟧", lambda mm: "[" + mm.group(1) + ']{custom-style="Markiert"}', s, flags=re.S)
    else:
        s = s.replace("⟦", "").replace("⟧", "")
    # Motto: kursiver Absatz vor der ersten Überschrift
    vor, rest = s.split("\n# ", 1)
    motto = " ".join(l.strip() for l in vor.strip().splitlines()).strip("*").strip()
    kopf, rumpf = rest.split("\n", 1)
    m = re.match(r"Kapitel (\d+): (.*)", kopf)
    if m:
        nr, titel = int(m.group(1)), m.group(2)
        kicker, nummer = "KAPITEL", f"{nr:02d}"
    else:
        stich, titel = kopf.split(": ", 1) if ": " in kopf else ("Einleitung", kopf)
        kicker, nummer = stich.upper(), None
    # Zusammengesetzte Wörter, die die automatische Trennung falsch zerlegt: weiche Trennstelle vorgeben
    for wort, fuge in TRENNSTELLEN.items():
        rumpf = rumpf.replace(wort, fuge)
        rumpf = rumpf.replace(wort.capitalize(), fuge[0].upper() + fuge[1:])
    # Checklisten mit Kästchen
    rumpf = re.sub(r"^- \[ \] (.*)$", lambda mm: div("Checkliste", "□ " + mm.group(1)), rumpf, flags=re.M)
    # Bildpfad und Breite
    rumpf = rumpf.replace("](../grafik/", "](" + str(GRAFIK) + "/")
    rumpf = re.sub(r"(!\[[^\]]*\]\([^)]*\))", r"\1{width=4.2in}", rumpf)
    # Glow-up-Balken nach dem Breitensatz einsetzen, ohne Bildunterschrift
    rumpf = re.sub(r"<!--\s*GLOWUP\s+(\d+)\s*-->",
                   lambda mm: div("GlowUp", f"![Glow-up-Level {mm.group(1)} Prozent]({GRAFIK}/glowup_{int(mm.group(1)):03d}.png){{width=3.4in}}\\ "), rumpf)
    rumpf = re.sub(r"<!--\s*LOUQR\s*-->", lambda mm: div("GlowUp", f"![QR-Code zu Lou]({GRAFIK}/lou_qr.png){{width=1.3in}}\\ "), rumpf)
    teile = [div("Kicker", kicker)]
    if nummer:
        teile.append(div("Kapitelnummer", nummer))
    teile.append(f"# {titel}\n")
    if motto:
        teile.append(div("Motto", motto))
    # Eröffnungsseite allein, Text beginnt auf der nächsten Seite
    teile.append('```{=openxml}\n<w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="20" w:lineRule="exact"/></w:pPr><w:r><w:br w:type="page"/></w:r></w:p>\n```\n')
    teile.append(rumpf)
    return "\n".join(teile), (kicker, nummer, titel)


def vorspann_md(toc_zeilen):
    t = []
    t.append(div("Buchtitel", "HIGH-TECH,\\\nHIGH VIBES,\\\nHAPPY LIFE"))
    t.append(div("Untertitel", UNTERTITEL))
    t.append(div("Untertitel2", "Wie moderne Technik deinen Alltag leichter und schöner macht"))
    t.append(div("Autorinnen", "Nicole Rohmeier-Schlass\\\n&\\\nDiana Becker-Rohmeier"))
    t.append(div("Impressumseite", "Copyright © 2025, aktualisierte Ausgabe 2027\\\nAlle Rechte vorbehalten.\\\nISBN: 9798283578439"))
    t.append(div("TOCTitel", "Inhalt"))
    t.append(toc_zeilen)
    t.append(div("Leerseite", "\u00a0"))
    t.append(div("Abschnittsende", "SECTIONBREAK"))
    return "\n".join(t)


def toc_tabelle(eintraege, seiten):
    zeilen = ["| | |", "|:" + "-" * 88 + "|" + "-" * 9 + ":|"]
    for (kicker, nummer, titel), seite in zip(eintraege, seiten):
        label = kicker.title() if not nummer else f"{int(nummer)}"
        links = f"**{label}** {titel}" if nummer or kicker != "EINLEITUNG" else f"**{titel}**"
        zeilen.append(f"| {links} | {seite} |")
    return "\n".join(zeilen) + "\n"

# ---------------------------------------------------------------- Vorlage (reference.docx)

FONT = "Inter"
KEINE_TRENNUNG = {"Heading1","Heading2","Heading3","Kicker","Kapitelnummer","Motto","Buchtitel","Untertitel","Untertitel2","Autorinnen","TOCTitel","BlockText","Checkliste"}
DISPLAY = "Inter Display Black"


def rpr(font=FONT, sz=None, bold=False, italic=False, color=None, caps=False, spacing=None):
    x = f'<w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:cs="{font}" w:eastAsia="{font}"/>'
    if bold: x += "<w:b/><w:bCs/>"
    if italic: x += "<w:i/><w:iCs/>"
    if caps: x += "<w:caps/>"
    if color: x += f'<w:color w:val="{color}"/>'
    if spacing is not None: x += f'<w:spacing w:val="{spacing}"/>'
    if sz: x += f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>'
    return f"<w:rPr>{x}</w:rPr>"


def pstyle(sid, name, ppr="", rp="", based="Normal", nxt=None, typ="paragraph"):
    if sid in KEINE_TRENNUNG:
        ppr = ppr.replace('<w:spacing', '<w:suppressAutoHyphens/><w:spacing', 1)
    nx = f'<w:next w:val="{nxt}"/>' if nxt else ""
    b = f'<w:basedOn w:val="{based}"/>' if based else ""
    return (f'<w:style w:type="{typ}" w:customStyle="1" w:styleId="{sid}"><w:name w:val="{name}"/>{b}{nx}'
            f'<w:qFormat/><w:pPr>{ppr}</w:pPr>{rp}</w:style>')


def styles_xml(orig):
    neue = {
        "Normal": pstyle("Normal", "Normal", '<w:widowControl/><w:spacing w:after="150" w:line="360" w:lineRule="auto"/><w:jc w:val="both"/>', rpr(sz=22, color="222222"), based=None),
        "BodyText": pstyle("BodyText", "Body Text", "", "", nxt="BodyText"),
        "FirstParagraph": pstyle("FirstParagraph", "First Paragraph", "", "", based="BodyText", nxt="BodyText"),
        "Compact": pstyle("Compact", "Compact", '<w:spacing w:after="50"/><w:jc w:val="left"/>', "", based="BodyText"),
        "Heading1": pstyle("Heading1", "heading 1", '<w:keepNext/><w:keepLines/><w:spacing w:before="0" w:after="200" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/><w:outlineLvl w:val="0"/>', rpr(font=DISPLAY, sz=44, color="111111", spacing=-10), nxt="BodyText"),
        "Heading2": pstyle("Heading2", "heading 2", '<w:keepNext/><w:keepLines/><w:spacing w:before="300" w:after="110" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/><w:outlineLvl w:val="1"/>', rpr(font=DISPLAY, sz=26, color="111111"), nxt="BodyText"),
        "Heading3": pstyle("Heading3", "heading 3", '<w:keepNext/><w:keepLines/><w:spacing w:before="200" w:after="60"/><w:jc w:val="left"/><w:outlineLvl w:val="2"/>', rpr(sz=18, bold=True, caps=True, color="444444", spacing=20), nxt="BodyText"),
        "BlockText": pstyle("BlockText", "Block Text", '<w:pBdr><w:top w:val="single" w:sz="4" w:space="6" w:color="F1F1F1"/><w:left w:val="single" w:sz="24" w:space="8" w:color="222222"/><w:bottom w:val="single" w:sz="4" w:space="6" w:color="F1F1F1"/><w:right w:val="single" w:sz="4" w:space="6" w:color="F1F1F1"/></w:pBdr><w:shd w:val="clear" w:color="auto" w:fill="F1F1F1"/><w:spacing w:before="80" w:after="240" w:line="320" w:lineRule="auto"/><w:ind w:left="170" w:right="130"/><w:jc w:val="left"/>', rpr(sz=20, color="222222")),
        "Kicker": pstyle("Kicker", "Kicker", '<w:keepNext/><w:spacing w:before="2800" w:after="0"/><w:jc w:val="left"/>', rpr(sz=15, bold=True, color="888888", spacing=60)),
        "Kapitelnummer": pstyle("Kapitelnummer", "Kapitelnummer", '<w:keepNext/><w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/>', rpr(font=DISPLAY, sz=120, color="C9C9C9")),
        "Motto": pstyle("Motto", "Motto", '<w:pBdr><w:top w:val="single" w:sz="6" w:space="10" w:color="222222"/></w:pBdr><w:spacing w:before="60" w:after="420" w:line="280" w:lineRule="auto"/><w:jc w:val="left"/>', rpr(sz=20, italic=True, color="555555")),
        "Checkliste": pstyle("Checkliste", "Checkliste", '<w:spacing w:after="80"/><w:ind w:left="284" w:hanging="284"/><w:jc w:val="left"/>', rpr(sz=22)),
        "Buchtitel": pstyle("Buchtitel", "Buchtitel", '<w:spacing w:before="1800" w:after="280" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/>', rpr(font=DISPLAY, sz=36, color="111111")),
        "Untertitel": pstyle("Untertitel", "Untertitel", '<w:pBdr><w:top w:val="single" w:sz="12" w:space="10" w:color="111111"/></w:pBdr><w:spacing w:after="240" w:line="276" w:lineRule="auto"/><w:jc w:val="left"/>', rpr(sz=56, bold=True, color="111111")),
        "Untertitel2": pstyle("Untertitel2", "Untertitel 2", '<w:spacing w:after="1500" w:line="300" w:lineRule="auto"/><w:jc w:val="left"/>', rpr(sz=36, color="555555")),
        "Autorinnen": pstyle("Autorinnen", "Autorinnen", '<w:spacing w:after="0" w:line="300" w:lineRule="auto"/><w:jc w:val="left"/>', rpr(sz=20, bold=True, color="333333")),
        "Impressumseite": pstyle("Impressumseite", "Impressumseite", '<w:pageBreakBefore/><w:spacing w:before="8400" w:after="0" w:line="280" w:lineRule="auto"/><w:jc w:val="left"/>', rpr(sz=16, color="555555")),
        "TOCTitel": pstyle("TOCTitel", "Inhalt Titel", '<w:pageBreakBefore/><w:spacing w:before="600" w:after="300"/><w:jc w:val="left"/>', rpr(font=DISPLAY, sz=44, color="111111")),
        "Leerseite": pstyle("Leerseite", "Leerseite", '<w:pageBreakBefore/>', rpr(sz=2)),
        "Abschnittsende": pstyle("Abschnittsende", "Abschnittsende", "", rpr(sz=2)),
        "ImageCaption": pstyle("ImageCaption", "Image Caption", '<w:spacing w:before="60" w:after="200"/><w:jc w:val="center"/>', rpr(sz=15, italic=True, color="777777")),
        "GlowUp": pstyle("GlowUp", "GlowUp", '<w:keepNext/><w:spacing w:before="120" w:after="200"/><w:jc w:val="left"/>', ""),
        "CaptionedFigure": pstyle("CaptionedFigure", "Captioned Figure", '<w:keepNext/><w:spacing w:before="120" w:after="60"/><w:jc w:val="center"/>', ""),
        "Figure": pstyle("Figure", "Figure", '<w:spacing w:before="120" w:after="120"/><w:jc w:val="center"/>', ""),
    }
    s = orig
    # Standardschrift und Sprache
    s = re.sub(r"<w:rPrDefault>.*?</w:rPrDefault>",
               '<w:rPrDefault><w:rPr><w:rFonts w:ascii="Inter" w:hAnsi="Inter" w:cs="Inter" w:eastAsia="Inter"/>'
               '<w:sz w:val="22"/><w:szCs w:val="22"/><w:lang w:val="de-DE" w:eastAsia="de-DE" w:bidi="ar-SA"/></w:rPr></w:rPrDefault>', s, flags=re.S)
    for sid, xml in neue.items():
        pat = re.compile(r'<w:style [^>]*w:styleId="%s"[^>]*>.*?</w:style>' % sid, re.S)
        if pat.search(s):
            s = pat.sub(lambda m: xml, s, count=1)
        else:
            s = s.replace("</w:styles>", xml + "</w:styles>")
    # Tabellenstil: feine Linien
    tab = ('<w:style w:type="table" w:styleId="Table"><w:name w:val="Table"/><w:basedOn w:val="TableNormal"/><w:pPr><w:suppressAutoHyphens/><w:spacing w:before="40" w:after="40" w:line="260" w:lineRule="auto"/><w:jc w:val="left"/></w:pPr>'
           '<w:rPr><w:sz w:val="17"/></w:rPr><w:tblPr><w:tblBorders><w:top w:val="single" w:sz="8" w:color="222222"/><w:bottom w:val="single" w:sz="8" w:color="222222"/>'
           '<w:insideH w:val="single" w:sz="4" w:color="BBBBBB"/></w:tblBorders><w:tblCellMar><w:left w:w="80" w:type="dxa"/><w:right w:w="80" w:type="dxa"/></w:tblCellMar></w:tblPr>'
           '<w:tblStylePr w:type="firstRow"><w:rPr><w:b/></w:rPr></w:tblStylePr></w:style>')
    s = re.sub(r'<w:style w:type="table" [^>]*w:styleId="Table".*?</w:style>', tab, s, flags=re.S)
    return s


def vorlage_bauen():
    ref = TMP / "reference.docx"
    subprocess.run(["pandoc", "-o", str(ref), "--print-default-data-file", "reference.docx"], check=True)
    z = zipfile.ZipFile(ref)
    teile = {n: z.read(n) for n in z.namelist()}
    teile["word/styles.xml"] = styles_xml(teile["word/styles.xml"].decode()).encode()
    neu = TMP / "vorlage.docx"
    with zipfile.ZipFile(neu, "w", zipfile.ZIP_DEFLATED) as o:
        for n, b in teile.items():
            o.writestr(n, b)
    return neu

# ---------------------------------------------------------------- Nachbearbeitung der docx

W = 8820; H = 13320  # 6,125 x 9,25 Zoll in Twips
RAND = '<w:pgMar w:top="1370" w:right="1400" w:bottom="1560" w:left="1260" w:header="600" w:footer="820" w:gutter="0"/>'

FOOTER = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
          '<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
          '<w:p><w:pPr><w:jc w:val="center"/></w:pPr><w:r>' + rpr(sz=15, color="777777") + '<w:fldChar w:fldCharType="begin"/></w:r>'
          '<w:r>' + rpr(sz=15, color="777777") + '<w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
          '<w:r>' + rpr(sz=15, color="777777") + '<w:fldChar w:fldCharType="separate"/></w:r><w:r>' + rpr(sz=15, color="777777") + '<w:t>1</w:t></w:r>'
          '<w:r>' + rpr(sz=15, color="777777") + '<w:fldChar w:fldCharType="end"/></w:r></w:p></w:ftr>')

SCHRIFTEN = [("Inter", {"Regular": "Inter-Regular", "Bold": "Inter-Bold", "Italic": "Inter-Italic", "BoldItalic": "Inter-BoldItalic"}),
             ("Inter Display Black", {"Regular": "InterDisplay-Black"})]


def obfuskieren(daten, guid):
    key = bytes.fromhex(guid.replace("-", ""))[::-1]
    b = bytearray(daten)
    for i in range(32):
        b[i] ^= key[i % 16]
    return bytes(b)


def nachbearbeiten(src, dst, leer_vor=()):
    z = zipfile.ZipFile(src)
    teile = {n: z.read(n) for n in z.namelist()}
    doc = teile["word/document.xml"].decode()

    # Fußzeile anlegen
    teile["word/footer1.xml"] = FOOTER.encode()
    teile["word/footer2.xml"] = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:p/></w:ftr>').encode()
    rels = teile["word/_rels/document.xml.rels"].decode()
    rels = rels.replace("</Relationships>", '<Relationship Id="rIdFtr1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/><Relationship Id="rIdFtr2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer2.xml"/></Relationships>')
    teile["word/_rels/document.xml.rels"] = rels.encode()
    ct = teile["[Content_Types].xml"].decode()
    ct = ct.replace("</Types>", '<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>'
                    '<Override PartName="/word/footer2.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>'
                    '<Default Extension="odttf" ContentType="application/vnd.openxmlformats-officedocument.obfuscatedFont"/>'
                    + ('' if 'Extension="png"' in ct else '<Default Extension="png" ContentType="image/png"/>') + '</Types>')
    teile["[Content_Types].xml"] = ct.encode()

    # Abschnitte: Vorspann ohne Seitenzahl, Hauptteil ab Seite 1
    sect_vor = f'<w:sectPr><w:pgSz w:w="{W}" w:h="{H}"/>{RAND}<w:cols w:space="720"/></w:sectPr>'
    def sect(start=False, leer=False):
        nr = '<w:pgNumType w:start="1"/>' if start else ""
        fuss = ('<w:footerReference w:type="default" r:id="rIdFtr2"/><w:footerReference w:type="first" r:id="rIdFtr2"/>' if leer
                else '<w:footerReference w:type="default" r:id="rIdFtr1"/><w:footerReference w:type="first" r:id="rIdFtr2"/>')
        return (f'<w:sectPr>{fuss}<w:type w:val="nextPage"/>'
                f'<w:pgSz w:w="{W}" w:h="{H}"/>{RAND}{nr}<w:cols w:space="720"/><w:titlePg/></w:sectPr>')
    winzig = '<w:spacing w:before="0" w:after="0" w:line="20" w:lineRule="exact"/>'
    m = re.search(r'<w:p>(?:(?!</w:p>).)*?SECTIONBREAK.*?</w:p>', doc, flags=re.S)
    doc = doc[:m.start()] + f'<w:p><w:pPr>{sect_vor}</w:pPr></w:p>' + doc[m.end():]
    # Jedes Kapitel beginnt als eigener Abschnitt auf einer rechten Seite
    kicker = [k.start() for k in re.finditer(r'<w:p>(?:(?!</w:p>).)*?<w:pStyle w:val="Kicker"', doc, flags=re.S)]
    for i, pos in reversed(list(enumerate(kicker))):
        if i == 0:
            continue
        einschub = f'<w:p><w:pPr>{winzig}{sect(start=(i == 1))}</w:pPr></w:p>'
        if i in leer_vor:
            # eigene Leerseite ohne Seitenzahl, damit der Auftakt rechts steht
            einschub += f'<w:p><w:pPr>{winzig}{sect(leer=True)}</w:pPr></w:p>'
        doc = doc[:pos] + einschub + doc[pos:]
    def tabelle_anpassen(m):
        cols = [int(x) for x in re.findall(r'<w:gridCol w:w="(\d+)"', m.group(0))]
        summe = sum(cols) or 1
        neu_cols = "".join(f'<w:gridCol w:w="{round(c * 6160 / summe)}"/>' for c in cols)
        return '<w:tblGrid>' + neu_cols + '</w:tblGrid>'
    doc = re.sub(r'<w:tblGrid>.*?</w:tblGrid>', tabelle_anpassen, doc, flags=re.S)
    doc = re.sub(r'<w:rStyle w:val="Markiert" ?/>', '<w:highlight w:val="yellow"/>', doc)
    def zusammenhalten(m):
        p = m.group(0)
        runs = re.findall(r'<w:r>.*?</w:r>', p, flags=re.S)
        text = "".join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', p))
        if runs and len(text.strip()) < 70 and all("<w:b />" in r or "<w:b/>" in r for r in runs if re.search(r'<w:t[^>]*>[^<]*\S', r)):
            return re.sub(r'(<w:pStyle w:val="[^"]*" ?/>)', r'\1<w:keepNext/>', p, count=1)
        return p
    doc = re.sub(r'<w:p>(?:(?!</w:p>).)*?<w:pStyle w:val="(?:BodyText|FirstParagraph)" ?/>.*?</w:p>', zusammenhalten, doc, flags=re.S)
    # Kästen zusammenhalten: keine Kastenzeile allein am Seitenende, kein Kasten über zwei Seiten
    absaetze = re.split(r'(<w:p>(?:(?!</w:p>).)*?</w:p>)', doc, flags=re.S)
    idx = [k for k, t in enumerate(absaetze) if t.startswith('<w:p>')]
    for n, k in enumerate(idx):
        if '<w:pStyle w:val="BlockText"' not in absaetze[k]:
            continue
        zusatz = '<w:keepLines/>'
        if n + 1 < len(idx) and '<w:pStyle w:val="BlockText"' in absaetze[idx[n + 1]] and not absaetze[k + 1].strip():
            zusatz = '<w:keepNext/>' + zusatz
        absaetze[k] = re.sub(r'(<w:pStyle w:val="BlockText" ?/>)', r'\1' + zusatz, absaetze[k], count=1)
    doc = "".join(absaetze)
    # Absätze mit festen Zeilenumbrüchen (Adresse) linksbündig, damit nichts auseinandergezogen wird
    doc = re.sub(r'<w:p>(?:(?!</w:p>).)*?<w:br />.*?</w:p>',
                 lambda mm: mm.group(0).replace('</w:pPr>', '<w:jc w:val="left"/></w:pPr>', 1) if '<w:jc ' not in mm.group(0) else mm.group(0),
                 doc, flags=re.S)
    doc = doc.replace('</w:tbl>', '</w:tbl><w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="200" w:lineRule="exact"/></w:pPr></w:p>')
    doc = re.sub(r'<w:tblW w:type="auto" w:w="0" />', '<w:tblW w:type="pct" w:w="5000" /><w:tblLayout w:type="fixed" />', doc)
    doc = re.sub(r"(<w:sectPr\s*/>|<w:sectPr\b[^/]*?>.*?</w:sectPr>)\s*</w:body>", lambda _m: sect() + "</w:body>", doc, flags=re.S)
    # Kicker direkt nach dem Abschnittswechsel braucht keinen eigenen Seitenumbruch
    teile["word/document.xml"] = doc.encode()

    # Schriften einbetten
    ft_rels, ft_fonts = [], []
    rid = 1
    for name, schnitte in SCHRIFTEN:
        emb = ""
        for schnitt, datei in schnitte.items():
            guid = str(uuid.uuid4()).upper()
            daten = (HIER / "fonts" / f"{datei}.ttf").read_bytes()
            teile[f"word/fonts/font{rid}.odttf"] = obfuskieren(daten, guid)
            ft_rels.append(f'<Relationship Id="rIdF{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/font" Target="fonts/font{rid}.odttf"/>')
            emb += f'<w:embed{schnitt} r:id="rIdF{rid}" w:fontKey="{{{guid}}}"/>'
            rid += 1
        ft_fonts.append(f'<w:font w:name="{name}"><w:charset w:val="00"/><w:family w:val="swiss"/><w:pitch w:val="variable"/>{emb}</w:font>')
    ft = teile["word/fontTable.xml"].decode()
    for name, _ in SCHRIFTEN:
        ft = re.sub(r'<w:font w:name="%s">.*?</w:font>' % re.escape(name), "", ft, flags=re.S)
    if "xmlns:r=" not in ft.split(">", 2)[1]:
        ft = ft.replace("<w:fonts ", '<w:fonts xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" ', 1)
    ft = ft.replace("</w:fonts>", "".join(ft_fonts) + "</w:fonts>")
    teile["word/fontTable.xml"] = ft.encode()
    teile["word/_rels/fontTable.xml.rels"] = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                                             + "".join(ft_rels) + "</Relationships>").encode()

    # Einstellungen: Schriften einbetten, Silbentrennung
    st = teile["word/settings.xml"].decode()
    st = re.sub(r"(<w:zoom[^>]*/>)", r"\1<w:embedTrueTypeFonts/><w:mirrorMargins/>", st, count=1)
    if "<w:embedTrueTypeFonts/>" not in st:
        st = re.sub(r"(<w:settings[^>]*>)", r"\1<w:embedTrueTypeFonts/>", st, count=1)
    st = re.sub(r"(<w:defaultTabStop[^>]*/>)", r'\1<w:autoHyphenation/><w:consecutiveHyphenLimit w:val="2"/><w:hyphenationZone w:val="283"/>', st, count=1)
    teile["word/settings.xml"] = st.encode()

    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as o:
        for n, b in teile.items():
            if n.endswith("/"):
                continue
            o.writestr(n, b)

# ---------------------------------------------------------------- Bauen und Seiten zählen

def bauen(toc_seiten=None, leer_vor=()):
    teile, eintraege = [], []
    for d in DATEIEN:
        md, e = kapitel_md(d)
        teile.append(md); eintraege.append(e)
    seiten = toc_seiten or ["00"] * len(eintraege)
    gesamt = vorspann_md(toc_tabelle(eintraege, seiten)) + "\n\n" + "\n\n".join(teile)
    (TMP / "buch.md").write_text(gesamt, encoding="utf-8")
    roh = TMP / "roh.docx"
    subprocess.run(["pandoc", str(TMP / "buch.md"), "-f", "markdown+task_lists", "-o", str(roh),
                    "--reference-doc", str(vorlage_bauen())], check=True)
    ziel = OUT / (os.environ.get("NAME", "High_Tech_High_Vibes_Happy_Life_Stand_2026") + ".docx")
    nachbearbeiten(roh, ziel, leer_vor)
    return ziel, eintraege


def pdf_rendern(docx):
    subprocess.run(["soffice", "--headless", "--convert-to", 'pdf:writer_pdf_Export:{"IsSkipEmptyPages":{"type":"boolean","value":"false"}}', "--outdir", str(OUT), str(docx)],
                   check=True, capture_output=True)
    return OUT / (docx.stem + ".pdf")


def seiten_finden(pdf, eintraege):
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout).group(1))
    texte = [subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), "-layout", str(pdf), "-"], capture_output=True, text=True).stdout for i in range(1, n + 1)]
    # Erste Seite mit Seitenzahl 1 ist die Einleitung
    start = next(i for i, t in enumerate(texte) if i > 2 and eintraege[0][2] in t and "Inhalt" not in t)
    seiten, ab = [], start
    for kicker, nummer, titel in eintraege:
        wort = titel.split()[0]
        for i in range(ab, n):
            t = texte[i]
            if nummer:
                treffer = re.search(r"^\s*%s\s*$" % nummer, t, re.M) and wort in t
            else:
                # Auftaktseite ohne Nummer: ganzer Titel auf einer fast leeren Seite
                zeilen = [" ".join(z.split()) for z in t.splitlines()]
                treffer = " ".join(titel.split()) in zeilen and len(t.split()) < 60
            if treffer:
                seiten.append(str(i - start + 1)); ab = i + 1; break
        else:
            seiten.append("?")
    return n, start, seiten


if __name__ == "__main__":
    # Lauf 1 ohne Leerseiten: wo landen die Auftakte?
    docx, eintraege = bauen()
    pdf = pdf_rendern(docx)
    n, start, seiten = seiten_finden(pdf, eintraege)
    # Jeder Auftakt soll auf einer ungeraden Seite stehen. Eine Leerseite verschiebt alles Folgende um eins.
    leer, versatz = set(), 0
    for i, s in enumerate(seiten):
        if i == 0 or not s.isdigit():
            continue
        if (int(s) + versatz) % 2 == 0:
            leer.add(i); versatz += 1
    docx, _ = bauen(seiten, leer)
    pdf = pdf_rendern(docx)
    n, start, seiten = seiten_finden(pdf, eintraege)
    docx, _ = bauen(seiten, leer)
    pdf = pdf_rendern(docx)
    n2, start2, seiten2 = seiten_finden(pdf, eintraege)
    print(json.dumps({"pdf_seiten": n2, "vorspann": start2, "kapitelstart": seiten2}, ensure_ascii=False))
