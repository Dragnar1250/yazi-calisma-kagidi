import numpy as np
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

