"""Tenant-scale detail close to the lane, stepped tower silhouettes above it."""
from math import pi, sin, cos
from random import Random

from .forms import Batch
from .frontage import platform, stock


def fan(g, x, y, z, scale=1):
    """Condenser with a separate grille, blade wheel, inspection hatch and feet."""
    def box(a,b,c,w,d,h,m):
        g.box(x+a*scale,y+b*scale,z+c*scale,w*scale,d*scale,h*scale,m)
    def face(a,b,c,r,d,m):
        g.face(x+a*scale,y+b*scale,z+c*scale,r*scale,d*scale,m)
    box(0,-.257,0,1.22,.498,.785,'bone')
    box(0,-.52,0,1.15,.052,.717,'steel')
    box(.395,-.561,0,.312,.049,.706,'wall0')
    for h in (-.262,-.2,-.138,-.076,-.014,.048,.11,.172):
        box(.397,-.596,h,.239,.052,.024,'ink')
    box(.392,-.593,.26,.205,.031,.048,'caution')
    face(-.169,-.559,0,.34,.04,'ink')
    face(-.169,-.579,0,.29,.033,'pitch')
    for i in range(5):
        a = i*2*pi/5
        pts = [(-.17+r*cos(a+b),r*sin(a+b)) for b,r in ((0,.055),(.14,.263),(.58,.27),(.89,.168),(.9,.06))]
        g.prism([(x+u*scale,z+v*scale) for u,v in pts],y-.59*scale,y-.58*scale,'steel')
    for i in range(-3,4):
        box(-.169+i*.075,-.611,0,.016,.019,.61-i*i*.024,'iron')
        box(-.169,-.612,i*.075,.61-i*i*.024,.019,.016,'iron')
    face(-.169,-.642,0,.074,.056,'silver')
    for i in (-1,1):
        box(.431*i,-.27,-.448,.069,.615,.07,'iron')
        box(.431*i,0,-.516,.082,.132,.322,'steel')
        g.rod((x+.431*i*scale,y-.45*scale,z-.459*scale),
              (x+.431*i*scale,y-.047*scale,z-.665*scale),.034*scale,'steel',5)


def service(g, x, y, base, roof, count, tint):
    for i in range(count):
        offset = i*.175
        r = (.089,.045,.028)[i]
        q = x+offset
        start = base+i*.2
        h = roof-i*.14
        g.line([(q,y+.02,start),(q,y-.193,start),(q,y-.286,start+.125),
                (q,y-.286,h-.317),(q,y-.217,h-.142),(q,y+.02,h)],r,tint if i==0 else 'steel',8)
        for j in range(int((h-start)/2.8)):
            z = start+.57+j*2.8
            g.rod((q,y-.286,z),(q,y-.286,z+.118),r*1.27,'iron',8)
            if i==0:
                g.box(q,y-.117,z+.06,.096,.246,.109,'silver')
    g.box(x+.304,y-.195,base+.89,.441,.316,.687,'steel')
    g.box(x+.304,y-.366,base+.89,.38,.05,.604,'blue')
    for j in range(4):
        g.box(x+.3,y-.409,base+.713+j*.067,.266,.06,.028,'pitch')
    g.box(x+.32,y-.404,base+1.089,.148,.067,.048,'gold')


def landing(g, mid, y, z, w, depth, i, opening=0):
    near = y-depth
    if opening:
        # Open well above each flight, with a catwalk against the wall.
        width = (w-opening)/2
        for side in (-1,1):
            g.box(mid+side*(w-width)/2,y-depth*.5,z,width,depth,.144,'iron')
        g.box(mid,y-.185,z,opening,.37,.144,'iron')
        g.box(mid,near+.085,z,opening,.17,.144,'iron')
    else:
        g.box(mid,y-depth*.5,z,w,depth,.144,'iron')
    g.box(mid,near,z,w,.126,.194,'steel')
    g.box(mid,near-.066,z+.043,w,.018,.029,'brass' if i%2 else 'silver')
    for a in (-1,1):
        x = mid+a*(w/2-.041)
        g.rod((x,y-.09,max(z-.862,4.49)),(x,near+.144,z-.059),.055,'steel',6)
        g.box(x,y-depth/2,z+.916,.062,depth,.068,'steel')
        for j in range(4):
            g.box(x,y-depth/5*(j+1),z+.472,.026,.023,.89,'iron')
    for k in range(int(w/.19)+1):
        x = mid-w/2+k*w/int(w/.19)
        g.box(x,near,z+.479,.049 if k%5==0 else .023,.044,.922,'iron')
    for h in (.237,.921):
        g.box(mid,near,z+h,w+.09,.061,.045,'steel')
    if i%3==1:
        for t,kind in enumerate(('wall1','rust','sea')):
            g.box(mid-.564+t*.455,near-.045,z+.508,.416,.078,.696,kind)
    if i%4==0:
        g.box(mid,near+.1,z-.108,w*.54,.095,.049,'dim')


