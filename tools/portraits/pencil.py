"""Pencil-sketch portraits as static SVG: doubled, uneven strokes and hatching, natural proportions."""
import math, os, random, sys, zlib

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "images", "quotations")
INK, PAPER = "#2e2a27", "#ece7dc"


def catmull(pts, closed=False, step=2.8):
    """Smooth curve through the control points, sampled about every `step` units."""
    if len(pts) == 2 and not closed:
        p = [pts[0]] + list(pts) + [pts[1]]
    elif closed:
        p = [pts[-1]] + list(pts) + [pts[0], pts[1]]
    else:
        p = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        n = max(2, int(math.dist(p1, p2) / step))
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * p1[j] + (p2[j] - p0[j]) * t
                                    + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                    + (3 * p1[j] - p0[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    out.append(p[-2])
    return out


def _n(tenths):
    s = f"{tenths / 10:g}"
    return s[1:] if s.startswith("0.") else s.replace("-0.", "-.")


def mir(pts):
    return [(100 - x, y) for x, y in pts]


class Sketch:
    def __init__(self, name):
        self.name = name
        self.r = random.Random(zlib.crc32(name.encode()))
        self.body, self.batch = [], {}
        self.transform = None
        self.ink = INK
        self.lenses = []   # (x, y, radius, strength): magnifies a distinctive feature
        self.shape = (1.0, 1.0, 0.0)   # head width, head height, chin (+ heavy, - pointed)

    # --- caricature
    def warp(self, x, y):
        for cx, cy, rad, k in self.lenses:
            d = math.hypot(x - cx, y - cy) / rad
            if d < 1:
                f = 1 + k * (1 - d * d) ** 2
                x, y = cx + (x - cx) * f, cy + (y - cy) * f
        # a big head on small shoulders, each with its own shape
        t = min(1.0, max(0.0, (84 - y) / 16))
        wide, high, chin = self.shape
        low = min(1.2, max(0.0, (y - 48) / 24))
        sx = 0.82 + (1.1 * wide * (1 + chin * low) - 0.82) * t
        sy = 1 + (1.1 * high - 1) * t
        return 50 + (x - 50) * sx, 74 + (y - 74) * sy

    def scale_at(self, x, y):
        return (math.dist(self.warp(x - 0.5, y), self.warp(x + 0.5, y)) + math.dist(self.warp(x, y - 0.5), self.warp(x, y + 0.5))) / 2

    # --- primitives
    def _add(self, pts, w, o):
        q = [(round(x * 10), round(y * 10)) for x, y in (self.warp(*pt) for pt in pts)]
        w = round(w * 1.12, 2)
        steps = " ".join(f"{_n(x2 - x1)} {_n(y2 - y1)}" for (x1, y1), (x2, y2) in zip(q, q[1:]))
        d = f"M{_n(q[0][0])} {_n(q[0][1])}l{steps}".replace(" -", "-")
        self.batch.setdefault((w, o), []).append(d)

    def flush(self):
        for (w, o), ds in self.batch.items():
            self.body.append(f'<path d="{"".join(ds)}" stroke-width="{w}" opacity="{o}"/>')
        self.batch = {}

    def _wobble(self, pts, amp):
        r = self.r
        ph = [r.uniform(0, 6.3) for _ in range(4)]
        out, s, prev = [], 0.0, pts[0]
        for x, y in pts:
            s += math.dist(prev, (x, y))
            prev = (x, y)
            out.append((x + amp * (0.65 * math.sin(s / 7 + ph[0]) + 0.35 * math.sin(s / 2.7 + ph[1])),
                        y + amp * (0.65 * math.sin(s / 6 + ph[2]) + 0.35 * math.sin(s / 2.3 + ph[3]))))
        return out

    def line(self, pts, w=0.8, o=0.8, passes=2, amp=0.45, closed=False, over=1.4):
        base = catmull(pts, closed)
        for i in range(passes):
            q = list(base)
            if not closed and over and len(q) > 2:
                # the pencil starts a little early and stops a little late, or short
                for end, nxt in ((0, 1), (-1, -2)):
                    dx, dy = q[end][0] - q[nxt][0], q[end][1] - q[nxt][1]
                    n = math.hypot(dx, dy) or 1
                    e = self.r.uniform(-0.4, over)
                    q[end] = (q[end][0] + dx / n * e, q[end][1] + dy / n * e)
            self._add(self._wobble(q, amp if i == 0 else amp * 1.7), w if i == 0 else round(w * 0.6, 2),
                      o if i == 0 else round(o * 0.65, 2))

    def fill(self, pts, color=PAPER, o=1.0):
        self.flush()
        q = [self.warp(*pt) for pt in catmull(pts, True)]
        d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in q)
        self.body.append(f'<path d="{d}Z" fill="{color}" fill-opacity="{o}" stroke="none"/>')

    def disc(self, x, y, r, o=0.9, color=INK):
        self.flush()
        r = round(r * self.scale_at(x, y), 2)
        x, y = self.warp(x, y)
        self.body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}" stroke="none" opacity="{o}"/>')

    def hatch(self, pts, angle=50, gap=1.6, w=0.45, o=0.4, amp=0.25, ragged=1.2):
        q = catmull(pts, True, 2.0)
        a = math.radians(angle)
        ca, sa = math.cos(a), math.sin(a)
        rot = [(x * ca + y * sa, -x * sa + y * ca) for x, y in q]
        y = min(p[1] for p in rot) + gap / 2
        while y < max(p[1] for p in rot):
            xs = sorted(x1 + (y - y1) * (x2 - x1) / (y2 - y1)
                        for (x1, y1), (x2, y2) in zip(rot, rot[1:] + rot[:1]) if (y1 <= y) != (y2 <= y))
            for x1, x2 in zip(xs[::2], xs[1::2]):
                x1 += self.r.uniform(-ragged, ragged * 0.6)
                x2 += self.r.uniform(-ragged * 0.6, ragged)
                if x2 - x1 > 0.8:
                    pl = [(x * ca - y * sa, x * sa + y * ca) for x in (x1, (x1 + x2) / 2, x2)]
                    self._add(self._wobble(catmull(pl, step=3), amp), w, o)
            y += gap * self.r.uniform(0.75, 1.25)

    def strands(self, a, b, n, w=0.55, o=0.6, amp=0.5, jit=0.9, trim=0.25):
        """Hair: n locks lying between the guide curves a and b (same number of control points)."""
        for i in range(n):
            t = (i + self.r.random()) / n
            pts = [(p[0] + (q[0] - p[0]) * t + self.r.uniform(-jit, jit),
                    p[1] + (q[1] - p[1]) * t + self.r.uniform(-jit, jit)) for p, q in zip(a, b)]
            c = catmull(pts, step=2.4)
            lo = int(len(c) * self.r.uniform(0, trim))
            hi = len(c) - int(len(c) * self.r.uniform(0, trim))
            if hi - lo > 1:
                self._add(self._wobble(c[lo:hi], amp), w, o)

    def _inside(self, q):
        xs, ys = [p[0] for p in q], [p[1] for p in q]
        for _ in range(200):
            x, y = self.r.uniform(min(xs), max(xs)), self.r.uniform(min(ys), max(ys))
            c = False
            for (x1, y1), (x2, y2) in zip(q, q[1:] + q[:1]):
                if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
                    c = not c
            if c:
                return x, y
        return q[0]

    def curls(self, pts, n, rad=1.6, w=0.55, o=0.6):
        q = catmull(pts, True)
        for _ in range(n):
            cx, cy = self._inside(q)
            r, a0, span = rad * self.r.uniform(0.6, 1.3), self.r.uniform(0, 6.3), self.r.uniform(2.6, 5.4)
            self._add([(cx + r * math.cos(a0 + span * k / 7), cy + r * math.sin(a0 + span * k / 7)) for k in range(8)], w, o)

    def ticks(self, pts, n, length=1.1, angle=80, w=0.5, o=0.55):
        q = catmull(pts, True)
        for _ in range(n):
            x, y = self._inside(q)
            a = math.radians(angle + self.r.uniform(-25, 25))
            self._add([(x, y), (x + length * math.cos(a), y + length * math.sin(a))], w, o)

    # --- parts of a face; eyes on the middle line, at 50 +- 8.5
    def head(self, w=19, top=17, chin=76, jaw=1.0):
        h = [(50, top), (50 + w * 0.68, top + 4), (50 + w * 0.97, top + 16), (50 + w, 46), (50 + w * 0.9, 57),
             (50 + w * 0.66 * jaw, 67), (50 + w * 0.32 * jaw, chin - 1.5), (50, chin)]
        return h + mir(h[1:-1])[::-1]

    def face(self, w=19, top=17, chin=76, jaw=1.0, tone=0.0, outline_from=28):
        h = self.head(w, top, chin, jaw)
        self.fill(h)
        if tone:
            self.fill(h, INK, tone)
            self.hatch(h, 62, 1.5, 0.45, round(tone * 1.1, 2), ragged=0.2)
        side = [(50 + w, outline_from), (50 + w, 46), (50 + w * 0.9, 57), (50 + w * 0.66 * jaw, 67),
                (50 + w * 0.32 * jaw, chin - 1.5), (50, chin)]
        self.line(side, 0.9, 0.85)
        self.line(mir(side), 0.8, 0.75)
        # light from the left: the other side is shaded
        self.hatch([(50 + w - 0.6, 36), (50 + w - 0.8, 52), (50 + w * 0.66 * jaw - 1, 65), (50 + 5, chin - 2.5),
                    (50 + w * 0.5, 61), (50 + w * 0.72, 50)], 52, 1.5, 0.45, 0.38)

    def neck(self, w=9, tone=0.0):
        shape = [(50 - w, 62), (50 - w, 82), (50, 87), (50 + w, 82), (50 + w, 62), (50, 68)]
        self.fill(shape)
        if tone:
            self.fill(shape, INK, tone)
        self.line([(50 - w, 66), (50 - w + 0.3, 74), (50 - w - 1, 81)], 0.8, 0.7)
        self.line([(50 + w, 66), (50 + w - 0.3, 74), (50 + w + 1, 81)], 0.8, 0.75)
        self.hatch([(50 - w, 68), (50 - 3, 75), (50 + w, 68), (50 + w, 78), (50, 80), (50 - w * 0.4, 76)], 48, 1.4, 0.45, 0.42)

    def ears(self, w=19, y=43, size=1.0, tone=0.0):
        right = [(50 + w, y + 1), (50 + w + 3.4 * size, y - 1), (50 + w + 4.4 * size, y + 4), (50 + w + 2.4 * size, y + 10),
                 (50 + w - 0.6, y + 11)]
        for e in (right, mir(right)):
            self.fill(e)
            if tone:
                self.fill(e, INK, tone)
            self.line(e, 0.75, 0.75, amp=0.3)
        inner = [(50 + w + 1, y + 2), (50 + w + 2.8 * size, y + 3), (50 + w + 1.6, y + 6), (50 + w + 0.6, y + 8)]
        self.line(inner, 0.6, 0.5, 1)
        self.line(mir(inner), 0.6, 0.5, 1)

    def eyes(self, y=45.5, gap=8.5, width=7.2, open_=1.0, iris=True):
        for x in (50 - gap, 50 + gap):
            h = width / 2
            self.line([(x - h, y + 0.3), (x - h / 2.4, y - 1.6 * open_), (x + h / 2.4, y - 1.5 * open_), (x + h, y + 0.2)],
                      1.0, 0.95, amp=0.2, over=0.8)
            self.line([(x - h * 0.7, y + 0.9 * open_), (x, y + 1.6 * open_), (x + h * 0.75, y + 0.8 * open_)], 0.5, 0.45, 1, 0.2)
            self.line([(x - h, y - 1.6), (x - 0.5, y - 1.7 - 1.7 * open_), (x + h, y - 1.9)], 0.45, 0.35, 1, 0.2)
            if iris:
                self.disc(x + 0.2, y - 0.1, round(1.35 * min(1, open_ + 0.15), 2), 0.92)

    def brows(self, y=40, gap=8.5, width=9.5, thick=5, arch=1.6, o=0.55, tilt=0.0):
        for side in (-1, 1):
            x = 50 + side * gap
            inner, outer = x - side * width / 2, x + side * width / 2
            for i in range(thick):
                d = (i - thick / 2) * 0.38
                self.line([(inner, y + 0.6 + d + tilt), (x, y - arch + d), (outer, y + 0.4 + d * 0.5 - tilt)],
                          0.55, o, 1, 0.3, over=1.0)

    def nose(self, y=57, w=3.8, start=45, hook=0.0):
        self.line([(52.2, start - 2), (52 + hook, (start + y) / 2), (50 + w - 0.4, y - 2.4)], 0.65, 0.5, 1, 0.3)
        self.line([(50 - w, y - 2.6), (50 - w + 0.2, y - 0.6), (50 - 1.8, y - 0.2), (50, y + 1), (50 + 1.8, y - 0.2),
                   (50 + w - 0.2, y - 0.6), (50 + w, y - 2.6)], 0.8, 0.8, amp=0.25)
        self.hatch([(48, y + 1.2), (52, y + 1.2), (54.5, y - 3), (52.6, start + 3), (52.4, y - 1)], 45, 1.1, 0.4, 0.4, ragged=0.3)

    def mouth(self, y=64.5, w=7, smile=1.0, lips=1.0):
        self.line([(50 - w, y - smile), (50 - w / 2, y + 0.2), (50, y - 0.1), (50 + w / 2, y + 0.2), (50 + w, y - smile)],
                  0.95, 0.9, amp=0.2)
        self.line([(50 - w * 0.6, y - 1.1), (48.4, y - 2 * lips), (50, y - 1.4 * lips), (51.6, y - 2 * lips),
                   (50 + w * 0.6, y - 1.1)], 0.55, 0.45, 1, 0.2)
        self.line([(50 - w * 0.55, y + 1.7), (50, y + 3.1 * lips), (50 + w * 0.55, y + 1.7)], 0.6, 0.55, 1, 0.3)
        self.hatch([(46.5, y + 3.8), (50, y + 4.6), (53.5, y + 3.8), (50, y + 6)], 60, 1.0, 0.4, 0.35, ragged=0.3)

    def grin(self, y=63.5, w=9, depth=6):
        shape = [(50 - w, y - 1.6), (50 - w / 2, y), (50, y - 0.3), (50 + w / 2, y), (50 + w, y - 1.6),
                 (50 + w * 0.55, y + depth * 0.75), (50, y + depth), (50 - w * 0.55, y + depth * 0.75)]
        self.fill(shape, "#fbf9f4")
        self.line(shape, 0.8, 0.85, 1, 0.25, closed=True)
        self.line([(50 - w * 0.75, y + 2.4), (50, y + 3.2), (50 + w * 0.75, y + 2.4)], 0.45, 0.4, 1, 0.2)
        for x in (-4.5, -1.6, 1.4, 4.4):
            self.line([(50 + x, y + 0.4), (50 + x, y + 2.6)], 0.35, 0.35, 1, 0.1, over=0)

    def cheeks(self, o=0.45, y=56):
        """Folds from the nose to the mouth."""
        right = [(54.6, y - 0.5), (58.4, y + 4), (59.2, y + 10)]
        self.line(right, 0.6, o, 1, 0.3)
        self.line(mir(right), 0.6, o, 1, 0.3)

    def wrinkles(self, forehead=True, eyes=True, o=0.35, fy=29):
        if forehead:
            for i, half in enumerate((9, 11, 8)):
                self.line([(50 - half, fy + i * 2.8), (50, fy - 1.2 + i * 2.8), (50 + half, fy + i * 2.8)], 0.45, o, 1, 0.6)
        if eyes:
            for side in (-1, 1):
                x = 50 + side * 13.2
                for dy, ey in ((-0.6, -1.8), (0.8, 0.8), (2, 3.2)):
                    self.line([(x, 45.5 + dy), (x + side * 2.8, 45.5 + ey)], 0.4, o, 1, 0.2)
                self.line([(50 + side * 5, 48.4), (50 + side * 8.5, 49.8), (50 + side * 12, 48)], 0.45, o, 1, 0.3)

    def glasses(self, kind="round", y=45.8, gap=8.8, rx=6.6, ry=5.6, w=0.8, o=0.85, ear=19):
        for x in (50 - gap, 50 + gap):
            if kind == "round":
                pts = [(x + rx * math.cos(a * math.pi / 4), y + ry * math.sin(a * math.pi / 4)) for a in range(8)]
            else:
                pts = [(x - rx, y - ry * 0.75), (x, y - ry), (x + rx, y - ry * 0.75), (x + rx * 0.95, y + ry * 0.45),
                       (x + rx * 0.55, y + ry), (x - rx * 0.55, y + ry), (x - rx * 0.95, y + ry * 0.45)]
            self.line(pts, w, o, 2, 0.25, closed=True)
        self.line([(50 - gap + rx, y - 1.4), (50, y - 2.6), (50 + gap - rx, y - 1.4)], w, o, 1, 0.2)
        arm = [(50 + gap + rx, y - 1.6), (50 + ear + 1.5, y - 2.2), (50 + ear + 3, y + 1)]
        self.line(arm, w, o * 0.8, 1, 0.2)
        self.line(mir(arm), w, o * 0.8, 1, 0.2)

    # --- clothes
    def shoulders(self, shade=0.0, gap=1.9, angle=-58, o=0.5):
        right = [(58, 78), (72, 81.5), (85, 89), (92, 106)]
        shape = [(8, 106), (15, 89), (28, 81.5), (42, 78), (50, 86), (58, 78), (72, 81.5), (85, 89), (92, 106), (50, 108)]
        self.fill(shape)
        if shade:
            self.fill(shape, INK, shade)
            self.hatch(shape, angle, gap, 0.6, o)
            self.hatch(shape, angle + 80, gap * 2.2, 0.5, o * 0.6)
        self.line(right, 1.0, 0.85)
        self.line(mir(right), 1.0, 0.85)

    def suit(self, shade=0.14, tie=True):
        self.shoulders(shade)
        v = [(40, 78), (50, 93), (60, 78), (55, 75.5), (50, 80), (45, 75.5)]
        self.fill(v)
        self.line([(40, 78), (45, 86), (50, 93), (55, 86), (60, 78)], 0.8, 0.8)
        for side in (-1, 1):
            self.line([(50 + side * 9.5, 78), (50 + side * 13, 86), (50 + side * 10, 89), (50 + side * 1.5, 98)], 0.7, 0.7, 1)
            self.line([(50 + side * 6, 76), (50 + side * 7, 82), (50 + side * 1.2, 80.5)], 0.7, 0.8, 1)
        if tie:
            knot = [(47.8, 81), (52.2, 81), (51.2, 84.5), (54, 100), (50, 105), (46, 100), (48.8, 84.5)]
            self.line(knot, 0.7, 0.8, 1, 0.25, closed=True)
            self.hatch(knot, 38, 1.3, 0.55, 0.55)

    def turtleneck(self, shade=0.4):
        self.shoulders(shade, 1.5, -55, 0.65)
        collar = [(40.5, 69), (50, 74.5), (59.5, 69), (60, 79), (50, 83.5), (40, 79)]
        self.fill(collar)
        self.fill(collar, INK, shade)
        self.hatch(collar, 85, 1.3, 0.6, 0.65)
        self.line(collar, 0.85, 0.8, 1, closed=True)

    # --- output
    def save(self, out=OUT):
        self.flush()
        inner = "".join(self.body)
        if self.transform:
            inner = f'<g transform="{self.transform}">{inner}</g>'
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="3 -1 94 94" width="128" height="128" fill="none" '
               f'stroke="{self.ink}" stroke-linecap="round" stroke-linejoin="round">'
               f'<path d="M0 0H100V100H0Z" fill="{PAPER}" stroke="none"/>{inner}</svg>\n')
        with open(os.path.join(out, self.name + ".svg"), "w") as f:
            f.write(svg)
