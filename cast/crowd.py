"""Conversations, takeout and the line outside Umbra."""
from math import atan2, cos, pi, sin, tau
from mathutils import Euler, Vector
from . import props
from .rig import Actor, window


def conversation(a,kind,d,period,offset):
    h = a.hip
    if kind=='shade':
        canopy = a.part('rain canopy',props.umbrella,a.coat,a.accent,a.light)
    if kind=='screen':
        phone = a.part('messages',props.reader,a.accent,a.light)
    if kind=='drink':
        cup = a.part('bubble tea',props.soda,a.accent,a.light)
    if kind=='skewer':
        stick = a.part('hot skewer',props.skewer)

    def perform(t):
        q = tau*t
        tell = window(t,.06,.234,.493,.677)
        listen = window(t,.48,.674,.733,.962)
        answer = window(t,.139,.212,.364,.469)
        dy = .012*cos(q)
        bend = .035*sin(3*q)*tell+.05*sin(2*q)*listen
        glance = -.174*d*sin(q)+.114*d*listen
        down = .338 if kind=='screen' else .059
        if a.mode=='queue':
            glance += .24*d*listen
        if kind=='screen':
            down -= .188*listen
        if kind=='door':
            glance += .249*sin(q)
        a.pose((.022*sin(q),dy,.008*sin(2*q)),
               (0,-.129,h+.725),(down+bend,-.054*cos(q),glance),
               (.11+.49*answer+.13*tell)*(1+.48*sin(6*q)))

        if kind=='shade':
            # The shaft sits outside the cheek plane. Tip the canopy back over the carrier.
            p = Vector((d*.235,-.294+dy,h+.463+.012*sin(q)))
            rot = (-.31+.029*sin(q),-.092*d+.026*cos(q),.037*sin(q))
            a.hold(d,'rod',p,rot)
            a.move(canopy,p,rot)
        elif kind=='screen':
            p = Vector((d*(.131-.061*listen),-.416-.054*tell,h+.363+.096*listen))
            rot = (.44+.136*sin(q),-.092*d,.169*d-.341*d*listen)
            a.move(phone,p,rot)
            a.hold(d,'phone',p,rot)
        elif kind=='drink':
            p = Vector((d*(.202-.056*listen),-.359+.037*sin(q),h+.184+.124*listen))
            rot = (-.076+.036*cos(q),.049*d*sin(q),-.154*d)
            a.move(cup,p,rot)
            a.hold(d,'cup',p,rot)
        elif kind=='skewer':
            p = Vector((d*(.154-.059*tell),-.366+.032*sin(q),h+.223+.111*tell))
            rot = (-.106-.177*tell,.102*sin(q),0)
            a.move(stick,p,rot)
            a.hold(d,'rod',p,rot)
        elif kind=='door':
            p = (d*(.238+.091*tell),-.417-.082*tell,h+.316+.074*listen)
            a.hold(d,'palm',p,(-.459-.6*tell,.48*d,.128*d))
        else:
            a.hold(d,'hang',(d*.265,-.096-.041*sin(q),h-.168+.018*listen))

        if kind=='screen':
            p = Vector((-d*(.168-.142*tell),-.366-.051*tell,h+.311+.097*tell))
            a.hold(-d,'point',p,(0,.09*d,d*.28))
        elif kind in ('door','quiet','skewer'):
            a.hold(-d,'hang',(-d*.278,-.083-.046*cos(q),h-.161+.014*tell))
        else:
            # A beat, pause, and a smaller response. The listener is on a different period.
            swing = tell+.32*listen
            p = Vector((-d*(.235+.094*answer),-.264-.213*swing,
                        h+.11+.192*tell+.075*sin(q)*swing+.112*answer))
            rot = (-.156-.497*tell,d*(.34+.79*swing),-.203*d)
            a.hold(-d,'point' if kind=='shade' and a.variant%2 else 'palm',p,rot)
    a.animate(perform,period,24,offset)


def standing(w,b,i,looks,cfg):
    name,side = b['id'],b['side']
    style,kind,offset = {
        'W2':(24,'drink',1.85),'W4':(6,'drink',-1.52),'W7':(15,'skewer',1.35),
        'E3':(12,'skewer',-1.65),'E6':(9,'skewer',1.52),'E7':(8,'drink',-1.38)
    }[name]
    a = Actor(w,name+' takeout',(side*cfg['customer_x'],b['y']+offset),
              side*pi/2-.157*side*(1 if offset>0 else -1),looks[style],
              'chat',i+41,.882+.014*(i%6))
    conversation(a,kind,side,133+i*3,15*i)


def groups(w,block,looks):
    """Keep shoulder room between groups and the two moving streams."""
    contacts = block['contacts']
    main = contacts['group']['center']
    entries = [main[:2],*contacts['groups_additional']]
    layouts = [
        # X and Y relative to the conversation, appearance, business, working side, height.
        [(-.81,-.35,10,'shade',1,.935),(.79,.18,15,'shade',-1,.886),
         (-.113,.847,11,'drink',1,.95)],
        [(-.498,-.29,22,'shade',-1,.92),(.532,.082,13,'screen',-1,.871),
         (-.143,.667,8,'drink',1,.912)],
        [(-.495,.027,18,'screen',1,.878),(.557,-.319,21,'skewer',-1,.973),
         (.183,.683,12,'talk',1,.929)],
        [(-.465,-.396,14,'drink',1,.915),(.361,.175,7,'shade',-1,.959),
         (-.49,.678,2,'talk',-1,.902)]
    ]
    for j,((cx,cy),specs) in enumerate(zip(entries,layouts)):
        w.k.group('Cast | Crossing '+str(j+1))
        for m,(dx,dy,style,kind,d,hip) in enumerate(specs):
            yaw = atan2(-dx,dy)
            if j==0 and m==0:
                yaw -= .24
            n = 3*j+m
            a = Actor(w,'Circle '+str(j+1)+' / '+str(m+1),(cx+dx,cy+dy),
                      yaw,looks[style],'chat',n+27,hip)
            conversation(a,kind,d,91+(n*23)%71,(31+73*n)%109)

    w.k.group('Cast | Umbra line')
    for i,(x,y,yaw,style,kind) in enumerate([
        (-1.67,57.54,2.97,25,'screen'),(-1.39,58.53,-2.7,27,'quiet'),
        (-1.74,59.58,.84,4,'drink'),(-1.28,60.47,-2.65,23,'talk'),
        (-1.61,61.41,2.62,20,'screen'),(-.96,62.19,1.94,12,'quiet'),
        (1.08,62.56,-.68,17,'door')
    ]):
        title = 'Door host' if kind=='door' else 'Umbra queue '+str(i+1)
        a = Actor(w,title,(x,y),yaw,looks[style],'queue',i+49,.89+.021*(i%5))
        conversation(a,kind,-1 if i%2 else 1,117+(i*17)%53,28*i)
