"""skel.py'nin iskeletini grafa çevirip budar, birleştirir, yumuşatır."""
import numpy as np
from scipy import ndimage

N8 = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]

def build_graph(sk):
    H, W = sk.shape
    pix = set(zip(*np.nonzero(sk)))
    def nbs(p):
        return [(p[0]+dy, p[1]+dx) for dy, dx in N8 if (p[0]+dy, p[1]+dx) in pix]
    deg = {p: len(nbs(p)) for p in pix}
    nodepix = {p for p in pix if deg[p] != 2}
    # node kümeleri
    lab = {}
    nodes = []  # her biri: dict(pos, pix)
    for p in nodepix:
        if p in lab: continue
        stack = [p]; comp = []; lab[p] = len(nodes)
        while stack:
            q = stack.pop(); comp.append(q)
            for r in nbs(q):
                if r in nodepix and r not in lab:
                    lab[r] = len(nodes); stack.append(r)
        c = np.mean(comp, axis=0)
        nodes.append({'pos': (float(c[0]), float(c[1])), 'pix': comp})
    edges = []  # (a, b, [pixel path incl. node positions])
    seen = set()
    for ni, nd in enumerate(nodes):
        for p in nd['pix']:
            for q in nbs(p):
                if q in nodepix or q in seen: continue
                path = [nd['pos'], q]; seen.add(q)
                prev, cur = p, q
                end = None
                while True:
                    nx = [r for r in nbs(cur) if r != prev and r not in seen]
                    nn = [r for r in nbs(cur) if r in nodepix and lab[r] != None]
                    # düğüme ulaştı mı
                    hit = [r for r in nbs(cur) if r in nodepix and r != p]
                    if hit and (not nx or all(r in nodepix for r in nx)):
                        end = lab[hit[0]]; break
                    nx = [r for r in nx if r not in nodepix]
                    if not nx:
                        hit = [r for r in nbs(cur) if r in nodepix]
                        end = lab[hit[0]] if hit else None
                        break
                    r = nx[0]; seen.add(r); path.append(r); prev, cur = cur, r
                if end is not None:
                    path.append(nodes[end]['pos'])
                edges.append([ni, end, path])
    # düğümsüz döngüler
    loops = []
    for p in pix:
        if p in nodepix or p in seen: continue
        path = [p]; seen.add(p); cur = p
        while True:
            nx = [r for r in nbs(cur) if r not in seen]
            if not nx: break
            cur = nx[0]; seen.add(cur); path.append(cur)
        path.append(p)
        if len(path) > 4: loops.append(path)
    return nodes, edges, loops

def plen(path):
    P = np.array(path, float)
    return float(np.sum(np.hypot(*(P[1:] - P[:-1]).T))) if len(P) > 1 else 0.0

def process(sk, T):
    nodes, edges, loops = build_graph(sk)
    edges = [e for e in edges if e[1] is not None or True]
    # kendine dönen çok kısa kenarları at
    edges = [e for e in edges if not (e[0] == e[1] and plen(e[2]) < T)]
    changed = True
    while changed:
        changed = False
        deg = {}
        for a, b, _ in edges:
            deg[a] = deg.get(a, 0) + 1
            if b is not None: deg[b] = deg.get(b, 0) + 1
        for i, (a, b, path) in enumerate(edges):
            L = plen(path)
            leafA = deg.get(a, 0) == 1
            leafB = b is None or deg.get(b, 0) == 1
            if L < T and (leafA != leafB) and len(edges) > 1:
                edges.pop(i); changed = True; break
    # deg-2 düğümlerde birleştir
    def degmap():
        d = {}
        for a, b, _ in edges:
            d.setdefault(a, []).append(None)
            if b is not None: d.setdefault(b, []).append(None)
        return {k: len(v) for k, v in d.items()}
    merged = True
    while merged:
        merged = False
        dm = degmap()
        for n, k in dm.items():
            if k != 2: continue
            inc = [i for i, e in enumerate(edges) if e[0] == n or e[1] == n]
            if len(inc) == 1:  # tek kenar iki ucu da n -> döngü
                e = edges[inc[0]]
                if e[0] == e[1] == n:
                    loops.append(e[2]); edges.pop(inc[0]); merged = True; break
                continue
            i, j = inc
            e1, e2 = edges[i], edges[j]
            p1 = e1[2] if e1[1] == n else e1[2][::-1]
            o1 = e1[0] if e1[1] == n else e1[1]
            p2 = e2[2] if e2[0] == n else e2[2][::-1]
            o2 = e2[1] if e2[0] == n else e2[0]
            new = [o1, o2, p1 + p2[1:]]
            for idx in sorted([i, j], reverse=True): edges.pop(idx)
            if o1 == o2 == n:
                loops.append(new[2])
            else:
                edges.append(new)
            merged = True; break
    dm = degmap()
    out = []
    for a, b, path in edges:
        out.append({'pts': path, 'leafA': dm.get(a, 0) == 1, 'leafB': b is None or dm.get(b, 0) == 1, 'closed': False})
    for l in loops:
        out.append({'pts': l, 'leafA': False, 'leafB': False, 'closed': True})
    return out

def smooth(P, closed, it=4):
    P = np.array(P, float)
    if len(P) < 3: return P
    for _ in range(it):
        Q = P.copy()
        if closed:
            R = P[:-1]
            R2 = (np.roll(R, 1, 0) + 2*R + np.roll(R, -1, 0)) / 4
            Q = np.vstack([R2, R2[:1]])
        else:
            Q[1:-1] = (P[:-2] + 2*P[1:-1] + P[2:]) / 4
        P = Q
    return P

def rdp(points, eps):
    pts = np.asarray(points, float)
    if len(pts) < 3: return pts
    a, b = pts[0], pts[-1]; ab = b - a; L = np.hypot(*ab)
    if L == 0: d = np.hypot(*(pts - a).T)
    else: d = np.abs(ab[0]*(a[1]-pts[:,1]) - ab[1]*(a[0]-pts[:,0])) / L
    i = int(np.argmax(d))
    if d[i] > eps:
        l = rdp(pts[:i+1], eps); r = rdp(pts[i:], eps)
        return np.vstack([l[:-1], r])
    return np.vstack([a, b])
