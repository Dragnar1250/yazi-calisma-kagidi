# Resmi MEB TemelYazi OTF (CFF) -> TTF (quadratic). Şekil aynı kalır; yalnız eğri biçimi değişir (jsPDF TrueType ister).
import sys, json
from fontTools.ttLib import TTFont, newTable
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools import subset

KEEP = "abcçdefgğhıijklmnoöprsştuüvyzqwxABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZQWX0123456789 .,;:!?-–'\"()/+=<>×÷%₺…‘’“”"
def conv(src, dst, family):
    f = TTFont(src)
    # alt küme
    opt = subset.Options(); opt.name_IDs = ['*']; opt.notdef_outline = True; opt.layout_features = []; opt.hinting = False; opt.desubroutinize = True
    s = subset.Subsetter(opt); s.populate(unicodes=[ord(c) for c in KEEP]); s.subset(f)
    gs = f.getGlyphSet(); order = f.getGlyphOrder()
    glyf = newTable('glyf'); glyf.glyphOrder = order; glyf.glyphs = {}
    for g in order:
        pen = TTGlyphPen(gs); gs[g].draw(Cu2QuPen(pen, 1.0, reverse_direction=True)); glyf.glyphs[g] = pen.glyph()
    del f['CFF ']
    if 'VORG' in f: del f['VORG']
    f['glyf'] = glyf; f['loca'] = newTable('loca')
    f['maxp'] = newTable('maxp'); m = f['maxp']; m.tableVersion = 0x00010000
    for k in ('numGlyphs','maxPoints','maxContours','maxCompositePoints','maxCompositeContours','maxZones','maxTwilightPoints','maxStorage','maxFunctionDefs','maxInstructionDefs','maxStackElements','maxSizeOfInstructions','maxComponentElements','maxComponentDepth'): setattr(m, k, 0)
    m.maxZones = 1; m.numGlyphs = len(order)
    f['head'].glyphDataFormat = 0; f['head'].indexToLocFormat = 0
    f['post'].formatType = 2.0; f['post'].extraNames = []; f['post'].mapping = {}; f['post'].glyphOrder = order
    f.sfntVersion = '\x00\x01\x00\x00'
    # ad tablosu: Windows'ta karışmasın diye özgün adlar korunur
    f.save(dst)
    t = TTFont(dst); cm = t.getBestCmap(); hm = t['hmtx'].metrics
    return {chr(u): hm[g][0] for u, g in cm.items()}
W = {}
for key, src, dst in [('duz','TemelYazi-Bold.otf','TemelYazi-Bold.ttf'), ('ince','TemelYazi.otf','TemelYazi-Regular.ttf'),
                      ('kesik','TemelYazi-KesikCizgi.otf','TemelYazi-KesikCizgi.ttf'), ('kontur','TemelYazi-KesikKontur.otf','TemelYazi-KesikKontur.ttf'),
                      ('kilavuz','TemelYazi-Kilavuz.otf','TemelYazi-Kilavuz.ttf')]:
    W[key] = conv('/home/claude/meb/' + src, 'fonts/' + dst, key)
json.dump(W, open('fonts/widths.json', 'w'), ensure_ascii=False)
import os
for n in sorted(os.listdir('fonts')): print(n, os.path.getsize('fonts/' + n))
