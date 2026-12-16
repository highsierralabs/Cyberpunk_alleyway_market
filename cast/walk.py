"""Foot contact gait and continuous lane paths, without teleports or drivers."""
from math import cos, sin, tau, pi, floor
from mathutils import Vector
from .rig import Actor, bend, key
from .parts import shoes


def trouser_leg(s,upper,tint):
    if upper:
        s.tube((0,0,0),(0,0,.421),.093,'denim',.079,10)
        s.oval((0,0,.416),(.081,.084,.083),'denim',n=9,bands=5)
    else:
        s.tube((0,0,0),(0,0,.419),.076,'denim',.049,10)
        s.cyl((0,0,.363),.06,.051,tint,10,.059)
        s.cyl((0,0,.35),.061,.009,'pearl',10,.06)


def trainer(s,d):
    shoes(s,(0,0,0),'graphite',floor=-.117,yaw=.087*d)


def gait(a,period,travel,offset):
    legs = {}
    for d in (-1,1):
        legs[d] = (a.part('thigh '+str(d),trouser_leg,True,a.accent),
                   a.part('shin '+str(d),trouser_leg,False,a.accent),
                   a.part('shoe '+str(d),trainer,d))
    s = a.w.batch()
    s.oval((0,.012,0),(.174,.134,.12),'denim',n=10,bands=5)
    pelvis = s.finish(a.root,a.title+' / hips',('walk hips',))

    def perform(t):
        q = tau*t
        sway = Vector((.017*sin(q),0,-.015*cos(2*q)))
        a.move(pelvis,sway+Vector((0,0,a.hip)))
        a.pose(sway,(0,-.141,a.hip+.723),(.137+.019*cos(2*q),-.024*sin(q),
                                           .086*(-1)**a.variant+.038*sin(q)))
        for d in (-1,1):
            u = (t+(.5 if d<0 else 0))%1
            # The planted half-step cancels horizontal root travel on the straight.
            v = max(0,2*u-1)
            y = (u-.25)*travel if u<.5 else .25*travel*cos(pi*v)
            lift = .104*sin(pi*v)
            pitch = .337*sin(pi*v)*cos(pi*v)
            ankle = Vector((d*.109,y,.117+lift))
            hip = sway+Vector((d*.093,0,a.hip))
            knee = bend(hip,ankle,(d*.065,-1,0),.424,.414)
            thigh, shin, shoe = legs[d]
            a.link(thigh,hip,knee,.421)
            a.link(shin,knee,ankle,.419)
            a.move(shoe,ankle,(pitch,0,0))
            a.hold(d,'hang',(d*.26+sway.x,-.077+d*.197*cos(q),
                             a.hip-.171+.06*cos(q)**2+sway.z),
                   (-.218*d*cos(q),.056*d,0),pole=(d*.26,1,-.15))

    a.animate(perform,period,24,offset)


def route(a,distance,speed,frames):
    """Linear long straightaways, finely sampled turns just inside each end of the block."""
    radius, low, high = 2.025, 2.7, 53.85
    straight = high-low
    arc = pi*radius
    loop = 2*(straight+arc)
    end = distance+speed*frames
    knots = {distance,end}
    for lap in range(3):
        for base in (straight,2*straight+arc):
            for i in range(29):
                s = lap*loop+base+arc*i/28
                if distance<s<end:
                    knots.add(s)
    for s in sorted(knots):
        lap, u = floor(s/loop), s%loop
        if u<=straight:
            pos, angle = (radius,low+u,0),pi
        elif u<=straight+arc:
            turn = (u-straight)/radius
            pos = (radius*cos(turn),high+radius*sin(turn),0)
            angle = pi+turn
        elif u<=2*straight+arc:
            pos, angle = (-radius,high-(u-straight-arc),0),tau
        else:
            turn = (u-2*straight-arc)/radius
            pos = (-radius*cos(turn),low-radius*sin(turn),0)
            angle = tau+turn
        frame = 1+(s-distance)/speed
        a.root.location = pos
        a.root.rotation_euler.z = angle+lap*tau
        key(a.root,'location',frame)
        a.root.keyframe_insert(data_path='rotation_euler',index=2,frame=frame)
    for layer in a.root.animation_data.action.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                for curve in bag.fcurves:
                    for point in curve.keyframe_points:
                        point.interpolation='LINEAR'


def commuters(w,cut,looks):
    w.k.group('Cast | Foot traffic')
    # Leave the near camera runs clear during Fire, Silicon, Rewind and Umbra.
    for i,(start,look,period,scale,rate) in enumerate([
        (0,25,26,.946,1.041),(12,19,28,.984,1.015),(24,26,25,1.029,1.069),
        (38,22,26,1.011,1.035),(60,18,25,.961,1.05),(66,17,27,1.064,1.032),
        (85,23,25,.942,1.051),(108,20,28,1.029,1.028)
    ]):
        a = Actor(w,'Commuter '+str(i+1),(0,0),0,looks[look],'walk',i+65,.903,scale)
        speed = rate/cut['fps']
        gait(a,period,speed*period/scale,3*i)
        route(a,start,speed,cut['frames'])
