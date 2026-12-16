"""Rigid mesh batches and local primitives adapted from the offered apartment cafe kit."""
from collections import defaultdict
from math import pi, cos, sin, tau
from mathutils import Matrix, Vector, Euler


class Wardrobe:
    """Allocate one palette for the entire block. Reuse mesh data for identical pieces."""

    def __init__(self, k):
        self.k = k
        self.parts = {}
        self.stock = {}

        def stock(name, color, rough=.47, metal=0, emit=0, pixel=0, alpha=1):
            self.stock[name] = k.mat('Cast | ' + name, color, rough, metal, emit, pixel, alpha)

        stock('jet', '16142a', .29, .38)
        stock('leather', '4d2933', .34, pixel=.008)
        stock('gold', 'ffb645', .21, .55)
        stock('brass', 'db8142', .29, .57)
        stock('steel', 'aac9d7', .19, .84)
        stock('graphite', '253447', .27, .58)
        stock('pearl', 'e5e4de', .33, .38)
        stock('linen', 'fff5e3', .57, pixel=.009)
        stock('wax', 'ffb038', .28, pixel=.014)
        stock('rose', 'ff3062', emit=2.6)
        stock('mint', '59ffe2', emit=2.6)
        stock('sun', 'ffae44', emit=2.3)
        stock('lilac', 'b581ff', emit=2.25)
        stock('ice', 'bff5ff', emit=1.4)
        stock('paper', 'ffe6b9', emit=.48)
        stock('hair', '20172b', .38, pixel=.009)
        stock('copper', 'c33d24', .35, pixel=.008)
        stock('indigo', '282046', .48, pixel=.013)
        stock('denim', '273452', .55, pixel=.011)
        stock('plum', '532238', .39, pixel=.012)
        stock('algae', '153839', .46, pixel=.008)
        stock('peach', 'f8b181', .61)
        stock('blush', 'd97754', .63)
        stock('umber', 'ad5d3c', .59)
        stock('cocoa', '743627', .6)
        stock('tan', 'd58553', .62)
        stock('espresso', '84442f', .59)
        stock('cream', 'ffd2ac', .6)
        stock('mouth', '91283b', .49)
        stock('lip', '47172a', .65)
        stock('mustard', 'f4a009', .49, pixel=.011)
        stock('peppers', 'f54524', .27)
        stock('glaze', 'ffc054', .29)
        stock('noodle', 'ffdc8a', .38)
        stock('scallion', '95cc28', .4)
        stock('beads', 'aae9ff', .15, .31, alpha=.56)
        stock('visor film', '172d59', .13, .21, alpha=.56)
        for name, color in {
            'saffron': 'f98b14', 'storm': '345783', 'teal': '038483',
            'magenta': 'cb2057', 'bottle': '145d51', 'marine': '143751',
            'oxide': '206064', 'cherry': 'a82b31', 'soda': '4cbbc4',
            'melon': 'ff6d4e', 'midnight': '27203c', 'ultraviolet': '7a4fdb',
            'jade': '27a779', 'lime': 'aecf25', 'wine': '612347',
            'rust': 'c55123', 'iris': '8a65be', 'violet': '4f2d84',
            'cobalt': '2951b4', 'orchid': 'bf74ae', 'silver': 'afc1cd',
            'cream knit': 'ffe0ae', 'patina': '75d7c4', 'berry': 'ec3e77'
        }.items():
            stock(name, color, .36, .12, pixel=.013)

    def batch(self):
        return Batch(self)


