"""Batch local stall drawings into separately editable, multi-material meshes."""
from math import cos, sin, tau, pi
from random import Random
from mathutils import Vector, Euler


# The stamp set is shared across stalls. Use a small, independent palette of
# glazed ceramic and lacquer, honed metals and ingredients with a little bounce.
PAINT = {
    'port': ('131733', .36, .26, 0, .027),
    'black': ('161521', .41),
    'iron': ('313342', .25, .72, 0, .022),
    'steel': ('7c8d9b', .23, .75),
    'tin': ('ccd6de', .28, .72),
    'brass': ('da9144', .28, .64),
    'copper': ('ae4a2c', .29, .63, 0, .022),
    'wood': ('8e4832', .39, .02, 0, .027),
    'cedar': ('533132', .44, 0, 0, .036),
    'bamboo': ('e8a660', .44, 0, 0, .017),
    'paper': ('ffefd2', .63, 0, .07, .02),
    'chalk': ('ffdf9c', .55, 0, .3),
    'clay': ('a02433', .24),
    'porcelain': ('ffe6ca', .21, 0, .04),
    'indigo': ('213754', .26, .12),
    'amber': ('e45918', .21, .05, .08),
    'teal': ('0e7577', .22, .11),
    'ruby': ('8e142c', .17, .2),
    'jade': ('075947', .16, .21),
    'honey': ('ffa724', .24, 0, .13),
    'chili': ('fc3435', .26, .01, .12),
    'lemon': ('ffcf36', .24, 0, .15),
    'bok choy': ('88d936', .28, 0, .14),
    'scallion': ('32a04c', .25, 0, .15),
    'nori': ('142c30', .33, .12, 0, .009),
    'miso': ('a73613', .13, .2, .08),
    'tofu': ('ffe594', .33, .01, .09),
    'vermicelli': ('ffc760', .27, 0, .11),
    'pork': ('ad3730', .27, 0, .06),
    'shrimp': ('ff7154', .29, 0, .12),
    'fat': ('ffcb95', .25, 0, .07),
    'pith': ('fffae9', .3, 0, .08),
    'aubergine': ('92335e', .25, .1),
    'tile': ('225062', .28, .17, 0, .073),
    'gas': ('176cff', .24, 0, 3.0),
    'coals': ('fd2605', .25, 0, 2.15),
    'flare': ('ff6a13', .35, 0, 2.45),
    'tube': ('ffbd72', .31, 0, 3.4),
    'led': ('4ffff4', .36, 0, 2.6),
    'exit': ('ff265a', .33, 0, 2.4),
}


