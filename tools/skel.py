"""TemelYazi glif konturlarından orta çizgi (iskelet) polilinleri çıkarır -> skel.json"""
import json, sys, numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from PIL import Image, ImageDraw
from skimage.morphology import skeletonize
from scipy import ndimage

SRC = sys.argv[1]
S = 4.0            # piksel / font birimi oranı tersine: 1 birim = 1/S px?  -> px = unit / UNIT
UNIT = 1.0         # 1 font birimi = 1 px (1000 em -> 1000 px)
PAD = 60
f = TTFont(SRC)
cm = f.getBestCmap(); gs = f.getGlyphSet()

def flatten(rec, steps=24):
    polys, cur = [], []
    p0 = None
    for op, args in rec.value:
        if op == 'moveTo':
            cur = [args[0]]; p0 = args[0]
        elif op == 'lineTo':
            cur.append(args[0])
        elif op == 'curveTo':
            a = cur[-1]; b, c, d = args
            for i in range(1, steps + 1):
                t = i / steps; mt = 1 - t
                cur.append((mt**3*a[0]+3*mt*mt*t*b[0]+3*mt*t*t*c[0]+t**3*d[0],
                            mt**3*a[1]+3*mt*mt*t*b[1]+3*mt*t*t*c[1]+t**3*d[1]))
        elif op == 'qCurveTo':
            # basit: ikinci dereceden çoklu
            pts = [cur[-1]] + list(args)
            # TrueType implied on-curve
            ons = []
            for i in range(1, len(pts) - 1):
                ctrl = pts[i]; nxt = pts[i+1] if i+1 == len(pts)-1 else ((pts[i][0]+pts[i+1][0])/2, (pts[i][1]+pts[i+1][1])/2)
                a = cur[-1]
                for k in range(1, steps+1):
                    t = k/steps; mt = 1-t
                    cur.append((mt*mt*a[0]+2*mt*t*ctrl[0]+t*t*nxt[0], mt*mt*a[1]+2*mt*t*ctrl[1]+t*t*nxt[1]))
        elif op in ('closePath', 'endPath'):
            if cur: polys.append(cur)
            cur = []
    if cur: polys.append(cur)
    return polys

def neighbors(sk, y, x):
    out = []
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dy == 0 and dx == 0: continue
            yy, xx = y+dy, x+dx
            if 0 <= yy < sk.shape[0] and 0 <= xx < sk.shape[1] and sk[yy, xx]:
                out.append((yy, xx))
    return out

def trace(sk):
    """İskelet pikselleri -> düğümden düğüme poliline."""
    sk = sk.copy()
    pts = list(zip(*np.nonzero(sk)))
    deg = {p: len(neighbors(sk, *p)) for p in pts}
    nodes = {p for p, d in deg.items() if d != 2}
    visited_edges = set()
    paths = []
    def edge_key(a, b): return (a, b) if a < b else (b, a)
    for n in nodes:
        for nb in neighbors(sk, *n):
            if edge_key(n, nb) in visited_edges: continue
            path = [n, nb]; visited_edges.add(edge_key(n, nb))
            prev, cur = n, nb
            while cur not in nodes:
                nxts = [q for q in neighbors(sk, *cur) if q != prev and edge_key(cur, q) not in visited_edges]
                if not nxts: break
                nx = nxts[0]
                visited_edges.add(edge_key(cur, nx)); path.append(nx); prev, cur = cur, nx
            paths.append(path)
    # düğümsüz döngüler (o, 0 gibi)
    for p in pts:
        if p in nodes: continue
        nbs = neighbors(sk, *p)
        if all(edge_key(p, q) in visited_edges for q in nbs): continue
        start = p; path = [p]; prev = None; cur = p
        while True:
            nxts = [q for q in neighbors(sk, *cur) if q != prev and edge_key(cur, q) not in visited_edges]
            if not nxts: break
            nx = nxts[0]; visited_edges.add(edge_key(cur, nx)); path.append(nx); prev, cur = cur, nx
            if cur == start: break
        if len(path) > 2: paths.append(path)
    return paths