def fire_escape(g, side, levels, width, y, mid=0):
    d = 1.49
    w = width-.93
    for idx in range(levels):
        z = 4.91+idx*3.26
        run = min(3.96,w-1.65)
        landing(g,mid,y,z,w,d,idx,run if idx else 0)
        if idx+1 == levels:
            break
        delta = side*(-1 if idx%2 else 1)
        x0 = -run/2*delta
        for j in range(1,18):
            x = mid+x0+delta*j*run/18
            h = z+3.26*j/18
            g.box(x,y-.85,h,run/18+.016,.829,.06,'steel')
            if j%2==0:
                g.box(x,y-1.248,h+.442,.04,.04,.898,'iron')
        for off in (.412,1.245):
            for dz in (-.11,.905):
                g.rod((mid+x0,y-off,z+dz),(mid-x0,y-off,z+3.26+dz),.037 if dz>0 else .065,'iron',6)


def window(g, x, y, z, w, h, pane, rng, detail):
    g.box(x,y-.039,z,w+.217,.106,h+.212,'blue')
    g.box(x,y-.104,z,w+.078,.057,h+.076,'pitch')
    g.box(x,y-.144,z,w,.047,h,pane)
    g.box(x,y-.206,z-h/2-.074,w+.314,.393,.104,'steel')
    g.box(x,y-.19,z-.018,.047,.07,h+.052,'iron')
    if not detail:
        return
    g.box(x,y-.177,z+.219*h,w+.062,.052,.054,'iron')
    roll = rng.random()
    if roll < .25:
        for j in range(rng.randrange(3,10)):
            g.box(x,y-.224,z+h/2-j*.092,w,.085,.047,'steel')
    elif roll < .58:
        t = rng.choice((-1,1))
        g.box(x+w*.351*t,y-.205,z,w*.269,.033,h,'blue')
        for j in range(3):
            g.box(x+(w*.237+j*.086)*t,y-.233,z,.045,.026,h,'wall1')
    elif roll < .79:
        g.box(x,y-.358,z+h/2+.081,w+.28,.731,.094,'iron')
        for t in (-1,1):
            g.rod((x+t*w*.472,y-.08,z+h/2+.412),
                  (x+t*w*.472,y-.656,z+h/2+.076),.031,'steel',5)


