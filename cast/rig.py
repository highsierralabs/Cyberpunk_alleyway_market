"""Native Blender transform cycles for an ensemble in a single world.

The solve is performed once at build time. Left and right sleeves pivot on the
same points as the grips, so opening the delivered file needs no Python.
"""
from math import sqrt
from mathutils import Matrix, Vector, Euler
from . import faces, wardrobe
from .parts import hand


def ease(x):
    x = min(1., max(0., x))
    return x*x*(3-2*x)


def window(t, a, b, c, d):
    return ease((t-a)/(b-a)) * ease((d-t)/(d-c))


def bend(a, b, pole, l1, l2):
    """Two-link joint solve adapted from the apartment motion study."""
    a, b = Vector(a), Vector(b)
    axis = b-a
    d = max(.001, axis.length)
    axis.normalize()
    ortho = Vector(pole)
    ortho = (ortho - axis*ortho.dot(axis)).normalized()
    u = (l1*l1-l2*l2+d*d)/(2*d)
    return a + axis*u + ortho*sqrt(max(.0006,l1*l1-u*u))


def key(o, channel, frame):
    o.keyframe_insert(data_path=channel, frame=frame)


class Actor:
    def __init__(self, w, title, xy, yaw, colors, mode, variant, hip, scale=1):
        self.w = w
        self.k = w.k
        self.title = title
        self.root = self.k.pivot('Cast | ' + title, (*xy, 0), (0,0,yaw))
        self.root.empty_display_size = .16
        self.root.scale = (scale,)*3
        self.variant, self.mode, self.hip = variant, mode, hip
        self.style, self.skin, self.hair, self.coat, self.accent, self.light = colors
        self.objects = {}
        self.f = 0
        self.body_offset = Vector((0,0,0))
        self.width = 1 if mode in ('eat','cook') else (.945,1.025,1.095,1)[variant%4]
        self.arms = {}
        self.hands = {}
        if mode != 'walk':
            s = w.batch()
            wardrobe.trousers(s,hip,variant,self.accent,mode=='eat')
            s.finish(self.root,title+' / boots',('trousers',hip,variant%12,self.accent,mode))
        self.torso = self.part('jacket',wardrobe.jacket,
                               self.skin,self.coat,self.accent,self.light,variant,mode)
        self.torso.scale.x = self.width
        self.head = self.part('head',faces.portrait,self.style,self.skin,
                              self.hair,self.accent,self.light)
        self.eyes = self.part('eyes',faces.eyes,self.style,parent=self.head)
        self.eyes.location.z = -.026
        self.lips = self.part('smile',faces.lips,self.skin,parent=self.head)
        self.lips.location = (0,-.117,-.093)
        self.blink()
        for d in (-1,1):
            self.arms[d] = tuple(
                self.part(('upper arm ' if upper else 'forearm ')+str(d),wardrobe.sleeve,
                          self.coat,self.skin,self.accent,self.light,upper,mode=='cook')
                for upper in (True,False))

    def part(self, label, build, *parameters, parent=None):
        cachekey = (build.__name__,*parameters)
        s = self.w.batch()
        if cachekey not in self.w.parts:
            build(s,*parameters)
        return s.finish(parent or self.root,self.title+' / '+label,cachekey)

    def blink(self):
        # Eyelids close quickly, ease open, then wait. Stagger both phase and period.
        start = -(self.variant*29 % 81)
        period = 88 + self.variant*19 % 51
        for frame, scale in [(0,1),(4,1),(6,.115),(7,.115),(10,1),(period,1)]:
            self.eyes.scale.z = scale
            self.eyes.keyframe_insert(data_path='scale',index=2,frame=start+frame)
        self.k.cycles(self.eyes)

    def key(self,o,channel):
        self.objects[o.name] = o
        key(o, channel, self.f)

    def move(self,o,p,rot=None):
        o.location = p
        self.key(o,'location')
        if rot is not None:
            o.rotation_euler = rot
            self.key(o,'rotation_euler')

    def link(self,o,a,b,length=.303):
        """Track +Z down the sleeve with a stable transverse axis at the elbow."""
        a, b = Vector(a), Vector(b)
        z = (b-a).normalized()
        y = z.cross(Vector((1,0,0))).normalized()
        x = y.cross(z)
        q = Matrix((x,y,z)).transposed().to_quaternion()
        o.rotation_mode = 'QUATERNION'
        if o.rotation_quaternion.dot(q)<0:
            q.negate()
        self.move(o,a)
        o.rotation_quaternion = q
        self.key(o,'rotation_quaternion')
        o.scale.z = (b-a).length / length
        o.keyframe_insert(data_path='scale',index=2,frame=self.f)

    def pose(self,offset,head,angles,open_lips=0):
        self.body_offset = Vector(offset)
        # Keep the belt on the pelvis when a shopper leans over a bin.
        if self.mode=='walk':
            self.move(self.torso,self.body_offset+Vector((0,0,self.hip)))
        else:
            x,y,z = self.body_offset
            self.move(self.torso,(0,0,self.hip+z),(-y/.455,x/.455,0))
        self.move(self.head,Vector(head)+self.body_offset,angles)
        if self.mode in ('eat','chat','browse','vendor','queue','cook'):
            self.lips.scale = (1-.21*open_lips,1,1+2.68*open_lips)
            self.key(self.lips,'scale')
        return self.head.location + Euler(angles).to_matrix() @ self.lips.location

    def reach(self,d,wrist,pole=None,role=None):
        shoulder = self.torso.location + self.torso.rotation_euler.to_matrix() @ Vector(
            (d*.202*self.width,-.058,.454))
        elbow = bend(shoulder,wrist,pole or (d*.76,.52,-1),.314,.29)
        upper, lower = self.arms[d]
        self.link(upper,shoulder,elbow)
        self.link(lower,elbow,wrist)
        if role:
            lower['action_role'] = role

    def fingers(self,d,kind):
        """The origin of each hand is the grip, kept in the prop frame."""
        wrist = wrist_offset(d,kind)
        if d not in self.hands:
            self.hands[d] = self.part(kind+' '+str(d),grip,d,kind,self.skin)
        return self.hands[d],Vector(wrist)

    def hold(self,d,kind,p,rot=(0,0,0),*,role=None,pole=None):
        ob, wrist = self.fingers(d,kind)
        self.move(ob,p,rot)
        self.reach(d,Vector(p)+Euler(rot).to_matrix()@wrist,pole,role)
        return ob

    def animate(self,perform,period,steps,offset):
        for i in range(steps+1):
            self.f = 1-offset+i*period/steps
            perform(i/steps)
        for o in self.objects.values():
            self.k.cycles(o,interpolation='LINEAR')


