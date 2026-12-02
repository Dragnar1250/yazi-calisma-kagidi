"""skel.json orta çizgilerinden kesik / noktalı TemelYazi fontları üretir (TTF + WOFF2)."""
import json, sys, math
import numpy as np
from shapely.geometry import LineString, Point, Polygon, MultiPolygon
from shapely.ops import unary_union
from shapely.geometry.polygon import orient
from fontTools.ttLib import TTFont
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen

SRC = 'src/TemelYazi-Harf.woff2'
src = TTFont(SRC); cm = src.getBestCmap(); hm = src['hmtx']
sk = json.load(open('skel.json'))

def plen(P):
    P = np.asarray(P, float)
    return float(np.sum(np.hypot(*(P[1:] - P[:-1]).T))) if len(P) > 1 else 0.0

def sub(P, a, b):
    """Polilinin [a,b] uzunluk aralığındaki parçası."""
    P = np.asarray(P, float)
    seg = np.hypot(*(P[1:] - P[:-1]).T); cum = np.concatenate([[0], np.cumsum(seg)])
    def at(s):
        i = int(np.clip(np.searchsorted(cum, s) - 1, 0, len(seg) - 1))
        t = 0 if seg[i] == 0 else (s - cum[i]) / seg[i]
        return P[i] + (P[i+1] - P[i]) * np.clip(t, 0, 1)
    pts = [at(a)] + [P[i] for i in range(len(P)) if a < cum[i] < b] + [at(b)]
    return pts

def dash_shapes(P, closed, dash, gap, w):
    L = plen(P); shapes = []
    r = w / 2
    if dash <= 0:  # noktalı
        if closed:
            n = max(3, round(L / gap)); step = L / n; starts = [i * step for i in range(n)]
        else:
            n = max(1, round(L / gap)); step = L / n; starts = [i * step for i in range(n + 1)]
        for s in starts:
            p = sub(P, s, s)[0]; shapes.append(Point(p).buffer(r, resolution=3))
        return shapes
    period = dash + gap
    if closed:
        n = max(2, round(L / period)); per = L / n; d = per * dash / period
        for i in range(n):
            a = i * per; shapes.append(LineString(sub(P, a, a + d)).buffer(r, cap_style=1, join_style=1, resolution=4))
    else:
        if L <= dash * 1.3:
            shapes.append(LineString(sub(P, 0, L)).buffer(r, cap_style=1, join_style=1, resolution=4)); return shapes
        n = max(1, round((L - dash) / period))  # aralık sayısı; uçlar çizgiyle başlar/biter
        per = (L - dash) / n; d = dash * per / period if per < period else dash
        d = min(max(d, dash * 0.7), dash * 1.3)
        for i in range(n + 1):
            a = i * per
            if i == n: a = L - d
            shapes.append(LineString(sub(P, a, a + d)).buffer(r, cap_style=1, join_style=1, resolution=4))
    return shapes

def glyph_geom(ch, mode):
    g = sk.get(ch)
    if not g or (not g['paths'] and not g.get('dots')): return None
    shapes = [Point(x, y).buffer(PARAM[mode]['w'] * 0.85, resolution=6) for x, y, r in g.get('dots', [])]
    for p in g['paths']:
        P = np.array(p['p'], float)
        L = plen(P)
        if L < 40 and not p['c']:  # i/j/ö noktası, nokta işareti gibi küçük parçalar
            c = P.mean(axis=0)
            shapes.append(Point(c).buffer(PARAM[mode]['w'] * 0.9, resolution=5)); continue
        P2 = P[:-1] if p['c'] and np.hypot(*(P[0] - P[-1])) < 1e-6 else P
        if p['c']: P = np.vstack([P2, P2[:1]])
        pr = PARAM[mode]
        shapes += dash_shapes(P, p['c'], pr['dash'], pr['gap'], pr['w'])
    return unary_union(shapes)