class Shop:
    """Local coordinates are unsigned depth, offset along street, and height."""
    def __init__(self, k, block, bay, style):
        self.k, self.bay, self.place = k, bay, block['bay']
        self.key, self.side, self.y = bay['id'], bay['side'], bay['y']
        self.face = -self.side
        self.seed = self.y * 37 + self.side
        self.rng = Random(self.seed)
        self.name, self.kind, self.icon, color, accent, self.stock = style
        self.tag = 'Food | ' + self.key + ' · '
        k.group(self.tag + self.name)
        self.m = {q: k.mat('Food | ' + q, *args) for q, args in PAINT.items()}
        self.m['cloth'] = k.mat(self.tag + 'dyed canvas', color, .67, pixel=.05)
        self.m['stripe'] = k.mat(self.tag + 'edging', accent, .52, emit=.10, pixel=.042)
        self.m['neon'] = k.mat(self.tag + 'neon', accent, .27, emit=3.2)
        self.m['lamp'] = k.mat(self.tag + 'silk', accent, .44, emit=1.9)
        self.tint = accent
        self.stove_y = .72 if self.key == 'E2' else 0
        mark = block['contacts']['W2']
        self.wok = (abs(mark['wok_center'][0]), self.stove_y, mark['wok_center'][2])
        self.radius, self.surface = mark['wok_radius'], mark['wok_food_z']
        self.seats = []
        bar = block['contacts']['E2']
        if self.key == 'E2':
            offsets = [y - self.y for y in bar['diners_y']]
        elif self.key in ('W1', 'W5'):
            offsets = [self.place['stool_offsets_y'][-1]]
        else:
            offsets = []
        for t in offsets:
            self.seats.append((bar['bowls_x'], t, bar['bowl_rim_z']))
        self.clear()

    def clear(self):
        self.v, self.f, self.index, self.slots = [], [], [], {}

    def world(self, p):
        return (self.side * p[0], self.y + p[1], p[2])

    def emit(self, title):
        if not self.v:
            return
        origin = (0, self.y, 0)
        v = [(self.side * x, y, z) for x, y, z in self.v]
        f = self.f if self.side == 1 else [p[::-1] for p in self.f]
        o = self.k.mesh(self.tag + title, v, f, None, origin)
        for mat in self.slots:
            o.data.materials.append(self.m[mat])
        o.data.polygons.foreach_set('material_index', self.index)
        self.clear()
        return o

    def shape(self, coords, faces, mat):
        offset = len(self.v)
        self.v.extend(coords)
        self.f.extend(tuple(i + offset for i in f) for f in faces)
        self.index.extend([self.slots.setdefault(mat, len(self.slots))] * len(faces))

    def quad(self, points, mat):
        self.shape(points, [tuple(range(len(points)))], mat)

    def box(self, p, size, mat, rot=None):
        verts = self.k.corners(size)
        if rot:
            transform = Euler(rot).to_matrix()
            verts = [transform @ Vector(v) for v in verts]
        self.shape([(p[0]+x, p[1]+y, p[2]+z) for x, y, z in verts], self.k.F, mat)

    def lathe(self, p, profile, mat, n=12, caps=True, tilt=None):
        # Radius/height contour from bottom to top, continued inward for openware.
        rows = []
        xy = [(cos(i*tau/n), sin(i*tau/n)) for i in range(n)]
        for r, z in profile:
            rows.extend((r*x, r*y, z) for x, y in xy)
        if tilt:
            transform = Euler(tilt).to_matrix()
            rows = [transform @ Vector(v) for v in rows]
        pts = [(p[0]+x, p[1]+y, p[2]+z) for x, y, z in rows]
        fs = [(row+i, row+(i+1)%n, row+(i+1)%n+n, row+i+n)
              for row in range(0, len(pts)-n, n) for i in range(n)]
        if caps:
            fs += [tuple(range(n-1, -1, -1)), tuple(range(len(pts)-n, len(pts)))]
        self.shape(pts, fs, mat)

    def disk(self, p, r, height, mat, n=12, top=None, tilt=None):
        self.lathe(p, [(r, -height/2), (top if top is not None else r, height/2)], mat, n, tilt=tilt)

    def ring(self, p, r, w, mat, n=16, tilt=None):
        self.lathe(p, [(r, -w), (r+w, 0), (r, w), (r-w, 0), (r, -w)], mat, n, False, tilt)

    def rod(self, a, b, r, mat, n=7, end=None):
        axis = Vector(b) - Vector(a)
        self.lathe(a, [(r, 0), (r if end is None else end, axis.length)], mat, n,
                   tilt=axis.to_track_quat('Z', 'Y').to_euler())

    def tube(self, points, r, mat, n=6, closed=False):
        # One swept mesh with shared rings along bends. Parallel transport the
        # cross-section to avoid a sudden flip when a tangent changes quadrant.
        v, fs, u = [], [], None
        path = [Vector(p) for p in points]
        for i, p in enumerate(path):
            a = path[i-1] if closed or i else p
            b = path[(i+1)%len(path)] if closed or i+1<len(path) else p
            normal = (b-a).normalized()
            if u is None:
                u = normal.orthogonal().normalized()
            else:
                u = (u - normal * normal.dot(u)).normalized()
            w = normal.cross(u)
            v.extend(p + r*(u*cos(j*tau/n) + w*sin(j*tau/n)) for j in range(n))
        for i in range(len(path) if closed else len(path)-1):
            m, h = i*n, ((i+1)%len(path))*n
            fs.extend((m+j, m+(j+1)%n, h+(j+1)%n, h+j) for j in range(n))
        if not closed:
            fs += [tuple(range(n-1, -1, -1)), tuple(range(len(v)-n, len(v)))]
        self.shape(v, fs, mat)

    def sign(self, text, p, size, mat='chalk', angle=None, depth=.0015):
        rot = (pi/2, 0, self.face*pi/2 if angle is None else angle)
        return self.k.label(self.tag + text, text, self.world(p), size, self.m[mat], rot, depth)

    def light(self, title, p, col, energy, radius, target=None):
        o = self.k.light(self.tag + title, self.world(p), col, energy, radius,
                         self.world(target) if target else None)
        return o
