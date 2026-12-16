"""Broken reflections, drainage, traffic signals and the striped crossing."""
from math import pi
from random import Random

from .forms import Batch
from .frontage import kerbside


def wet(k, m, name, color, asphalt=False):
    mat = k.mat('City | '+name,color,.24,.21 if asphalt else .27,pixel=.038)
    m[name] = mat
    tree = mat.node_tree
    p = next(node for node in tree.nodes if node.type == 'BSDF_PRINCIPLED')
    world = next(node for node in tree.nodes if node.type == 'NEW_GEOMETRY')
    def create(kind, x, y):
        node = tree.nodes.new('ShaderNode'+kind)
        node.location = x,y
        return node
    link = tree.links.new
    # A continuous pool can spill across slabs with different tints.
    macro = create('TexNoise',-894,-366)
    macro.inputs['Scale'].default_value = 1.32 if asphalt else 1.85
    macro.inputs['Detail'].default_value = 4.2
    macro.inputs['Roughness'].default_value = .56
    link(world.outputs['Position'],macro.inputs[0])
    edge = create('ValToRGB',-638,-368)
    for stop,g in zip(edge.color_ramp.elements,(.078,.354)):
        stop.position = .384 if g<.1 else .575
        stop.color = (g,g,g,1)
    link(macro.outputs[0],edge.inputs[0])
    link(edge.outputs[0],p.inputs['Roughness'])
    ripples = create('VectorMath',-1130,-754)
    ripples.operation = 'MULTIPLY'
    ripples.inputs[1].default_value = (.79,1.74,1.)
    link(world.outputs['Position'],ripples.inputs[0])
    fine = create('TexNoise',-874,-734)
    fine.inputs['Scale'].default_value = 11 if asphalt else 7.4
    fine.inputs['Detail'].default_value = 2.0
    link(ripples.outputs[0],fine.inputs[0])
    bump = create('Bump',-340,-482)
    bump.inputs['Strength'].default_value = .28
    bump.inputs['Distance'].default_value = .012 if asphalt else .007
    link(fine.outputs[0],bump.inputs['Height'])
    link(bump.outputs[0],p.inputs['Normal'])


def paving(k, m, block):
    rng = Random(34731)
    k.group('City | Granite and water')
    for i,color in enumerate(('2a374b','2e3e53','2e3a51','34425a')):
        wet(k,m,'basalt'+str(i),color)
    wet(k,m,'tar','1a2435',True)
    m['paint'] = k.mat('City | Thermoplastic','b6c3b9',.31,.15,pixel=.05)
    m['road gold'] = k.mat('City | Highway amber','e89942',.34,.1,pixel=.064)
    g = Batch(k,m,'Slate walk')
    last = block['club_y']
    g.box(0,last*.5,-.185,13.5,last,.31,'pitch')
    for row in range(last*2):
        y = .25+row*.5
        x = -6.5
        while x < 6.49:
            w = min(6.5-x, rng.choice((.53,.72,1.12,1.15)) if x == -6.5
                    else rng.choice((1.13,1.22,1.22,1.38)))
            if 6.5-x-w < .25:
                w = 6.5-x
            g.box(x+w/2,y,-.029-rng.random()*.002,w-.009,.492,.058,
                  rng.choice(('basalt0','basalt1','basalt2','basalt2','basalt3')))
            x += w
    g.done()
    g = Batch(k,m,'Water tables and utility access')
    for sign in (-1,1):
        x = sign*2.18
        for row in range(last):
            y = .5+row
            g.box(x,y,.001,.168,.994,.004,'iron')
            for s in (-1,1):
                g.box(x+.091*s,y,.003,.019,.988,.006,'steel')
            if row%4 == (0 if sign>0 else 2):
                for j in range(18):
                    g.box(x,y-.463+j*.054,.005,.152,.022,.007,'steel')
                for t in (-.46,.46):
                    g.box(x,y+t,.009,.19,.024,.012,'silver')
            else:
                for j in (-1,0,1):
                    g.box(x+j*.052,y,.006,.026,.975,.006,'blue')
            if row%3 == (1 if sign>0 else 0):
                g.box(x,y,.017,.165,.255,.022,'steel')
                for offset in (-.055,.055):
                    g.box(x,y+offset,.03,.105,.023,.008,'gold' if sign<0 else 'aqua')
        for y in (2.3,12,28,37,46,55.2,61):
            x = sign*rng.uniform(.68,1.28)
            g.rod((x,y,-.04),(x,y,.004),.367,'iron',16)
            g.rod((x,y,-.02),(x,y,.006),.333,'steel',16)
            g.rod((x,y,-.015),(x,y,.009),.312,'blue',16)
            for i in range(-4,5):
                g.box(x+.059*i,y,.011,.026,.504-.013*i*i,.006,'iron')
            g.box(x,y,.014,.31,.141,.009,'steel')
            for i in (-.063,0,.063):
                g.box(x+i,y,.02,.025,.075,.008,'iron')
    # Repaired curb stones alternate with dark gaps for gutters.
    for s in (-1,1):
        for i in range(42):
            x = s*(2.55+i*.92)
            g.box(x,.019,-.065,.912,.316,.143,rng.choice(('steel','wall0','wall3')))
            if i<8:
                g.box(x,-.142,-.041,.64,.014,.071,'road gold' if i%2 else 'pitch')
            if i%5==2:
                g.box(x,-.353,-.111,.72,.33,.012,'pitch')
                for n in range(-6,7):
                    g.box(x+n*.052,-.35,-.101,.028,.286,.013,'iron')
    g.loft([[(-2.1,y,-.22),(2.1,y,-.22),(2.1,y,h),(-2.1,y,h)]
            for y,h in ((-.95,-.115),(.001,0))],'basalt2')
    g.done()
    lanes = block['clearance']['street_lanes_y']
    g = Batch(k,m,'Mains crossing')
    g.box(0,-6.2,-.267,110,12.4,.3,'tar')
    g.box(0,-16.38,-.18,110,8,.36,'basalt0')
    for i in range(-57,58):
        g.box(i*.92,-12.386,-.066,.914,.24,.15,'wall1')
    for i in range(-30,31):
        x = i*1.66
        for y in (-1.4,-10.8):
            g.box(x,y,-.114,1.62,.084,.006,'paint')
        if abs(x)>3.05:
            for y in (-5.93,-6.15):
                g.box(x,y,-.113,1.62,.075,.008,'road gold')
    # Scuffed walk bars and hold lines. Gaps break up long speculars.
    for i in range(13):
        y = -10.32+.706*i
        start = -1.93
        while start < 1.83:
            w = min(rng.uniform(.55,1.96),1.93-start)
            g.box(start+w/2,y,-.114,w-.018,.32+rng.uniform(-.015,.015),.006,'paint')
            start += w
        for j in range(7):
            g.box(rng.uniform(-1.7,1.7),y+rng.uniform(-.154,.154),-.11,
                  rng.uniform(.034,.33),rng.uniform(.012,.056),.004,'tar')
    for s, cy in zip((-1,1),reversed(lanes)):
        g.box(s*2.68,cy,-.111,.186,3.49,.008,'paint')
        for i in (7.5,23,38.5):
            x = i*s
            # The arrow is printed on the road, including its two diagonal edges.
            for a in (-1,1):
                g.add([(x+s*u,cy+a*v,-.11) for u,v in ((-1.12,0),(-.285,.538),
                       (-.285,.346),(-.69,.093),(1.08,.093),(1.08,0))],
                      [(0,1,2,3,4,5) if s*a<0 else (5,4,3,2,1,0)],'paint')
    g.done()


