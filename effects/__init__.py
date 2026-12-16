"""The argus moth on the arch, satellite adverts and a light shower."""
from math import pi, tau, cos, sin
from random import Random
import bpy

def build(k):
    from .rain import shower
    from .ads import displays
    k.group('FX | Mercury gate')
    # Fresnel glints on a dark crackle-painted cast frame. Independent projector arrays.
    iron=k.mat('FX | cast iron','142039',.32,.56,pixel=.048)
    steel=k.mat('FX | scored alloy','627186',.33,.65,pixel=.033)
    black=k.mat('FX | insulating rubber','091527',.65,pixel=.045)
    brass=k.mat('FX | copper foil','d57632',.3,.6,pixel=.026)
    coral=k.mat('FX | ruby glass','ff255d',emit=3.85)
    icy=k.mat('FX | ice pen','65fffb',emit=3.7)
    yellow=k.mat('FX | honey','ffab35',emit=3.5)
    froth=k.mat('FX | milk lamp','ffe9bb',emit=3.1)
    tube=k.mat('FX | indigo tube','7068ff',emit=3.3)
    k.box('FX | beam',(0,1.25,4.19),(9.52,.57,.23),iron,.058)
    k.box('FX | slit',(0,.935,4.235),(8.1,.04,.039),icy)
    k.box('FX | return',(0,1.545,4.21),(8.1,.04,.064),coral)
    k.box('FX | dark glass',(0,1.4,4.93),(8.1,.045,1.275),k.mat('FX | petrol glass','061737',.27,.42,alpha=.77),.035)
    for side in (-1,1):
        x=side*4.29
        def post(title,p,d,m,r=0):return k.box('FX | '+title,(x+p[0]*side,p[1]+1.18,p[2]),d,m,r)
        post('boot',(0,0,.49),(.86,.91,.98),iron,.075)
        post('slab',(0,0,2.95),(.54,.49,5.5),iron,.061)
        post('crown',(0,.04,5.62),(.77,.77,.27),steel,.06)
        post('riser',(.235,-.18,3.15),(.118,.21,5.1),brass,.028)
        post('arc strip',(-.23,-.261,3.15),(.054,.024,4.8),coral)
        post('arc strip',(-.23,.261,3.15),(.054,.024,4.8),coral)
        post('cap',(0,-.23,4.5),(.7,.32,.96),steel,.031)
        post('terminal',(0,-.34,1.65),(.43,.33,.74),black,.042)
        post('reader',(0,-.513,1.725),(.33,.012,.32),icy)
        post('slot',(0,-.519,1.457),(.21,.023,.042),yellow)
        for h in range(6):
            post('louvre',(0,-.4,4.23+h*.111),(.51,.07,.056),black)
            post('core',(0,-.445,4.25+h*.111),(.37,.016,.021),yellow if h<4 else coral)
        for z in [1.01,2.55,3.82,5.3]:
            post('brace',(0,0,z),(.72,.71,.11),steel,.02)
        for j in range(5):
            post('foot grating',(0,-.46,.19+.114*j),(.59,.03,.057),brass if j==4 else black)
        for j in range(2):
            k.rod('FX | brace',(x,1.15+j*.25,3.33),(side*3.28,1.15+j*.25,4.18),.072,brass)
        k.light('FX | pools',(x*.84,.64,3.89),'ff4b43',128,1.8,(x*.7,-.8,.02))
        k.light('FX | canopy',(x*.8,1.6,4.02),'3edcf4',89,1.35,(x*.78,3.75,.2))
        for j in range(10):
            k.box('FX | vernier',(side*(.38+j*.35),.86,4.23),(.125,.085,.07),froth if j%3==0 else brass)
        k.line('FX | copper neck',[(x,1.16,5.75),(x,1.16,5.91),(side*4.67,1.16,6.1),(side*4.95,1.16,6.08),(side*5.3,1.16,5.92),(side*6.48,1.16,5.79)],.027,black)
        k.line('FX | eyebrow',[(side*3.97,.78,4.53),(side*3.97,.78,5.275),(side*3.7,.78,5.55),(side*2.94,.78,5.55)],.021,icy)
        for q in range(3):
            xx=side*(3.51+q*.145)
            k.line('FX | arrivals',[(xx,.78,4.947),(xx-side*.11,.78,5.089),(xx,.78,5.231)],.018,yellow)
    k.boxes('FX | translucent scanlines',[((0,1.317,4.404+.049*n),(7.76,.012,.009)) for n in range(23)],k.mat('FX | raster','0b9fbc',emit=.62,alpha=.46))
    k.label('FX | precinct','N I G H T    M A R K E T      /      0 3',(0,.79,4.49),.227,yellow)
    k.light('FX | sky gate',(0,1.29,4.05),'1ac5ff',360,5.25,(0,1,0))
    # This is an open dot matrix, carried above a row of emitter slits.
    glyph={'M':['10001','11011','10101','10101','10001','10001','10001'],
           'E':['11111','10000','10000','11110','10000','10000','11111'],
           'R':['11110','10001','10001','11110','10100','10010','10001'],
           'C':['01111','10000','10000','10000','10000','10000','01111'],
           'U':['10001','10001','10001','10001','10001','10001','01110'],
           'Y':['10001','10001','01010','00100','00100','00100','00100'],
           'L':['10000','10000','10000','10000','10000','10000','11111'],
           'A':['01110','10001','10001','11111','10001','10001','10001'],
           'N':['10001','11001','11001','10101','10011','10011','10001']}
    for i,c in enumerate('MERCURY LANE'):
        if c==' ':continue
        pixels=[]
        for r,row in enumerate(glyph[c]):
            for j,t in enumerate(row):
                if t=='1':
                    pixels.append((((i*6+j-35)*.094,.805,5.068+(3-r)*.098),(.087,.055,.09)))
        k.boxes('FX | '+c,pixels,icy if i<7 else froth)
    for j in range(14):
        k.box('FX | projector',((j-6.5)*.525,.857,4.36),(.439,.165,.037),steel)
    moth(k,icy,coral,yellow,froth,tube)
    displays(k,iron,steel,brass,icy,coral,yellow,froth,tube)
    shower(k)

