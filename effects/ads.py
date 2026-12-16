"""Suspended signage, a kinetic cassette and a jellyfish advertisement."""
import math
from math import pi,cos,sin,tau

def displays(k,iron,steel,brass,icy,coral,yellow,froth,tube):
    k.group('FX | Loom / deep blue tonic')
    magenta=k.mat('FX | uv pink','fb46ac',emit=3.2)
    mint=k.mat('FX | sea glass','24dce6',emit=1.08,alpha=.35)
    grape=k.mat('FX | grape soda','5c27f5',emit=1.25,alpha=.32)
    def halo(pos,r,m,n=36,thick=.011):
        x,y,z=pos
        return k.line('FX | halo',[(x+r*cos(i*tau/n),y+r*sin(i*tau/n),z) for i in range(n)],thick,m,True,n=0)
    def station(x,y,z,color):
        sign=1 if x>0 else -1
        k.rod('FX | tether',(x,y,z-.105),(6.39*sign,y,z-.105),.051,iron)
        k.rod('FX | cantilever',(x,y,z-.115),(5.65*sign,y,z+.72),.033,steel)
        k.cyl('FX | projector',(x,y,z-.04),.39,.125,iron,18,top=.47)
        for j in range(3):halo((x,y,z+.028+.039*j),.44-j*.105,color,thick=.015)
        k.light('FX | projection spill',(x,y,z+.57),'54d9ff' if color==icy else 'fe408e',49,.65)
    # Medusa soda. Stacked bell rings and an undulating transparent skirt.
    x,y,z=2.84,39.35,3.37
    station(x,y,z,magenta)
    med=k.pivot('FX | medusa',(x,y,z+2.15))
    med.driver_add('location',2).driver.expression=f'{z+2.15}+.139*sin(frame*.091)'
    med.driver_add('rotation_euler',2).driver.expression='frame*.014'
    def child(o,par=med):
        o.parent=par
        o.visible_shadow=False
        return o
    bell=child(k.pivot('FX | pulse'))
    for axis in (0,1,2):
        bell.driver_add('scale',axis).driver.expression=('1+.064*cos(frame*.091)' if axis!=2 else '1-.07*cos(frame*.091)')
    levels=[(.074,.653),(.365,.594),(.618,.463),(.825,.25),(.913,.032),(.913,-.095)]
    v=[];faces=[]
    for j,(r,h) in enumerate(levels):
        pts=[(r*cos(q*tau/40),r*sin(q*tau/40),h+(.059*cos(q*pi/2) if j==5 else 0)) for q in range(40)]
        child(k.line('FX | phosphor rim',pts,.015 if j in (0,4,5) else .009,[icy,magenta,tube,icy,magenta,froth][j],True,n=0),bell)
        v+=pts
        if j:
            for q in range(40):
                a=(j-1)*40+q;b=(j-1)*40+(q+1)%40
                faces.append((a,b,b+40,a+40))
    child(k.mesh('FX | translucent bell',v,faces,grape),bell)
    for q in range(0,40,2):
        child(k.line('FX | longitude',[v[q+i*40] for i in range(6)],.01,magenta if q%4 else icy,n=0),bell)
    for j in range(5):
        child(halo((0,0,.01+j*.055),.54-.061*j,icy if j%2 else tube,n=24),bell)
    for j in range(14):
        angle=tau*j/14
        length=1.03+.73*(.5+.5*sin(j*2.29))
        root=child(k.pivot('FX | current',(.55*cos(angle),.55*sin(angle),-.091)))
        root.rotation_euler.z=angle
        root.driver_add('rotation_euler',1).driver.expression=f'.21*sin({j*.825}+frame*.085)'
        pts=[]
        for n in range(18):
            u=n/17
            pts.append((.128*sin(u*8+j)*u-.18*u,.14*cos(u*8+j)*u,-u*length))
        child(k.line('FX | streaming tendril',pts,.018 if j%2 else .01,[icy,magenta,tube][j%3],n=0),root)
        child(k.cyl('FX | scintilla',pts[-1],.029,.068,froth,6),root)
    for i in range(12):
        a=i*2.399
        o=k.cyl('FX | bubble',(x+.84*cos(a),y+.84*sin(a),z),.044,.058,icy if i%2 else magenta,7,top=.022)
        o.driver_add('location',2).driver.expression=f'{z+.12}+((frame+{i*13})%167)*.0155'
        for axis in range(3):o.driver_add('scale',axis).driver.expression=f'sin(pi*((frame+{i*13})%167)/167)'
    # Rotating cassette. Bold spool hubs, transparent film and action lines.
    k.group('FX | magnetic memories')
    x,y,z=2.23,31.93,3.72
    station(x,y,z,icy)
    a=k.pivot('FX | fast forward',(x,y,z+1.06))
    a.driver_add('rotation_euler',2).driver.expression='-1.1+frame*.029'
    a.driver_add('location',2).driver.expression=f'{z+1.15}+.086*cos(frame*.113)'
    child(k.box('FX | memory',(0,0,0),(1.63,.219,.969),mint,.065),a)
    for s in (-1,1):
        child(k.line('FX | housing',[(xx,s*.12,zz) for xx,zz in [(-.77,-.47),(.77,-.47),(.81,-.43),(.81,.436),(.767,.47),(-.77,.47),(-.81,.43),(-.81,-.43)]],.019,icy,True,0),a)
        child(k.box('FX | write slider',(0,s*.136,-.354),(1.506,.021,.099),tube),a)
        for xx in (-.432,.432):
            child(k.cyl('FX | spool',(xx,s*.149,.063),.257,.024,grape,24,rot=(pi/2,0,0)),a)
            for r,m in [(.259,magenta),(.12,froth)]:
                child(k.line('FX | head',[(xx+r*cos(j*tau/28),s*.166,.063+r*sin(j*tau/28)) for j in range(28)],.015,m,True,0),a)
            for i in range(6):
                theta=i*tau/6
                child(k.box('FX | tape teeth',(xx+.098*cos(theta),s*.171,.063+.098*sin(theta)),(.038,.031,.037),froth),a)
    # Steam symbol above a suspended wireframe bowl. Viewed from all around.
    k.group('FX | bowl over the street')
    x,y,z=-2.03,9.9,3.62
    station(x,y,z,coral)
    a=k.pivot('FX | midnight special',(x,y,z+.82))
    a.driver_add('rotation_euler',2).driver.expression='frame*.021'
    a.driver_add('location',2).driver.expression=f'{z+.91}+.077*sin(frame*.096)'
    for j in range(10):
        child(halo((0,0,j*.061),.295+.48*(j/9)**.65,coral if j<8 else yellow,thick=.022),a)
    for j in range(12):
        ang=tau*j/12
        child(k.line('FX | porcelain',[(r*cos(ang),r*sin(ang),i*.061) for i,r in enumerate([.295+.48*(f/9)**.65 for f in range(10)])],.011,coral,n=0),a)
    for j in (-1,0,1):
        child(k.line('FX | steam',[(j*.26+.068*sin(f*.62),.124*j,.73+f*.04) for f in range(15)],.021,froth,n=0),a)
    for u in (-1,1):child(k.rod('FX | chopstick',(.23,u*.078,.395),(.964,u*.135,1.393),.021,yellow),a)
    # Suspended status lozenges on the deeper side walls. Dark surrounds leave breathing space.
    for i,(side,y,title,color) in enumerate([(-1,20.65,'BYTE',icy),(1,26.55,'FIRE',coral),(-1,35.83,'TEA',yellow),(-1,54.8,'LOOP',tube),(1,48.72,'OPEN',icy)]):
        x=side*3.23
        z=6.67+(i%3)*1.65
        k.rod('FX | cantilever',(x,y,z+1.69),(side*6.49,y,z+1.69),.056,steel)
        k.rod('FX | tensioning',(x,y,z-1.71),(side*6.49,y,z-1.71),.037,iron)
        k.box('FX | blade',(x,y,z),(1.11,.223,3.41),iron,.082)
        for facing in (-1,1):
            for p in (-1,1):
                k.box('FX | dash',(x+p*.486,y+.124*facing,z),(.022,.028,3.03),color)
            for j,c in enumerate(title):
                k.label('FX | tube',c,(x,y+.15*facing,z+((len(title)-1)*.5-j)*.73),.795,color,rot=(pi/2,0,0 if facing<0 else pi))
        k.light('FX | edge spill',(x,y-.29,z),'ff436e' if i in (1,2) else '42baff',45,1)