def signals(k, m):
    k.group('City | Signal boxes')
    kerbside(k,m,Batch)
    for s in (-1,1):
        x = s*4.48
        g = Batch(k,m,'Crossing '+('east' if s>0 else 'west'),(x,.208,0))
        g.box(0,0,.113,.46,.437,.226,'iron')
        g.rod((0,0,.115),(0,0,.72),.151,'steel',10,.114)
        g.rod((0,0,.69),(0,0,4.39),.065,'steel',10)
        for z in (.72,.91,1.2,2.68,3.33,4.28):
            g.rod((0,0,z),(0,0,z+.062),.084,'brass',10)
        for z in (.32,.53):
            g.rod((0,0,z),(0,0,z+.071),.152,'caution',10)
        g.box(0,-.124,1.17,.22,.133,.36,'blue')
        g.face(0,-.216,1.19,.056,.042,'gold')
        g.box(0,-.152,2.29,.622,.241,.715,'caution')
        g.box(0,-.282,2.29,.558,.054,.655,'pitch')
        g.box(0,-.418,2.631,.648,.461,.057,'iron')
        # A stop hand drawn as individual LED cells.
        for i,row in enumerate(('0010000','1010100','1010101','1010101','1111101','1111111','0111110','0011100')):
            for j,lit in enumerate(row):
                if lit == '1':
                    g.box((j-3)*.053,-.315,2.494-i*.056,.044,.012,.045,'signal')
        g.box(0,-.139,3.653,.515,.284,1.33,'iron')
        g.box(0,-.30,3.653,.46,.067,1.27,'steel')
        for i in range(3):
            z = 4.065-i*.415
            g.face(0,-.375,z,.187,.06,'pitch')
            g.face(0,-.396,z,.148,.023,'signal' if not i else 'ink',24)
            g.box(0,-.475,z+.183,.439,.335,.033,'iron')
        g.light('Crossing red',(0,-.525,3.96),'ff1b36',26,.245)
        g.light('Walk indicator',(0,-.469,2.228),'ff263a',12,.22)
        g.done()
    for s in (-1,1):
        g = Batch(k,m,'Sodium arm',(s*6.15,.34,0))
        g.rod((0,0,0),(0,0,5.79),.113,'steel',10,.064)
        g.line([(0,0,5.69),(0,-.92,6.32),(0,-2.7,6.39)],.065,'steel')
        g.box(0,-2.7,6.363,.504,1.17,.165,'iron')
        g.box(0,-2.7,6.26,.419,1.05,.052,'milk' if s<0 else 'ice')
        g.light('Street lamp',(0,-2.7,6.175),'ffad60' if s<0 else '67dfff',385,2.2,(0,-3,.08))
        g.done()
