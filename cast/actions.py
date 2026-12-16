"""Close performances. Prop positions below are relative to the contracted contacts."""
from math import cos, sin, tau, pi
from mathutils import Vector, Euler
from .rig import ease, window


def ladle(s,d):
    """Spun metal cup, turned wooden grip and a brass eye at the butt."""
    s.rings([(-.036,.018,.018),(-.033,.036,.036),(-.022,.056,.056),
             (.001,.074,.074),(.015,.076,.076),(.017,.069,.069),
             (.003,.066,.066),(-.016,.052,.052),(-.026,.03,.03)],'steel',16)
    s.halo((0,0,.013),.074,.004,'gold',n=16)
    axis=Vector((d*.163,.308,.224))
    s.tube((d*.021,.048,.002),axis*1.24,.016,'steel',.012,10)
    s.tube(axis*.748,axis*1.26,.022,'leather',.024,10)
    for x in (.743,.792,1.17,1.24):
        s.tube(axis*x,axis*(x+.023),.025,'brass',.026,10)
    s.oval(axis*1.272,(.024,.024,.022),'gold',n=9,bands=5)


def garnish(s):
    for j in range(6):
        a = j*tau/6
        pos = (.035*cos(a),.037*sin(a),.008+(j%3)*.009)
        s.box(pos,(.032,.019,.026),('peppers','scallion','glaze')[j%3],(.3,j*.43,a))
    s.oval((0,0,.024),(.032,.026,.019),'glaze',n=9,bands=4)
    s.path([(-.05,.011,.031),(-.026,-.023,.048),(.008,-.018,.049),
            (.034,.019,.03),(.054,.031,.012)],.0045,'noodle')


def cooking(a,center,grasp,d,period,offset):
    scoop = a.part('ladle',ladle,d)
    veg = a.part('scoop',garnish)
    grip = Vector((d*.163,.308,.224))
    h = a.hip

    def perform(t):
        q = tau*t
        # Two sweeps, then a scoop above the rim. The vegetables leave as the bowl rolls.
        lift = window(t,.45,.645,.71,.899)
        tip = window(t,.694,.785,.816,.91)
        phase = 2*q+.31*sin(q)
        path = Vector((.143*sin(phase), .124*cos(phase),
                       .009+.013*sin(phase+.3)+.173*lift))
        pivot = center+path
        rot = (.097*cos(q)-.092*lift, -.106*sin(phase)+d*.945*tip,
               -.21*sin(phase)-d*.13)
        basis = Euler(rot).to_matrix()
        a.move(scoop,pivot,rot)
        drop = ease((t-.736)/.102)
        dest = pivot + basis@Vector((0,0,.003))
        dest.x += d*.069*drop
        dest.z += .036*sin(drop*pi)
        dest.z += (center.z-.029-dest.z)*drop**2
        a.move(veg,dest,(rot[0],rot[1]+drop*2,rot[2]))
        visible = .001+.999*window(t,.32,.482,.807,.852)
        veg.scale = (visible,)*3
        a.key(veg,'scale')
        sway = (.022*sin(phase),-.013*cos(q),.009*cos(2*q))
        a.pose(sway,(0,-.16,h+.708),(.346+.062*cos(phase)-.124*lift,
              -.067*d,-.09*d+.186*sin(phase)),.11*(1+sin(2*q)))
        a.hold(d,'grip',pivot+basis@grip,rot,role='cook')
        a.hold(-d,'pan',grasp,(0,.1*d,-.115*d))

    a.animate(perform,period,40,offset)


def chopsticks(s):
    # Local Z runs from the pinched food toward the fingers.
    for d in (-1,1):
        b = Vector((0,d*.014,.313))
        u = Vector((0,d*.006,0))
        s.tube(u,b,.0038,'noodle',.0063,8)
        s.tube(u.lerp(b,.62),b,.0067,'cherry',.0071,8)
        for v in (.847,.924,.981):
            s.tube(u.lerp(b,v),u.lerp(b,v+.017),.0074,'gold',n=8)


def dumpling(s):
    s.oval((0,0,0),(.027,.02,.019),'glaze',(.2,.05,.3),n=10,bands=5)
    for j in range(-2,3):
        s.oval((.008*j,-.008,.012),(.004,.009,.007),'noodle',n=7,bands=4)


def noodles(s):
    # The first two turns sit between the sticks. The remainder hangs under gravity.
    for d in range(4):
        path = []
        for j in range(10):
            phase = j*.96+d*.68
            path.append((.0085*(d-1.5)+.007*cos(phase),.009*sin(phase),
                         .002-j*.0172*(1-d*.072)))
        s.path(path,.0041,'noodle' if d%2 else 'glaze',n=6)
    s.oval((0,0,.002),(.024,.016,.014),'noodle',n=8,bands=4)
    s.box((.009,.003,-.009),(.011,.019,.015),'scallion',(.09,.26,.18))


def dining(a,bowl,d,period,offset,parcel=False):
    sticks = a.part('lacquer sticks',chopsticks)
    bite = a.part('morsel',dumpling if parcel else noodles)
    h = a.hip
    lateral = a.variant%3-1

    def perform(t):
        q = tau*t
        up = window(t,.112,.435,.566,.884)
        chew = window(t,.568,.631,.81,.922)
        slurp = ease((t-.448)/.123)
        nod = sin(q*6)*chew
        body = (.008*sin(q),-.039*(1-up)-.021*up,.009*cos(q)-.006*nod)
        face = (.252-.164*up+.049*nod, .041*lateral,
                d*.113*up+.094*sin(q)+.054*lateral)
        lips = a.pose(body,(.013*d,-.166-.029*up,h+.755-.013*up),face,
                      window(t,.355,.443,.516,.586)+.15*(1+nod)*chew)
        # Pinch the serving, turn the sticks sideways as the bite reaches the mouth.
        source = bowl+Vector((d*(.048+.032*sin(q)),.048+.018*sin(3*q),-.002))
        target = lips+Euler(face).to_matrix()@Vector((0,-.016+.014*slurp,.001))
        tip = source.lerp(target,up)
        tip.z += .072*sin(pi*up)
        pinch = Vector((d*(.154+.033*up),.155-.314*up,.129-.08*up)).normalized()
        held = tip + .229*pinch
        a.link(sticks,tip,held,.229)
        a.hold(d,'sticks',held,(-.22+.25*up,d*.14,-d*.24*up),
               role='eat',pole=(d*.77,.37,-.95))
        # Keep the other palm and curled fingers on the lip of the counter.
        a.hold(-d,'palm',(-d*.183,-.583,1.013),(.15,-.035*d,d*.112),
               pole=(-d*.8,.42,-1))
        a.move(bite,tip,(.06*sin(q*3),.08*cos(q*2),q))
        visibility = max(.001,window(t,.05,.113,.47,.56))
        drape = 1 if parcel else .96-.82*ease((t-.421)/.139)
        bite.scale = (visibility,visibility,visibility*drape)
        a.key(bite,'scale')

    a.animate(perform,period,48,offset)