def moth(k,icy,coral,yellow,froth,tube):
    k.group('FX | Argent / lepidoptera')
    teal=k.mat('FX | jade foil','12bea9',emit=1.25,alpha=.59)
    blue=k.mat('FX | blue film','1f54ce',emit=1.45,alpha=.51)
    cherry=k.mat('FX | fuchsia film','eb1965',emit=1.75,alpha=.60)
    orange=k.mat('FX | amber film','ff7c1f',emit=1.9,alpha=.71)
    center=k.pivot('FX | Argent',(0,.71,6.292))
    center.driver_add('location',2).driver.expression='6.292+.073*sin(frame*.063)'
    center.driver_add('rotation_euler',1).driver.expression='.06*sin(frame*.075)'
    def child(o,parent=center):
        o.parent=parent
        o.visible_shadow=False
        return o
    def body(z,r,h,m):
        child(k.cyl('FX | chitin',(0,0,z),r,h,m,8,top=r*.51))
    body(.173,.116,.27,yellow)
    body(-.061,.111,.17,froth)
    for j in range(4):body(-.195-.082*j,.074-.012*j,.063,coral)
    for s in [-1,1]:
        def pt(p,depth=0):return (s*p[0],depth,p[1])
        def strand(nodes,r,m,par=center,depth=0):
            return child(k.line('FX | silk',[pt(p,depth) for p in nodes],r,m,n=0),par)
        strand([(.075,.23),(.18,.46),(.44,.73),(.587,.775)],.0135,icy)
        child(k.box('FX | pollen',(s*.586,0,.775),(.064,.054,.066),yellow,rot=(0,.78,0)))
        wing=child(k.pivot('FX | wing hinge'))
        wing.driver_add('rotation_euler',2).driver.expression=f'{s}*(.235+.359*sin(frame*.132)+.087*sin(frame*.264))'
        wing.driver_add('rotation_euler',1).driver.expression=f'{s}*.042*cos(frame*.132)'
        # Long swept top, scalloped eye-spotted lower wing and tails.
        edge=[(.086,.145),(.76,.738),(1.39,1.05),(2.315,1.287),(2.142,.514),(1.956,.222),(1.55,.005),(1.019,-.031),(1.445,-.207),(1.522,-.435),(1.04,-.753),(.964,-.458),(.64,-.49),(.155,-.149),(.086,.145)]
        strand(edge,.0185,icy,wing)
        facets=[[(.13,.12),(.82,.712),(1.10,.46),(.59,.131)],[(.873,.753),(1.378,1.005),(2.23,1.235),(1.719,.712),(1.143,.48)],[(2.23,1.16),(2.102,.56),(1.859,.353),(1.747,.686)],[(1.671,.644),(1.865,.251),(1.56,.063),(1.183,.17),(1.176,.421)],[(1.102,.386),(1.139,.117),(.889,-.001),(.644,.095)],[(.236,-.078),(.887,-.089),(1.374,-.233),(.924,-.402),(.649,-.407)],[(.96,-.42),(1.415,-.27),(1.452,-.432),(1.079,-.687)]]
        for j,pts in enumerate(facets):
            material=[teal,blue,cherry,teal,orange,cherry,orange][j]
            child(k.mesh('FX | gossamer',[pt(p,.018) for p in pts],[tuple(range(len(pts)))],material),wing)
            strand(pts+[pts[0]],.0095,coral if j in (1,3,5) else yellow,wing)
        for x,z,r in [(1.49,.374,.133),(.82,.351,.082),(.806,-.266,.066)]:
            strand([(x+r*cos(j*pi/6),z+r*sin(j*pi/6)) for j in range(13)],.013,froth,wing,-.022)
            child(k.box('FX | wing eye',pt((x,z),-.036),(.077,.035,.077),yellow,rot=(0,.78,0)),wing)
        strand([(.12,.008),(.73,.04),(1.36,.028),(1.92,.22)],.022,tube,wing,-.025)
        for j in range(3):
            strand([(1.2+j*.16,.76+j*.061),(1.53+j*.148,.887+j*.057),(1.93+j*.096,1.153+j*.034)],.0088,icy,wing)
        for i in range(14):
            x=.61+.129*i
            z=.577+.043*i+.153*sin(i*.226)
            child(k.box('FX | spark',pt((x,z),-.04),(.022,.014,.026),froth),wing)
        for j in range(6):
            x=2.44+.162*j
            child(k.box('FX | signal',pt((x,.038+.01*j),.08),(.085,.032,.048+.033*(j%3)),coral if j%3 else icy),center)
    k.light('FX | wing spill',(0,.94,6.15),'28edf9',85,2.6)