PARAM = {
    'Kesik':   {'dash': 52, 'gap': 34, 'w': 26},
    'Noktali': {'dash': 0,  'gap': 46, 'w': 30},
}

def draw_geom(geom, pen):
    polys = [geom] if isinstance(geom, Polygon) else list(getattr(geom, 'geoms', []))
    for poly in polys:
        if poly.is_empty: continue
        poly = orient(poly, sign=-1.0)  # dış kontur saat yönü (TrueType)
        for ring in [poly.exterior] + list(poly.interiors):
            pts = [(round(x), round(y)) for x, y in list(ring.coords)[:-1]]
            ded = [pts[0]] + [q for i, q in enumerate(pts[1:]) if q != pts[i]]
            if len(ded) < 3: continue
            pen.moveTo(ded[0])
            for q in ded[1:]: pen.lineTo(q)
            pen.closePath()

def build(mode, display):
    order = ['.notdef', 'space'] + [f'uni{ord(c):04X}' for c in sk]
    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(order)
    cmap = {32: 'space'}; cmap.update({ord(c): f'uni{ord(c):04X}' for c in sk})
    fb.setupCharacterMap(cmap)
    glyphs = {}; metrics = {}
    p = TTGlyphPen(None); glyphs['.notdef'] = p.glyph(); metrics['.notdef'] = (500, 0)
    p = TTGlyphPen(None); glyphs['space'] = p.glyph(); metrics['space'] = (hm[cm[32]][0], 0)
    for c in sk:
        pen = TTGlyphPen(None)
        geom = glyph_geom(c, mode)
        if geom is not None and not geom.is_empty: draw_geom(geom, pen)
        gl = pen.glyph(); name = f'uni{ord(c):04X}'
        glyphs[name] = gl
        adv = hm[cm[ord(c)]][0]
        gl.recalcBounds(None) if hasattr(gl, 'recalcBounds') else None
        metrics[name] = (adv, getattr(gl, 'xMin', 0) or 0)
    fb.setupGlyf(glyphs)
    fb.setupHorizontalMetrics(metrics)
    so = src['OS/2']; sh = src['hhea']
    fb.setupHorizontalHeader(ascent=sh.ascent, descent=sh.descent)
    fam = f'TemelYazi {display}'
    fb.setupNameTable({
        'familyName': fam, 'styleName': 'Regular', 'uniqueFontIdentifier': f'{fam.replace(" ", "").replace("ı","i")};1.0',
        'fullName': fam, 'psName': fam.replace(' ', '').replace('ı','i') + '-Regular', 'version': 'Version 1.000',
        'manufacturer': 'HBY Tasarım (TemelYazi) — kesik/noktalı türev',
        'designer': 'Hasan Basri Yılmaz (TemelYazi); orta çizgi türevi',
        'description': 'MEB TYMM TemelYazi harflerinin orta çizgisinden üretilmiş izleme (yazı çalışması) yazı tipi.',
    })
    fb.setupOS2(sTypoAscender=so.sTypoAscender, sTypoDescender=so.sTypoDescender, sTypoLineGap=so.sTypoLineGap,
                usWinAscent=so.usWinAscent, usWinDescent=so.usWinDescent, sxHeight=so.sxHeight, sCapHeight=so.sCapHeight,
                fsType=0, achVendID='TYZK', usWeightClass=400, fsSelection=0x40)
    fb.setupPost()
    fb.font['head'].macStyle = 0
    # GPOS kerning'i kaynaktan al (glif adlarını eşle)
    fb.save(f'out/TemelYazi-{mode}.ttf')
    f = TTFont(f'out/TemelYazi-{mode}.ttf'); f.flavor = 'woff2'; f.save(f'out/TemelYazi-{mode}.woff2')
    print(mode, 'ok')

import os; os.makedirs('out', exist_ok=True)
build('Kesik', 'Kesik')
build('Noktali', 'Noktalı')