def rdp(points, eps):
    if len(points) < 3: return points
    a, b = np.array(points[0], float), np.array(points[-1], float)
    ab = b - a; L = np.hypot(*ab)
    dmax, idx = 0, 0
    for i in range(1, len(points)-1):
        p = np.array(points[i], float)
        d = np.hypot(*(p-a)) if L == 0 else abs(ab[0]*(a[1]-p[1]) - ab[1]*(a[0]-p[0])) / L
        if d > dmax: dmax, idx = d, i
    if dmax > eps:
        return rdp(points[:idx+1], eps)[:-1] + rdp(points[idx:], eps)
    return [points[0], points[-1]]

def smooth(path, it=3):
    P = np.array(path, float)
    closed = len(P) > 3 and np.hypot(*(P[0]-P[-1])) < 2
    for _ in range(it):
        Q = P.copy()
        if closed:
            Q[1:-1] = (P[:-2] + 2*P[1:-1] + P[2:]) / 4
            Q[0] = Q[-1] = (P[-2] + 2*P[0] + P[1]) / 4
        else:
            Q[1:-1] = (P[:-2] + 2*P[1:-1] + P[2:]) / 4
        P = Q
    return P.tolist()


sys.path.insert(0, "/home/claude/work")
from graph import process, smooth as gsmooth, rdp as grdp
EXT = float(sys.argv[2]) if len(sys.argv) > 2 else 0.45
result = {}
chars = [chr(c) for c in sorted(cm) if chr(c) != ' ']
for ch in chars:
    g = gs[cm[ord(ch)]]
    rec = DecomposingRecordingPen(gs); g.draw(rec)
    polys = flatten(rec)
    W = int(g.width + 2*PAD); H = int(1400 + 2*PAD)
    def tr(p): return (p[0] + PAD, (1000 - p[1]) + PAD)
    arr = np.zeros((H, W), bool)
    for poly in polys:
        if len(poly) < 3: continue
        m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon([tr(p) for p in poly], fill=1)
        arr ^= np.array(m, bool)
    if not arr.any():
        result[ch] = {'w': g.width, 'paths': []}; continue
    lab, nlab = ndimage.label(arr, structure=np.ones((3,3)))
    dots = []
    for k, sl in enumerate(ndimage.find_objects(lab), 1):
        hh = sl[0].stop - sl[0].start; ww = sl[1].stop - sl[1].start
        if max(hh, ww) < 130 and min(hh, ww) < 85:
            ys, xs = np.nonzero(lab[sl] == k)
            cy = ys.mean() + sl[0].start; cx = xs.mean() + sl[1].start
            dots.append([round(cx - PAD, 1), round(1000 - (cy - PAD), 1), round((hh + ww) / 4, 1)])
            arr[lab == k] = False
    if not arr.any():
        result[ch] = {'w': g.width, 'paths': [], 'dots': dots}; continue
    dist = ndimage.distance_transform_edt(arr)
    sk = skeletonize(arr)
    sw = float(np.median(dist[sk]) * 2)
    segs = process(sk, T=sw * 0.95)
    out = []
    for sg in segs:
        P = np.array([(x - PAD, 1000 - (y - PAD)) for (y, x) in sg['pts']], float)
        if len(P) < 2: continue
        P = gsmooth(P, sg['closed'], it=6)
        P = grdp(P, 1.2)
        if not sg['closed']:
            for end, flag in ((0, sg['leafA']), (-1, sg['leafB'])):
                if not flag: continue
                if end == 0: a, b = P[0], P[min(3, len(P)-1)]
                else: a, b = P[-1], P[max(-4, -len(P))]
                v = a - b; n = np.hypot(*v)
                if n > 0:
                    newp = a + v / n * sw * EXT
                    P = np.vstack([newp, P]) if end == 0 else np.vstack([P, newp])
        out.append({'p': [[round(x, 1), round(y, 1)] for x, y in P], 'c': bool(sg['closed'])})
    result[ch] = {'w': g.width, 'paths': out, 'sw': sw, 'dots': dots}
    print(ch, len(out), end=' | ', file=sys.stderr)
json.dump(result, open('skel.json', 'w'))
