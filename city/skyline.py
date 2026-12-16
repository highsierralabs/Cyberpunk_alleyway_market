"""Suspended power, blade signs and a distant cap of service towers."""
from math import cos, sin, pi
from random import Random

from .forms import Batch


def power(k, m, block):
    k.group('City | Power and data')
    g = Batch(k,m,'Messenger wires')
    rng = Random(4461)
    for i,y in enumerate((5.03,16.03,26.59,39.78,49.26,60.87)):
        h = 15.35+(i%3)*1.26
        for sign in (-1,1):
            x = sign*5.585
            g.box(x,y,h,.182,1.949,.18,'steel')
            for delta in (-.815,.815):
                g.rod((x,y+delta,h),(sign*6.471,y+delta,h-1.375),.093,'iron')
                g.rod((x,y+delta,h),(sign*6.471,y+delta,h),.079,'iron')
            for a in range(4):
                off = -.679+a*.459
                for j in range(3):
                    g.rod((x,y+off,h+.071+j*.097),(x,y+off,h+.166+j*.097),
                          .107,'bone' if j%2==0 else 'steel',8,.057)
        for a in range(4):
            drop = rng.uniform(.798,2.241)
            points = []
            for t in range(18):
                u=t/17
                points.append((-5.585+11.17*u,y-.679+a*.459+.381*sin(u*pi),
                              h+.365-4*drop*u*(1-u)))
            g.line(points,.025 if a else .043,'iron',5)
            if a==0:
                for t in (1,3,4,13,15,16):
                    g.box(*points[t],.186,.127,.178,'steel')
    # Along-wall trunking stops short of the club and entrance projection.
    for s in (-1,1):
        for row in range(3):
            start = 4.97
            for span in (6.03,8,8.5,9,9,8.5,8):
                z = 5.632+row*.172+(s+1)*.39
                x = s*(4.391+row*.067)
                sag = rng.uniform(.31,.796)
                g.line([(x,start+span*t/12,z-4*sag*t*(12-t)/144) for t in range(13)],
                       (.041,.024,.021)[row],('iron','iron','rust')[row],5)
                if row==0:
                    g.box(5.4*s,start,z+.19,2.229,.091,.093,'steel')
                    g.rod((6.421*s,start,z+1.215),(4.494*s,start,z+.18),.049,'steel',5)
                    g.box(4.483*s,start,z+.19,.359,.145,.673,'iron')
                    for q in range(3):
                        g.box(4.478*s,start,z+.053+q*.127,.375,.175,.036,'brass')
                start += span
    g.done()


def tube(g, points, color, rad=.034, y=-.198):
    g.line([(a,y,b) for a,b in points],rad,color,8)


def ring(g, x, z, r, color, rad=.03, a0=0, a1=2*pi):
    tube(g, [(x+r*cos(a0+(a1-a0)*i/28),z+r*sin(a0+(a1-a0)*i/28))
             for i in range(29)],color,rad)


