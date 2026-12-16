"""City construction in shop-local coordinates. The viewer looks down positive Y."""
from math import cos, pi, sin
from mathutils import Vector


def material_set(k):
    materials = {}
    def add(key, color, rough=.43, metal=.0, light=.0, grain=.0):
        materials[key] = k.mat('City | '+key, color, rough, metal, light, grain)
    add('pitch', '090d1c', .37, .16)
    add('steel', '3a5068', .34, .54, grain=.055)
    add('blue', '263649', .35, .38, grain=.055)
    add('silver', '93b1c7', .26, .73)
    add('iron', '131a28', .29, .6)
    add('brass', 'b9754f', .28, .65)
    add('rust', '8b4941', .54, .33, grain=.05)
    add('bone', 'b9c4c7', .37, .25, grain=.04)
    add('caution', 'edae39', .38, .12, grain=.036)
    add('wine', '803554', .37, .18, grain=.055)
    add('sea', '226363', .38, .31, grain=.07)
    add('glass', '112538', .145, .58)
    add('ink', '0a111f', .21, .39)
    for i, c in enumerate(('3d4b65','283857','465366','344e62','433d5a','46566d')):
        add('wall'+str(i), c, .57, .09, grain=.112)
    for i, c in enumerate(('34445e','112b49','335267','122339')):
        add('shut'+str(i), c, .21, .41, .12)
    for i, c in enumerate(('e6865a','ffa957','ffdb94','7cb6bb','5994c4','b96163')):
        add('glow'+str(i), c, .31, .12, (.8,1.4,1.7,.88,.89,.86)[i], .078)
    for name, c, light in (
            ('gold','ffac50',3.4),('milk','ffe3b6',3.4),('ice','99edff',3.1),
            ('jade','18efc4',2.9),('pink','ff2968',3.1),('signal','ff263b',4.4),
            ('aqua','32bdd6',1.45),('azure','5488ff',2.4),('orange','ff6522',3.4),
            ('dim','4694a2',.48),('copper','d36933',.63),('rose','b84c71',.68)):
        add(name, c, .35, .06, light)
    return materials


class Batch:
    """One mesh per editable assembly. The same mesh can hold many materials."""
    def __init__(self, k, m, title, origin=(0,0,0), angle=0):
        self.k, self.m, self.name = k, m, 'City | '+title
        self.origin, self.angle = Vector(origin), angle
        self.verts, self.faces, self.assign = [], [], []
        self.slots = {}

    def xyz(self, x, y, z):
        c, s = cos(self.angle), sin(self.angle)
        return self.origin + Vector((x*c-y*s, x*s+y*c, z))

    def add(self, verts, faces, mat):
        offset = len(self.verts)
        self.verts.extend(verts)
        slot = self.slots.setdefault(mat,len(self.slots))
        for f in faces:
            self.faces.append(tuple(v+offset for v in f))
            self.assign.append(slot)

    def box(self, x, y, z, w, d, h, mat):
        self.add(((x+i,y+j,z+l) for i,j,l in self.k.corners((w,d,h))), self.k.F, mat)

    def prism(self, poly, front, back, mat):
        """Extrude an X,Z outline written counterclockwise as seen from the front."""
        self.loft([[(x,y,z) for x,z in poly] for y in (front,back)], mat)

    def loft(self, rings, mat):
        n = len(rings[0])
        end = n*(len(rings)-1)
        faces = [tuple(range(n)),tuple(reversed(range(end,end+n)))]
        for j in range(0,end,n):
            for i in range(n):
                a, b = j+i, j+(i+1)%n
                faces.append((a, n+a, n+b, b))
        self.add([co for ring in rings for co in ring], faces, mat)

    def rod(self, a, b, r, mat, n=8, tip=None):
        a, b = Vector(a), Vector(b)
        direction = (b-a).normalized()
        axis = (0,1,0) if abs(direction.z) > .91 else (0,0,1)
        u = direction.cross(axis).normalized()
        v = u.cross(direction)
        self.loft([[o+rad*(u*cos(i*2*pi/n)+v*sin(i*2*pi/n)) for i in range(n)]
                   for o,rad in ((a,r),(b, r if tip is None else tip))],mat)

    def line(self, pts, radius, mat, n=6):
        for a,b in zip(pts,pts[1:]):
            self.rod(a,b,radius,mat,n)

    def face(self, x, y, z, radius, depth, mat, n=16):
        self.rod((x,y,z),(x,y+depth,z),radius,mat,n)

    def label(self, body, x, y, z, size, mat, spacing=1, depth=.003):
        ob = self.k.label(self.name+' | '+body,body,self.xyz(x,y,z),size,self.m[mat],
                          rot=(pi/2,0,self.angle),depth=depth)
        ob.data.space_character = spacing
        return ob

    def light(self, cue, pos, tint, watts, size, target=None):
        return self.k.light('City | '+cue,self.xyz(*pos),tint,watts,size,
                            self.xyz(*target) if target is not None else None)

    def done(self):
        ob = self.k.mesh(self.name,self.verts,self.faces,None,self.origin,(0,0,self.angle))
        for key in self.slots:
            ob.data.materials.append(self.m[key])
        ob.data.polygons.foreach_set('material_index', self.assign)
        return ob
