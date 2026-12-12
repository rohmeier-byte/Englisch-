"""Wandelt Inter (OTF, CFF) in TrueType um, damit Word die Schrift einbetten kann (nach dem fontTools-Rezept otf2ttf)."""
import sys
from fontTools.ttLib import TTFont, newTable
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen

def otf_to_ttf(src, dst, max_err=1.0):
    font = TTFont(src)
    glyphOrder = font.getGlyphOrder()
    gs = font.getGlyphSet()
    glyf = newTable("glyf"); glyf.glyphOrder = glyphOrder; glyf.glyphs = {}
    for name in glyphOrder:
        pen = TTGlyphPen(gs)
        gs[name].draw(Cu2QuPen(pen, max_err, reverse_direction=True))
        glyf[name] = pen.glyph()
    font["loca"] = newTable("loca"); font["glyf"] = glyf
    font["maxp"].tableVersion = 0x00010000
    for k in ("maxZones","maxTwilightPoints","maxStorage","maxFunctionDefs","maxInstructionDefs","maxStackElements","maxSizeOfInstructions","maxComponentElements"):
        setattr(font["maxp"], k, 0)
    font["maxp"].maxZones = 1
    font["head"].indexToLocFormat = 0; font["head"].glyphDataFormat = 0
    font["post"].formatType = 2.0; font["post"].extraNames = []; font["post"].mapping = {}
    font["post"].glyphOrder = glyphOrder
    del font["CFF "]
    if "VORG" in font: del font["VORG"]
    font["OS/2"].fsType = 0  # OFL: Einbetten erlaubt
    font.sfntVersion = "\x00\x01\x00\x00"
    font.save(dst)

if __name__ == "__main__":
    otf_to_ttf(sys.argv[1], sys.argv[2])