class Batch:
    def __init__(self, wardrobe):
        self.wardrobe = wardrobe
        self.k = wardrobe.k
        self.batches = defaultdict(lambda: ([], []))
        self.matrix = Matrix.Identity(4)

    def finish(self, parent, name, key=None, pos=(0, 0, 0)):
        title = 'Cast | ' + name
        cache = self.wardrobe.parts
        if key is not None and key in cache:
            ob = self.k.obj(title, cache[key], pos)
        else:
            xyz, polys, slots, ids = [], [], [], []
            for m, (vs, fs) in self.batches.items():
                ids.extend([len(slots)] * len(fs))
                slots.append(self.wardrobe.stock[m])
                base = len(xyz)
                xyz.extend(vs)
                polys.extend(tuple(base+i for i in f) for f in fs)
            ob = self.k.mesh(title, xyz, polys, slots[0], pos)
            for m in slots[1:]:
                ob.data.materials.append(m)
            ob.data.polygons.foreach_set('material_index', ids)
            if key is not None:
                cache[key] = ob.data
        ob.parent = parent
        return ob

    def mesh(self, verts, faces, m):
        xyz, polys = self.batches[m]
        base = len(xyz)
        xyz.extend(tuple(self.matrix @ Vector(v)) for v in verts)
        polys.extend(tuple(i + base for i in f) for f in faces)

    def box(self, pos, size, m, rot=None):
        R = Euler(rot).to_matrix() if rot else Matrix.Identity(3)
        self.mesh([Vector(pos)+R @ Vector(p) for p in self.k.corners(size)], self.k.F, m)

    def rings(self, rows, m, n=12, phase=0, tilt=None, offset=(0, 0, 0), caps=True):
        """Rows (z, xr, yr[, xc, yc]) describe a cross-section in local space."""
        v = []
        R = tilt if tilt is not None else Matrix.Identity(3)
        for z, a, b, *center in rows:
            x, y = center or (0, 0)
            for i in range(n):
                t = tau*i/n + phase
                v.append(Vector(offset) + R @ Vector((x+a*cos(t), y+b*sin(t), z)))
        f = [(j+i, j+(i+1)%n, j+(i+1)%n+n, j+i+n)
             for j in range(0, len(v)-n, n) for i in range(n)]
        if caps:
            f += [tuple(reversed(range(n))), tuple(range(len(v)-n, len(v)))]
        self.mesh(v, f, m)

    def cyl(self, pos, r, h, m, n=12, top=None):
        t = r if top is None else top
        self.rings([(-h*.5,r,r), (h*.5,t,t)], m, n, offset=pos)

    def tube(self, a, b, r, m, top=None, n=9):
        d = Vector(b)-Vector(a)
        t = r if top is None else top
        self.rings([(0,r,r), (d.length,t,t)], m, n, tilt=d.to_track_quat('Z','Y').to_matrix(), offset=a)

    def path(self, points, r, m, closed=False, n=7):
        for a, b in zip(points, points[1:] + (points[:1] if closed else [])):
            self.tube(a, b, r, m, n=n)

    def oval(self, p, size, m, rot=(0,0,0), n=12, bands=6):
        x, y, z = size
        angles = [pi*(j/bands-.5)*.945 for j in range(bands+1)]
        self.rings([(z*sin(t), x*cos(t), y*cos(t)) for t in angles], m, n,
                   tilt=Euler(rot).to_matrix(), offset=p)

    def halo(self, p, r, wire, m, axis='Z', n=20):
        x, y, z = p
        pts = [(x+r*cos(i*tau/n), y+r*sin(i*tau/n) if axis=='Z' else y,
                z if axis=='Z' else z+r*sin(i*tau/n)) for i in range(n)]
        self.path(pts, wire, m, True, 6)


def shoes(s, ankle, m='leather', floor=0, yaw=0, stride=0):
    x,y,z=ankle
    old=s.matrix
    s.matrix=old @ Matrix.Translation((x,y,floor)) @ Matrix.Rotation(yaw,4,'Z')
    if stride:
        lift = (.18 if stride>0 else .094)*abs(sin(stride))
        s.matrix = s.matrix @ Matrix.Translation((0,0,lift)) @ Matrix.Rotation(stride,4,'X')
    s.rings([(0,.066,.136,0,-.043),(.03,.07,.139,0,-.043),(.045,.069,.136,0,-.043)],
            'jet',12)
    s.rings([(.038,.065,.131,0,-.043),(.071,.065,.124,0,-.04),
             (.102,.063,.091,0,-.012),(.132,.056,.066),(.167,.052,.059)],m,12)
    for i in range(3):
        s.tube((-.036,-.102+i*.014,.096+i*.012),(.036,-.102+i*.014,.096+i*.012),.005,'linen')
    s.matrix=old



def hand(s, wrist, knuckle, fingers, thumb, skin, spread=(.012,0,0), point=None):
    """Tapered palm, folded fingers and thumb. Spread runs across the knuckles."""
    a,b,c=map(Vector,(wrist,knuckle,fingers))
    w=Vector(spread).normalized()*.015
    # Flatten the palm across the grip and leave space between distal joints.
    s.tube(a,a.lerp(b,.63),.028,skin,.025,n=10)
    for j in range(4):
        offset=w*(j-1.5)
        p=b+offset
        q=c+offset*1.04+(b-c)*(.083*abs(1.33-j))
        if point and point[0]==j:
            q=Vector(point[1])
        hinge=p.lerp(q,.51)+((b-a).normalized()-(q-p).normalized())*.008
        s.tube(a.lerp(b,.34)+offset*.63,p,.015,skin,.0104,n=8)
        s.oval(p,(.0105,)*3,skin,n=8,bands=5)
        s.tube(p,hinge,.0088,skin,.0073,n=7)
        s.tube(hinge,q,.0075,skin,.0058,n=7)
        s.oval(q,(.0059,)*3,skin,n=7,bands=4)
    mid=a.lerp(Vector(thumb),.68)+(a-b)*.05
    s.tube(a.lerp(b,.29),mid,.016,skin,.012)
    s.oval(mid,(.012,)*3,skin,n=8,bands=5)
    s.tube(mid,thumb,.012,skin,.0092)
    s.oval(thumb,(.0094,)*3,skin,n=7,bands=4)