def floors(g, rng, w, base, count, i, street=False, setback=0):
    style = i%5
    step = 3.26
    wall = 'wall'+str((2*i+i//3)%6)
    for j in range(count):
        start = base+j*step
        y = setback
        # Recesses, pilasters and smoke-black lintels break the long cornices.
        if style in (1,2,4) or j%2==0:
            g.box(0,y-.105,start+.045,w-.097,.314,.174,'blue')
        if style in (0,3) and j%2==0:
            g.box(0,y-.074,start+2.69,w-.093,.176,.178,'iron')
        if style == 1 or (style==2 and j%4==1):
            g.box(0,y-.139,start+1.503,w-.46,.203,1.866,'ink')
            y -= .159
        num = max(2,round(w/(1.947 if style in (1,4) else 2.493)))
        span = (w-1.23)/num
        for col in range(num):
            x = (col-(num-1)*.5)*span
            lit = rng.random() < (.255 if street else .329)
            pane = ('glow'+str(rng.choice((0,0,1,1,2,3,4,4,5)))) if lit else 'shut'+str(rng.randrange(4))
            ww = span*(.88 if style in (1,4) else .667)
            h = (1.43,1.481,1.826,1.72,1.226)[style]
            window(g,x,y,start+1.564,ww,h,pane,rng,j<4 and not setback)
            if j < 4 and setback==0 and (i+col*9+j*11)%7==2:
                fan(g,x,y-.069,start+.411,.744 if street else .82)
        if not street and setback==0 and j<5 and style not in (0,4) and (i+j)%3!=1:
            landing(g,(-1 if j%2 else 1)*w*.127,y-.238,start+.225,w*.535,1.05,i+j)
        if j==0 and not setback:
            g.label('%02d'%(i+11),-w*.5+.487,y-.355,start+2.875,.431,'bone',1.16)
    end = base+count*step
    g.box(0,setback-.177,end-.073,w+.033,.463,.219,'steel')
    g.box(0,setback-.171,end+.119,w-.14,.411,.204,wall)
    if setback==0:
        for side in (-1,1):
            g.box(side*(w*.5-.19),-.164,(base+end)*.5,.216,.388,end-base,'steel' if side>0 else wall)
        service(g,-w*.5+.523,-.161,base+.148,end-.136,2+i%2,('brass','rust','steel')[i%3])
        if not street and style in (0,4):
            inset = 2.908 if i==0 else 0
            fire_escape(g,1 if i%2 else -1,min(count,4),w-inset,-.3,inset/2)
    return end


def ground_floor(g, rng, w, i, street):
    # The backs of the seven stalls are at least 11 cm clear of the wall.
    if not street:
        g.box(0,-.03,2.067,w-.288,.083,4.064,'wall'+str(i%6))
        for j in range(12):
            g.box(0,-.081,.31+j*.308,w-.355,.034,.029,'blue')
        for x in (-1,1):
            g.box(x*(w*.5-.187),-.044,2.277,.216,.122,4.53,'iron')
        return
    g.box(0,-.06,2.202,w-.071,.146,4.503,'wall'+str(i%6))
    for side in (-1,1):
        g.box((w/2-.28)*side,-.243,2.133,.492,.422,4.23,'steel')
    if i==2:
        platform(g,w)
        return
    if i%3==1:
        g.box(0,-.228,1.739,w-1.13,.161,3.41,'iron')
        for j in range(19):
            g.box(0,-.324,.109+j*.166,w-1.392,.086,.135,'wall1')
        g.box(0,-.428,3.455,w-1.279,.807,.328,'blue')
        g.box(0,-.584,3.281,w*.4,.123,.057,'ice')
        service(g,w/2-.703,-.223,.221,4.125,2,'brass')
        return
    accent = ('jade','gold','pink','ice','orange')[i%5]
    panel = 'glow3' if i%2 else 'glow0'
    opening = w-1.33
    g.box(0,-.216,1.635,opening,.216,3.224,'iron')
    for j in range(5):
        x = opening*(j-2)/5
        g.box(x,-.351,1.677,opening/5-.082,.091,2.408,panel if j!=1 else 'glass')
        g.box(x,-.412,.596,opening/5-.045,.084,.33,'blue')
        g.box(x,-.412,2.337,opening/5-.047,.063,.089,'iron')
        if j!=1:
            for tier in range(3):
                h = .88+tier*.44
                g.box(x,-.453,h,opening/5-.081,.184,.056,'iron')
                for u in range(5):
                    stock(g,i,x+(u-2)*.166,tier,u,h,rng)
        else:
            g.box(x+.29,-.47,1.285,.045,.138,.723,'silver')
    g.box(0,-.517,3.444,w-.721,.94,.694,'iron')
    for j in (-1,1):
        g.box(0,-1.011,3.447+j*.269,w-.667,.069,.05,accent)
        g.box(0,-.635+j*.186,3.072,w-.843,.081,.042,'milk')
    for sign in (-1,1):
        for idx in range(3):
            x = sign*(w*.5-.62-idx*.179)
            g.rod((x,-1.029,3.291),(x+.16,-1.029,3.606),.043,accent,5)
    if i in (3,15,17,20,21,23):
        g.label({3:'SODA   7',15:'PARCEL',17:'LUNA',20:'ICE',21:'STEREO',23:'MART'}[i],
                0,-1.03,3.454,.411,'milk',1.21)
    if abs(g.origin.x)<24:
        g.light('Corner store',(0,-1.047,2.835),'ff9855' if i%2==0 else '38eae0',
                116,3.0,(0,-2.52,.31))


def roof(g, rng, w, h, index, setback):
    x = rng.uniform(-w*.23,w*.23)
    g.box(x,setback+1.992,h+.692,w*.569,3.223,1.533,'blue')
    for i in range(3):
        g.box(x,setback+.341,h+.417+i*.25,w*.52,.172,.086,'iron')
    g.rod((x,setback+1,h),(x,setback+1,h+5.79),.072,'steel',6,.043)
    for i in range(4):
        g.box(x,setback+1,h+3.513+i*.44,2.032-i*.278,.054,.04,'iron')
    g.rod((x,setback+1,h+5.76),(x,setback+1,h+5.933),.073,'signal',8)
    if index%3:
        x = -w*.3
        g.rod((x,setback+3,h),(x,setback+3,h+2.719),1.19,'steel',12)
        for i in range(3):
            g.rod((x,setback+3,h+.18+i*1.171),(x,setback+3,h+.317+i*1.171),1.24,'iron',12)
        g.rod((x,setback+3,h+2.714),(x,setback+3,h+3.297),1.257,'blue',12,.27)


def towers(k, m, block):
    rng = Random(83879)
    wall, end = block['wall_x'],block['club_y']
    for sign in (-1,1):
        k.group('City | '+('West' if sign<0 else 'East')+' tenements')
        bays = [b for b in block['bays'] if b['side']==sign]
        edges = [0]+[(a['y']+b['y'])/2 for a,b in zip(bays,bays[1:])]+[end]
        for n, (lo,hi) in enumerate(zip(edges,edges[1:])):
            i = n+(0 if sign<0 else 7)
            w = hi-lo
            levels = (6,5,7,4,5,7,5,4,7,6,7,5,6,5)[i]
            g = Batch(k,m,bays[n]['id']+' | shell',(wall*sign,(hi+lo)/2,0),-pi/2*sign)
            h = 4.65+levels*3.26
            g.box(0,4.711,h/2,w,9.422,h,'wall'+str((2*i+i//3)%6))
            ground_floor(g,rng,w,i,False)
            g.box(0,-.176,4.536,w-.028,.773,.19,'iron')
            g.box(0,-.554,4.584,w-.019,.058,.058,'steel')
            if i%3 != 2:
                g.box(0,-.489,4.413,w*.53,.106,.058,('aqua','copper','dim','rose')[i%4])
            floors(g,rng,w,4.65,levels,i)
            if i in (0,2,5,7,10,13):
                access_light(g,1.623 if i%2==0 else -1.344,-.929,7.721,i in (2,7,10))
            setback = 1.7 if i%2 else 2.35
            if i%3!=0:
                count = 2+i%4
                g.box(0,5.648,h+1.63*count,w-.172,2*(5.648-setback),count*3.26,'wall1')
                h = floors(g,rng,w-.172,h,count,i,True,setback)
            else:
                setback = 0
            roof(g,rng,w,h,i,setback)
            g.done()
            # Fixtures in the narrow service alleys flank the stalls.
            if n:
                utility = Batch(k,m,bays[n]['id']+' | riser',(sign*wall,lo,0),-pi/2*sign)
                service(utility,-.378,-.029,.089,4.465,3,('rust','brass','steel')[i%3])
                utility.box(.327,-.197,2.279,.336,.373,.602,'steel')
                utility.box(.327,-.395,2.279,.262,.064,.507,'blue')
                utility.label('%02d'%(32+i),.327,-.44,2.286,.181,'bone')
                utility.done()
            if n==0:
                # Additional closed fire door at each end of the market mouth.
                g = Batch(k,m,'Exit stair '+str(i),(sign*wall,1.779,0),-pi/2*sign)
                g.box(0,-.097,1.633,2.303,.155,3.227,'iron')
                g.box(0,-.213,1.52,1.988,.122,2.975,'wall1')
                for hand in (-1,1):
                    g.box(hand*.48,-.293,1.936,.652,.06,.68,'glass')
                    g.box(hand*.47,-.413,1.234,.839,.112,.064,'silver')
                    for t in range(4):
                        g.box(hand*.459,-.302,.36+t*.106,.683,.087,.048,'iron')
                g.box(0,-.349,3.191,2.515,.828,.168,'steel')
                g.box(0,-.482,3.081,1.117,.228,.054,'ice')
                g.label('S T A I R    0'+str(1+i),0,-.302,2.733,.177,'bone')
                service(g,-1.582,0,.08,4.413,2,'brass')
                fan(g,.615,-.144,3.88,.877)
                g.light('Stair',(0,-.69,2.974),'5aceff',51,1.15,(0,-.628,.639))
                g.done()


def access_light(g,x,y,z,cool):
    """Hooded maintenance light, aimed at the service steelwork under it."""
    g.box(x,y,z,.677,.354,.116,'iron')
    g.box(x,y,z-.079,.523,.259,.049,'ice' if cool else 'gold')
    g.box(x,y*.5,z+.039,.153,abs(y)+.145,.092,'steel')
    g.light('Access light',(x,y-.023,z-.136),'6ebfea' if cool else 'ff9e50',
            47 if cool else 39,.794,(x+.23,y+.377,z-2.687))


def corner_details(g, side):
    # Two neighbouring blocks use their street-facing setbacks very differently.
    if side<0:
        landing(g,1.287,-.205,8.182,5.51,1.267,3)
        access_light(g,2.92,-1.159,8.019,False)
        g.box(.834,-.71,8.558,1.503,.827,.576,'iron')
        g.box(.834,-.692,8.854,1.617,.927,.096,'steel')
        for i in range(6):
            g.box(.286+i*.211,-1.148,8.568,.139,.052,.369,'blue')
        # Directional aerial, surface cable and ceramic mounting foot.
        g.rod((3.609,-1.112,8.244),(3.609,-1.112,10.446),.037,'silver')
        g.rod((3.609,-1.112,9.434),(3.609,-1.112,9.683),.103,'bone')
        g.rod((3.461,-.878,9.561),(3.676,-1.147,9.776),.439,'iron',12,.51)
        g.rod((3.676,-1.147,9.776),(3.726,-1.206,9.823),.511,'steel',12,.477)
        g.rod((3.726,-1.206,9.823),(3.947,-1.489,10.089),.031,'silver')
        g.rod((3.947,-1.489,10.089),(4.017,-1.552,10.162),.071,'pitch')
        g.line([(3.609,-1.112,9.531),(3.379,-1.117,9.127),(3.592,-1.114,8.491),
                (3.631,-.626,8.366),(3.661,-.073,8.451)],.021,'iron')
    else:
        g.box(-1.069,-.837,4.702,5.812,1.546,.175,'steel')
        g.box(-1.069,-1.616,4.702,5.819,.102,.125,'iron')
        for j in range(3):
            x = -3.06+j*1.689
            fan(g,x,-.608,5.312,1.18)
            g.box(x,-1.681,4.702,.688,.035,.052,'caution')
            g.line([(x+.682,-.896,5.18),(x+.794,-.886,5.017),(x+.794,-.882,4.786),
                    (x+.794,-.42,4.663),(x+.801,-.145,4.386)],.038,'brass')
        for a in (-3.714,-1.205,1.505):
            g.rod((a,-.227,3.964),(a,-1.458,4.619),.069,'iron',6)
        access_light(g,-2.629,-1.137,4.531,True)
        for j in range(2):
            x = -3.856+j*.174
            g.line([(x,-.347,5.963),(x,-.392,7.116),(x+.337,-.396,7.463),
                    (x+.337,-.396,10.793),(x-.174,-.381,11.205),(x-.174,-.369,13.437),
                    (x-.174,-.014,13.668)],.051,('rust','steel')[j])
            for z in (8.171,10.208):
                g.box(x+.337,-.36,z,.154,.203,.094,'iron')


def cross_street(k, m, block):
    k.group('City | Tram district')
    rng = Random(821)
    wall = block['wall_x']
    for s in (-1,1):
        for j in range(5):
            width = 9.422
            x = s*(wall+width*(j+.5))
            i = (2 if s<0 else 3) if not j else 10+j*2+(1 if s>0 else 0)
            g = Batch(k,m,'Exchange '+str(i),(x,0,0))
            count = (6 if s<0 else 4) if j==0 else rng.randint(4,9)
            h = 4.65+3.26*count
            if j:
                g.box(0,5.49,h/2,width,10.98,h,'wall'+str(i%6))
            ground_floor(g,rng,width,i,True)
            floors(g,rng,width,4.65,count,i,True)
            if not j:
                corner_details(g,s)
            if j:
                roof(g,rng,width,h,i,0)
            g.done()
    for j in range(-5,6):
        w = 9.705
        g = Batch(k,m,'South bank '+str(j+6),(j*w,-15.19,0),pi)
        count = rng.randint(4,8)
        h = 4.65+count*3.26
        g.box(0,5.28,h/2,w,10.56,h,'wall'+str((j+5)%6))
        ground_floor(g,rng,w,j+21,True)
        floors(g,rng,w,4.65,count,j+21,True)
        roof(g,rng,w,h,j+21,0)
        g.done()
