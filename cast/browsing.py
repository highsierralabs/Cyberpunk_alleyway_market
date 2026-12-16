"""The retail counters. A buyer turns a cassette over, another selects a part."""
from math import sin, cos, tau, pi
from mathutils import Euler, Vector
from . import props
from .rig import Actor, window


def panel(a,prop,center,rot,role=None):
    """Solve both hands to the same two edges of a rigid object."""
    a.move(prop,center,rot)
    basis = Euler(rot).to_matrix()
    for d in (-1,1):
        p = center + basis @ Vector((d*.091,.008,0))
        a.hold(d,'case',p,rot,role=role,pole=(d*.76,.42,-.97))


def inspection(a,side,period,offset,depth,vhs=False):
    item = a.part('home movie' if vhs else 'processor',props.cassette if vhs else props.board)
    h = a.hip
    def perform(t):
        q = tau*t
        pick = window(t,.055,.337,.728,.973)
        tilt = window(t,.32,.478,.59,.79)
        ask = window(t,.51,.646,.725,.883)
        a.pose((.026*sin(q),-.076*(1-pick),.009*sin(2*q)),
               (0,-.155,h+.707),(.39-.217*pick-.116*ask,
               .059*sin(q),-side*(.055+.49*ask)),ask*(.41+.38*sin(q*9)))
        center = Vector((.048*sin(q)*pick,-depth+(depth-.406)*pick,
                         (1.282 if vhs else 1.18)+(.187 if vhs else .258)*pick+.018*tilt))
        rot = (-.83*pick-.263*tilt,.206*tilt,-side*.209*pick*sin(q))
        panel(a,item,center,rot,'browse')
    a.animate(perform,period,32,offset)


def selecting(a,side,period,offset,depth):
    d = -side
    phone = a.part('terminal',props.reader,a.accent,a.light)
    h = a.hip
    def perform(t):
        q = tau*t
        reach = window(t,.045,.301,.547,.806)
        ask = window(t,.395,.579,.751,.94)
        # W3 touches down at y+1.44. Linger, then indicate the next slot.
        tap = .016*(1-cos(6*q))*reach
        a.pose((.019*d*sin(q),-.058*reach,-.018*reach),
               (0,-.17,h+.715),(.36-.303*ask,.063*d*sin(q),d*(.03+.55*ask)),
               ask*(.36+.32*sin(q*8)))
        p = Vector((d*(.164-.073*reach+.042*reach*sin(q*2)),
                    -.36-(depth-.437)*reach,1.403-.217*reach+tap))
        a.hold(d,'point',p,(-.182*(1-reach),.1*d,-d*.193*(1-reach)),role='browse')
        loc = Vector((-d*.18,-.305-.053*cos(q),h+.328+.047*sin(q)))
        rot = (.371+.171*sin(q),d*.11,d*.153)
        a.move(phone,loc,rot)
        a.hold(-d,'phone',loc,rot)
    a.animate(perform,period,32,offset)


def merchant(a,side,period,offset,shows,vhs=False):
    h = a.hip
    if shows:
        item = a.part('demonstration',props.cassette if vhs else props.board)
    def perform(t):
        q = tau*t
        offer = window(t,.08,.347,.639,.92)
        speak = window(t,.213,.46,.73,.92)
        a.pose((.021*sin(q),-.024*offer,.012*cos(q*2)),
               (0,-.157,h+.701),(.274-.204*offer+.042*sin(q*4),.046*sin(q),
               -side*(.14+.368*offer)),speak*(.36+.34*sin(7*q)))
        if shows:
            c = Vector((-.057*side*offer,-.355-.141*offer,h+.347+.15*offer))
            r = (.408+.568*offer,.217*sin(q),-side*.314*offer)
            panel(a,item,c,r)
        else:
            a.hold(side,'palm',(side*.201,-.53,1.034),(.155,0,0))
            loc = Vector((-side*(.116+.201*offer),-.5-.047*offer,1.115+.298*offer))
            a.hold(-side,'palm',loc,(-.52*offer,-side*.32,-side*.131))
    a.animate(perform,period,24,offset)


def stall(w,block,b,i,looks):
    cfg = block['bay']
    contacts = block['contacts']
    side, y, name = b['side'], b['y'], b['id']
    vhs = name=='E4'
    styles = {'W3':(9,7),'E4':(4,6),'E1':(3,10),'E5':(5,11),'W6':(14,12)}
    staff, patron = styles[name]
    seller = Actor(w,name+' shopkeeper',(side*cfg['vendor_x'],y),-side*pi/2,
                            looks[staff],'vendor',i+5,.922+.013*(i%4))
    merchant(seller,side,118+5*i,(i*41)%89,name in ('E1','E4','W6'),vhs)
    cy = contacts.get(name,{}).get('browser_y',y+1.5)
    buyer = Actor(w,name+' browser',(side*cfg['customer_x'],cy),side*pi/2,
                           looks[patron],'browse',i+17,.915+.016*(i%4))
    if name in ('W3','E1','E5'):
        selecting(buyer,side,129+i*5,43+i*13,3.44-cfg['customer_x'])
    else:
        inspection(buyer,side,138+i*4,21+i*7,3.45-cfg['customer_x'],vhs)
