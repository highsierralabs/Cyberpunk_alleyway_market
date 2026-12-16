"""Two off-camera loops, eight coachbuilt commuters. Local +X is the nose."""
from math import pi, sin, cos

from .forms import Batch


def wheels(k, m, index, axle, radius, width, accent, run, parent):
    g = Batch(k,m,'Motor %02d | wheelset'%index)
    for side in (-1,1):
        y = side*(width-.051)
        lip = side*(width+.069)
        def spindle(a,b,r,mat,n=20):
            g.rod((0,lip+side*a,0),(0,lip+side*b,0),r,mat,n)
        g.rod((0,y-.117,0),(0,y+.117,0),radius,'tire',24)
        spindle(-.021,.001,.916*radius,'tire',24)
        spindle(.001,.009,.71*radius,'silver',20)
        spindle(.009,.017,.632*radius,'iron',20)
        spindle(.018,.027,.349*radius,'steel',16)
        spindle(.028,.037,.194*radius,'silver',12)
        for j in range(6):
            a = j*pi/3
            g.rod((.092*cos(a),lip+side*.028,.092*sin(a)),
                  (.197*cos(a+.262),lip+side*.026,.197*sin(a+.262)),.027,
                  accent if j%3==0 else 'silver',5,.039)
    obj = g.done()
    obj.parent = parent
    # Contact compression bridges the 24-sided tread's 3 mm maximum chord gap.
    obj.location = (axle,0,radius-.004)
    for frame,angle in ((1,0),(run[0]+1,run[1]/radius)):
        obj.rotation_euler.y = angle
        obj.keyframe_insert(data_path='rotation_euler',index=1,frame=frame)
    k.cycles(obj,interpolation='LINEAR')
    # Rotation continues across an offscreen position reset.
    for layer in obj.animation_data.action.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                for fc in bag.fcurves:
                    for mod in fc.modifiers:
                        if mod.type == 'CYCLES':
                            mod.mode_before = mod.mode_after = 'REPEAT_OFFSET'


def capsule(x, w, lo, hi):
    """Chamfered car cross section, wound toward the rear."""
    c = min(.105,(hi-lo)*.35)
    return [(x,-w+.08,lo),(x,-w,lo+c),(x,-w,hi-c),(x,-w+.145,hi),
            (x,w-.145,hi),(x,w,hi-c),(x,w,lo+c),(x,w-.08,lo)]


def taxi_board(g,top):
    glyphs = [
        ('111','010','010','010','010'),('010','101','111','101','101'),
        ('101','101','010','101','101'),('111','010','010','010','111')]
    g.box(-.235,0,top+.099,.721,.418,.076,'iron')
    g.box(-.235,0,top+.231,.643,.353,.211,'gold')
    g.box(-.235,0,top+.348,.681,.393,.039,'iron')
    for side in (-1,1):
        for n,glyph in enumerate(glyphs):
            for r,row in enumerate(glyph):
                for c,cell in enumerate(row):
                    if cell=='1':
                        g.box(-.235-side*(4*n+c-7)*.036,side*.18,
                              top+.231+(2-r)*.033,.037,.02,.034,'pitch')