def wrist_offset(d,kind):
    return {
        'grip': (d*.045,.062,-.008), 'pan': (-d*.045,.065,.014),
        'sticks': (d*.052,.064,-.033), 'palm': (d*.022,.073,-.014),
        'hang': (0,.015,.071), 'point': (d*.024,.07,.015),
        'phone': (d*.057,.029,-.057), 'rod': (d*.051,.05,-.011),
        'cup': (d*.073,.051,-.011), 'case': (d*.067,.047,-.014)
    }[kind]


def grip(s,d,kind,skin):
    w = wrist_offset(d,kind)
    # Sideways spread on a handle, vertical spread on a shaft.
    if kind=='grip':
        args=((d*.019,-.012,.02),(-d*.018,-.015,-.011),(-d*.016,.018,.015),(d*.005,-.012,-.007))
    elif kind=='pan':
        args=((d*.009,-.015,.026),(d*.012,-.022,-.023),(-d*.03,-.006,-.005),(.012*d,.005,.003))
    elif kind=='sticks':
        args=((d*.021,-.01,.002),(-d*.012,-.014,-.01),(-d*.018,.01,.014),(0,.004,.011))
    elif kind=='hang':
        args=((0,-.003,0),(-d*.016,-.019,-.041),(-d*.012,-.031,.009),(0,.012,0))
    elif kind=='palm':
        args=((0,0,0),(-d*.021,-.049,.006),(-d*.041,-.017,.025),(.012,.002,0))
    elif kind=='point':
        args=((0,0,0),(-d*.012,-.027,-.018),(-d*.031,-.021,.003),(.012,.003,.002))
    elif kind=='cup':
        args=((d*.043,-.018,0),(d*.009,-.043,0),(d*.002,.047,.021),(0,0,.012))
    elif kind=='case':
        args=((d*.007,.001,-.018),(-d*.034,-.013,-.016),(-d*.023,.016,.023),(0,.012,0))
    elif kind=='phone':
        args=((d*.024,-.006,-.031),(-d*.014,-.02,-.029),(d*.001,.018,-.017),(0,0,.011))
    else:
        args=((d*.024,-.015,0),(-d*.013,-.024,0),(-d*.024,.003,.018),(0,0,.012))
    point = (0 if d>0 else 3,(-d*.031,-.077,-.016)) if kind=='point' else None
    hand(s,w,*args[:3],skin,args[3],point)
    s.oval(w,(.032,.034,.032),skin,n=9,bands=4)