def blades(k, m, block):
    k.group('City | Blade signs')
    # Intentionally sparse, with one recognizable silhouette per district.
    spec = [
        (-1,1.83,7.14,'inn',1.341,3.96,'pink','ff276b'),
        (1,3.427,7.201,'power',1.267,3.633,'jade','2bf1db'),
        (-1,18.737,7.862,'radio',1.365,2.002,'ice','3abeee'),
        (1,23.435,9.034,'star',1.283,3.057,'orange','ff7022'),
        (-1,33.241,8.892,'drop',1.166,2.939,'gold','ffaf4b'),
        (1,40.68,8.245,'plaza',1.754,2.365,'pink','ff3d72'),
        (-1,46.89,7.344,'star',1.111,2.116,'jade','15edc9'),
        (1,55.31,8.728,'radio',1.382,2.032,'azure','7f62f2')]
    for sign,y,z,logo,w,h,kind,tint in spec:
        cx = sign*4.787
        g = Batch(k,m,'Blade | '+logo,(cx,y,z))
        for level in (-h*.334,h*.333):
            g.box(sign*1.108,0,level,1.339,.172,.113,'steel')
            g.rod((sign*1.654,0,level+.482),(sign*.686,0,level+.024),.039,'iron')
            g.box(sign*.714,0,level,.091,.24,.228,'brass')
        edge = w/2
        for size,front,back,metal in ((.028,-.137,.165,'steel'),(-.044,-.157,.177,'pitch')):
            a, b = edge+size,h/2+size
            g.prism([(-a,-b+.129),(-a+.129,-b),(a-.129,-b),(a,-b+.129),(a,b-.129),
                     (a-.129,b),(-a+.129,b),(-a,b-.129)],front,back,metal)
        g.box(0,.186,0,w*.783,.019,h*.834,'blue')
        for d in (-1,1):
            g.box(d*(edge-.008),.024,0,.042,.078,h-.324,kind)
        if logo=='inn':
            ring(g,0,1.277,.391,'gold',.038,.54,5.771)
            tube(g,[(.333,.997),(.113,1.044),(-.016,1.249),(.122,1.444),(.353,1.478)],'gold')
            for i,letter in enumerate('INN'):
                g.label(letter,0,-.193,.374-i*.746,.859,kind)
            for q in (-1,1):
                g.box(.511*q,-.191,-.352,.038,.045,2.239,kind)
            tube(g,[(-.289,-1.546),(0,-1.731),(.289,-1.546)],'ice')
        elif logo=='power':
            ring(g,.019,.853,.416,'ice',.026,-1.111,4.271)
            g.prism([(-.17,.232),(-.062,.782),(-.288,.778),(.177,1.517),(.043,.98),(.295,.98)],
                    -.209,-.165,kind)
            g.label('24',0,-.198,-.246,.792,kind)
            for dz in (-.83,-1.123,-1.416):
                tube(g,[(-.342,dz+.114),(0,dz-.082),(.342,dz+.114)],'gold',.032)
        elif logo=='radio':
            ring(g,0,.181,.501,kind)
            ring(g,0,.181,.207,'milk')
            g.face(0,-.224,.181,.078,.06,kind)
            for i in range(7):
                g.box(-.4+i*.132,-.188,-.68,.059,.023,.089+.261*abs(cos(i*3.8)),kind)
        elif logo=='star':
            for n in range(8):
                a=n*pi/4
                r = w*(.421 if n%2==0 else .327)
                tube(g,[(.113*cos(a),.241+.113*sin(a)),(r*cos(a),.241+r*sin(a)*1.12)],kind)
            ring(g,0,.241,.117,'milk')
            for j in range(3):
                g.box(0,-.191,-.56-j*.157,.685-j*.136,.045,.05,kind)
        elif logo=='drop':
            tube(g,[(0,1.105),(.368,.287),(.341,.018),(.178,-.158),
                    (-.131,-.158),(-.353,.012),(-.388,.281),(0,1.105)],kind)
            for j in range(2):
                ring(g,0,-.029,.574+j*.257,'ice',.035,4.20,5.23)
        else:
            g.label('5F',0,-.197,.19,1.064,kind)
            for q in range(2):
                tube(g,[(-.414,-.666-.203*q),(0,-.437-.203*q),(.414,-.666-.203*q)],'milk')
            g.box(0,-.182,.811,1.165,.05,.081,kind)
        g.light('Blade bounce',(0,.412,0),tint,80,1.23,(sign*1.633,.43,-.875))
        g.light('Blade rim',(-sign*.763,-.085,-.234),tint,49,.621)
        g.done()


def crown(k, m, block):
    k.group('City | Upper district')
    rng = Random(1009)
    for i in range(12):
        x = (i-5.5)*7.292
        h = rng.uniform(21,51)
        y = block['club_y']+rng.uniform(6,20)
        w = rng.uniform(5,9)
        g=Batch(k,m,'Hotel '+str(i+1),(x,y,0))
        g.box(0,4,h/2,w,8,h,'wall1')
        g.box(0,4,h+.85,w*.81,6,1.71,'blue')
        for z in range(11,int(h),3):
            for j in range(4):
                g.box((j-1.5)*w/4,-.054,z,w*.183,.165,1.23,
                      rng.choice(('glow0','glow3','glow4')) if rng.random()<.242 else 'shut1')
        g.box(.403*w,-.186,h*.55,.097,.204,h*.823,'azure' if i%2 else 'dim')
        g.rod((w*.21,2.57,h),(w*.21,2.57,h+6.16),.082,'iron',6,.034)
        g.rod((w*.21,2.57,h+6.17),(w*.21,2.57,h+6.373),.107,'signal')
        g.done()