def cabin(g, paint, body, w, top, shape, belt):
    left, left_top, right_top, right = shape
    low, high = w-.073,w-.246
    # The canopy leans in along Y as well as raking in X.
    def profile(a,b):
        return [(a,-low,belt),(b,-high,top),(b,high,top),(a,low,belt)]
    g.loft([profile(left,left_top),profile(right,right_top)],'auto glass')
    g.loft([capsule(x,q,top-.099,top+delta) for x,q,delta in
            ((left_top-.095,high-.027,.025),(left_top+.269,high+.012,.095),
             (right_top-.128,high+.009,.077),(right_top+.076,high-.036,.017))],paint)
    if body=='courier':
        g.loft([[(j,-low-.007,belt+.013),(j,-high-.012,top-.02),
                 (j,high+.012,top-.02),(j,low+.007,belt+.013)]
                for j in (left_top,-.38)],paint)
    # Two parked wipers sit above the cowl, on the sloping glass.
    for lateral in (-.33,.392):
        def windscreen(u,y):
            return (right*(1-u)+right_top*u+.018,y,belt*(1-u)+top*u)
        g.rod(windscreen(.09,lateral+.178),windscreen(.185,lateral-.09),.018,'iron',5)
        g.rod(windscreen(.144,lateral+.264),windscreen(.208,lateral-.318),.016,'tire',5)
    for side in (-1,1):
        for a,b in ((left,left_top),(right,right_top)):
            g.rod((a,side*low,belt),(b,side*high,top),.057,paint,6)
        g.rod((left_top,side*high,top),(right_top,side*high,top),.038,paint,6)
        g.rod((left,side*low,belt),(right,side*low,belt),.029,'silver',6)
        g.rod((-.252,side*low,belt),(-.354,side*high,top),.081,'pitch',6)
        if body=='courier':
            g.rod((-1.595,side*(low-.063),belt+.364),(-.606,side*(low-.063),belt+.364),
                  .071,'jade',5)
        else:
            g.rod((left+.323,side*low,belt),(left_top+.225,side*high,top),.033,'iron',6)
            # Dots on the glass near the gasket are frit, with an amber permit tab.
            u = .178
            for n in range(7):
                x = left*(1-u)+left_top*u+.283+n*.061
                y = side*(low*(1-u)+high*u+.005)
                g.box(x,y,belt+u*(top-belt),.029,.012,.024,'steel')
            g.box(left+.469,side*(low-.031),belt+.147,.088,.018,.04,'brass')
        # Mirror stalks, two keyless door pulls and scuff rails.
        g.rod((right-.215,side*(low-.049),belt+.084),
              (right-.148,side*(w+.119),belt+.144),.033,'iron',6)
        g.box(right-.127,side*(w+.133),belt+.152,.206,.189,.109,paint)
        g.box(right-.232,side*(w+.133),belt+.152,.014,.154,.079,'silver')
        g.box(right-.122,side*(w+.231),belt+.157,.135,.012,.021,'orange')
        for x in (-.944,-.073):
            g.box(x,side*(w+.011),belt-.122,.191,.029,.038,'silver')
        if body=='taxi':
            for j in range(14):
                g.box(-.871+j*.13,side*(w+.009),.551+.076*(j%2),.126,.022,.072,'pitch')
        if body in ('coupe','taxi'):
            for q in range(4):
                g.box(-.806-q*.077,side*(w+.009),belt-.179,.036,.028,.133,'ink')
        g.box(-.249,side*(w+.014),.582,.017,.017,.465,'pitch')
        g.box(0,side*(w+.014),.312,1.928,.041,.079,'iron')
        g.box(0,side*(w+.041),.335,1.761,.022,.024,'silver')
    if body=='taxi':
        taxi_board(g,top)
    if body=='courier':
        for s in (-1,1):
            g.box(-.799,s*.451,top+.149,1.604,.069,.1,'iron')
        for j in range(4):
            g.box(-1.325+j*.396,0,top+.211,.102,1.193,.083,'silver')


def shell(g, body, length, width, top, paint, axles, radius):
    l, w = length*.5,width*.5
    belt = .874 if body!='courier' else 1.001
    shapes = {
        'taxi':(-1.623,-1.125,.427,1.227),
        'saloon':(-1.474,-.873,.344,1.116),
        'coupe':(-1.662,-.684,.217,1.273),
        'courier':(-2.023,-1.916,.287,1.107)
    }
    profiles = [(-l,w-.124,.297,belt-.123),(-l+.119,w-.042,.216,belt+.027),
                (-l+.374,w,.203,belt+.049),(-1.107,w,.203,belt+.041),
                (.819,w,.203,belt+.034),(l-.443,w,.211,belt-.024),
                (l-.096,w-.069,.261,belt-.113),(l,w-.122,.292,belt-.173)]
    g.loft([capsule(*p) for p in profiles],paint)
    cabin(g,paint,body,w,top,shapes[body],belt)
    # Textured rubber seals and kicked arches, each hiding the tops of the tires.
    for side in (-1,1):
        for ax in axles:
            for y,r,material in ((w+.016,radius+.057,'tire'),(w+.044,radius+.094,paint)):
                pts = [(ax+r*cos(pi*j/10),side*y,radius+r*sin(pi*j/10)) for j in range(11)]
                g.line(pts,.044,material,6)
        g.box(0,side*(w+.004),belt-.064,length-1.013,.024,.042,'ink')
        for d in (-1,1):
            g.box(d*(l-.301),side*(w-.03),.589,.217,.058,.043,'orange' if d>0 else 'signal')
    g.box(l-.023,0,.429,.129,1.529,.253,'ink')
    g.box(l+.057,0,.308,.091,1.601,.067,'iron')
    for j in range(3):
        g.box(l+.068,0,.391+j*.054,.027,.861,.017,'steel')
    g.box(l+.032,0,belt-.265,.055,1.452,.047,'headlight' if body=='coupe' else 'silver')
    for s in (-1,1):
        g.box(l-.023,s*.591,belt-.261,.158,.406,.171,'iron')
        for j in range(3):
            g.box(l+.063,s*(.469+j*.117),belt-.257,.026,.074,.078,'headlight')
        g.box(l+.078,s*.593,belt-.18,.023,.397,.029,'headlight')
        g.rod((1.24,s*.464,belt+.008),(l-.427,s*.626,belt-.025),.014,'steel',5)
        g.rod((l-.427,s*.626,belt-.027),(l-.092,s*.68,belt-.116),.014,'steel',5)
        g.box(l+.076,s*.627,.359,.023,.229,.035,'ice')
        g.box(-l+.018,s*.578,belt-.285,.103,.461,.181,'ink')
        for j in range(2):
            g.box(-l-.041,s*.579,belt-.333+j*.096,.024,.374,.047,'stoplight')
        g.box(-l+.129,s*.626,.28,.378,.205,.106,'iron')
        g.rod((-l-.091,s*.626,.267),(-l+.071,s*.626,.267),.063,'silver',8)
        g.rod((-l-.099,s*.626,.267),(-l+.076,s*.626,.267),.045,'ink',8)
    g.box(-l-.017,0,belt-.239,.032,1.224,.046,'stoplight')
    g.box(-l-.026,0,.423,.043,.4,.129,'bone')
    for j in range(6):
        g.box(-l-.057,-.144+j*.056,.424,.02,.023,.087 if j%3 else .065,'iron')
    if body=='coupe':
        for s in (-1,1):
            g.box(-l+.205,s*.479,belt+.129,.126,.054,.21,'iron')
        g.box(-l+.089,0,belt+.251,.288,1.82,.058,paint)


def commuters(k,m,block):
    k.group('City | Crosstown')
    m['tire'] = k.mat('City | Sidewall rubber','080a0f',.518,.045)
    m['auto glass'] = k.mat('City | Polarized glass','122137',.118,.605)
    m['headlight'] = k.mat('City | Low beam','c1ebff',.24,.03,5.15)
    m['stoplight'] = k.mat('City | Tail lamp','ff1a37',.31,.08,6.31)
    models = {
        'taxi':(4.424,1.822,1.496,(-1.385,1.359),.327),
        'coupe':(4.264,1.868,1.274,(-1.32,1.368),.321),
        'saloon':(4.675,1.894,1.418,(-1.477,1.447),.332),
        'courier':(4.612,1.924,1.834,(-1.442,1.461),.348)
    }
    roster = (
        ((7,'saloon','326b8b'),(96,'taxi','ff8d27'),(154,'coupe','af224f'),(228,'courier','c4cdcf')),
        ((21,'coupe','7a3d9d'),(82,'saloon','c4c6be'),(145,'courier','187c7e'),(209,'taxi','ed622b')))
    for lane, entries in enumerate(roster):
        y = block['clearance']['street_lanes_y'][lane]
        direction = 1 if lane else -1
        frames, distance = (246 if lane else 288),90
        for j,(crossing,style,tint) in enumerate(entries):
            index = j+1+lane*4
            length, width, top, axles, radius = models[style]
            title = 'Motor %02d | '%index+style
            paint = 'clear coat '+tint
            m[paint] = k.mat('City | '+paint,tint,.183,.438)
            bsdf = next(n for n in m[paint].node_tree.nodes if n.type=='BSDF_PRINCIPLED')
            bsdf.inputs['Coat Weight'].default_value = .56
            bsdf.inputs['Coat Roughness'].default_value = .118
            parent = k.pivot('City | '+title,(0,y,-.117),(0,0,pi if direction<0 else 0))
            g = Batch(k,m,title+' | coachwork')
            shell(g,style,length,width,top,paint,axles,radius)
            g.done().parent = parent
            for axle in axles:
                wheels(k,m,index,axle,radius,width/2,'brass',(frames,distance),parent)
            # Narrow down-aimed pools skim the road ahead of the bumper.
            lamp = g.light(title+' | dipped beam',(length/2+.183,0,.633),'b1e7ff',117,1.081,
                           (length/2+2.607,0,.011))
            lamp.parent = parent
            lamp.data.shape = 'RECTANGLE'
            lamp.data.size = 1.287
            lamp.data.size_y = .195
            lamp.data.spread = 1.529
            tail = g.light(title+' | tail',(-length/2-.169,0,.564),'ff1231',23,.565)
            tail.parent = parent
            for hand in (-1,1):
                parent.location.x = (-3.35 if lane else -1.75)+hand*direction*distance*.5
                parent.keyframe_insert(data_path='location',index=0,frame=crossing+hand*frames//2)
            k.cycles(parent,interpolation='LINEAR')
