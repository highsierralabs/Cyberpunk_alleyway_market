"""The rental shop. Deck stacks, a playing raster, painted slipcases and tape spools."""
from math import pi,sin,cos,tau

def tape_shop(s):
    k=s.k;B=s.box;D=s.disk;rng=s.r
    def counter(u,d,z,w):
        """Drive the running deck one digit at a time with native stepped keys."""
        displays=[]
        for sec in range(90):
            mm,ss=divmod(31*60+7+sec,60)
            displays.append('0:%02d:%02d'%(mm,ss))
        for j,column in enumerate(zip(*displays)):
            for glyph in sorted(set(column)):
                pos=u+(j-3)*.0258*w
                lamp=s.text(glyph,pos,d,z,w*.049,'ice')
                if len(set(column))==1:continue
                prev=None
                for sec,ch in enumerate(column):
                    on=float(ch==glyph)
                    if on!=prev:
                        lamp.scale=(on,)*3
                        lamp.keyframe_insert('scale',frame=1+24*sec)
                        prev=on
                for layer in lamp.animation_data.action.layers:
                    for strip in layer.strips:
                        for bag in strip.channelbags:
                            for fc in bag.fcurves:
                                for point in fc.keyframe_points:point.interpolation='CONSTANT'
    def vcr(u,d,z,w,playing=False):
        h=w*.207
        B(u,d,z+h*.49,w,.416,h*.91,'rubber')
        B(u,d-.194,z+h*.52,w,.053,h*.895,'grey')
        B(u,d-.226,z+h*.52,w*.975,.018,h*.703,'iron')
        B(u-w*.167,d-.243,z+h*.58,w*.537,.026,h*.346,'dark')
        B(u-w*.167,d-.261,z+h*.426,w*.501,.016,.008,'alum')
        B(u+w*.241,d-.245,z+h*.645,w*.213,.022,h*.327,'dark')
        if playing:
            counter(u+w*.24,d-.261,z+h*.649,w)
        elif w>1:
            s.text('STOP',u+w*.24,d-.261,z+h*.649,w*.047,'amber')
        elif int(41*z)%3!=0:
            text=['LP','--:--','12:00','SP'][int(z*11+u*8)%4]
            s.text(text,u+w*.24,d-.261,z+h*.649,w*.047,'ice')
        for j in range(5):B(u+w*(.143+.05*j),d-.252,z+h*.293,w*.041,.032,h*.101,'alum' if j>0 else 'red')
        D(u+w*.435,d-.254,z+h*.537,.031*w,.029,'grey',12,True)
        B(u,d,z+h*.99,w*.893,.361,.01,'iron')
        for h1 in range(7):B(u+.222*w+.017*h1,d,z+h+.004,.006,.151,.006,'dark')
        if w>.69:s.text('VHS',u-w*.39,d-.273,z+h*.574,.055*w,'bone')
    def vhs(u,d,z,scale):
        B(u,d,z+.033*scale,.471*scale,.274*scale,.062*scale,'dark')
        B(u,d-.113*scale,z+.067*scale,.464*scale,.044*scale,.014*scale,'grey')
        B(u,d+.015*scale,z+.068*scale,.147*scale,.147*scale,.006*scale,'bone')
        B(u,d+.042*scale,z+.072*scale,.138*scale,.028*scale,.003*scale,'pink')
        for a in (-1,1):
            cx=u+a*.141*scale
            B(cx,d+.016*scale,z+.067*scale,.121*scale,.144*scale,.01*scale,'iron')
            D(cx,d+.016*scale,z+.076*scale,.056*scale,.016*scale,'alum',16)
            D(cx,d+.016*scale,z+.086*scale,.037*scale,.009*scale,'bone',12)
            D(cx,d+.016*scale,z+.094*scale,.019*scale,.009*scale,'rubber',8)
            for j in range(4):B(cx+.024*cos(j*pi/2)*scale,d+.016*scale+.024*sin(j*pi/2)*scale,z+.093*scale,.011*scale,.011*scale,.006*scale,'dark')
    # A wall of indexed rental sleeves with staggered wear.
    for row in range(4):
        for bay in range(6):
            z=.887+row*.425;u=(bay-2.5)*.977
            if (row+bay)%5==1:
                for q in range(2): vcr(u,5.781,z+.178*q,.816)
                continue
            for j in range(10):
                a=u+(j-4.5)*.089
                h=rng.uniform(.306,.381);d=rng.uniform(5.54,5.606)
                c=rng.choice(s.palette+['dark']*4)
                B(a,d+.136,z+h*.5,.084,.28,h,c)
                B(a,d-.006,z+h*.772,.071,.015,.042,'bone' if c!='bone' else 'iron')
                B(a,d-.008,z+.034,.072,.017,.021,'amber' if j%9==0 else 'rubber')
                for l in range(3):B(a,d-.008,z+.112+l*.026,.047-rng.random()*.014,.014,.012,'dark' if c!='dark' else 'bone')
    # Display copies with bespoke miniature covers.
    titles=[('ORBIT','grape','teal'),('SOL  5','pink','saffron'),('WAVE','blue','teal'),('UMBRA','grape','pink'),('NOVA','teal','bone')]
    def art(u,d,z,w,i):
        i=i%len(titles)
        title,base,mark=titles[i]
        h=w*1.549
        B(u,d,z+h/2,w,.097,h,base)
        B(u,d-.052,z+h*.48,w*.858,.014,h*.876,'dark')
        def graphic(pts,ink,t):
            s.mesh([(u+a*w,d-.062-.003*t,z+b*h) for a,b in pts],[tuple(range(len(pts)))],ink)
        if i==0:
            D(u,d-.063,z+.478*h,w*.236,.007,mark,24,True)
            for j in range(2):
                s.wire([(u+.397*w*cos(t*tau/28),d-.084+.026*sin(t*tau/28),z+.477*h+w*(.14*cos(t*tau/28)+(.057+.032*j)*sin(t*tau/28))) for t in range(28)],w*.012,'saffron',True)
            D(u+.258*w,d-.073,z+.629*h,.048*w,.006,'pink',10,True)
            for a,b in [(-.35,.58),(.1,.242),(.32,.381),(-.23,.663)]:B(u+a*w,d-.081,z+h*b,w*.033,.012,w*.033,'bone')
        elif i==1:
            D(u-.127*w,d-.062,z+.555*h,w*.234,.008,mark,18,True)
            graphic([(-.38,.21),(-.192,.52),(-.12,.394),(.074,.59),(.308,.34),(.38,.294),(.38,.21)],'pink',2)
            graphic([(-.38,.21),(-.18,.324),(.07,.279),(.2,.36),(.38,.213)],'grape',3)
            graphic([(-.19,.239),(.14,.646),(.187,.681),(.146,.581),(.038,.445)],'bone',4)
        elif i==2:
            D(u+.19*w,d-.063,z+.603*h,w*.138,.009,'pink',22,True)
            for j in range(4):
                pts=[(-.398+.796*n/21,.24+j*.076+(.021+j*.017)*sin(.31*n+j*.34)) for n in range(22)]
                graphic(pts+[(a,b-.033) for a,b in reversed(pts)],['blue','teal','ice','bone'][j],1+j)
        elif i==3:
            D(u,d-.062,z+h*.518,w*.337,.013,mark,24,True)
            for j in range(4):B(u,d-.074,z+h*(.39+.048*j),w*.707,.008,h*.013,'dark')
            for j in range(7):
                a=(j-3)*.114
                H=w*(.092+.243*(.5+.5*sin(j*4.38+i)))
                B(u+a*w,d-.081,z+.211*h+H*.5,w*.101,.012,H,base)
        else:
            for j in range(14):
                a=j*tau/14
                graphic([(0,.463),(.382*cos(a),.463+.224*sin(a)),(.155*cos(a+.25),.463+.103*sin(a+.25))],['saffron','teal','pink'][j%3],j*.1)
            D(u,d-.092,z+.463*h,w*.081,.009,'white',12,True)
        s.text(title,u,d-.09,z+h*.811,w*.233,'white')
        B(u,d-.086,z+h*.149,w*.703,.012,h*.024,mark)
        s.text('V H S',u,d-.087,z+h*.079,.088*w,'bone')
    # Low counter display stops short of the seller’s hands. NOVA stays on the upper shelf.
    for i in range(4):art(-1.437+.309*i,3.873,1.016,.274,i)
    # Reel pickup point y=33.8. The actor supplies the cassette it lifts.
    B(-1.8,3.491,1.099,.448,.302,.198,'face')
    B(-1.8,3.491,1.211,.464,.316,.032,'iron')
    B(-1.8,3.321,1.127,.39,.024,.106,'dark')
    s.text('STAFF PICK',-1.8,3.301,1.127,.061,'white')
    for i in range(3):vhs(-1.155+i*.619,3.509,1.008,1.115)
    # Neon tube CRT on top of two decks.
    u=1.232;d=3.72;z=1.432
    for j in range(2):vcr(u,d,1.004+j*.215,1.027,playing=j==1)
    B(u,d,z+.429,1.084,.631,.84,'rubber')
    B(u,d-.32,z+.414,1.028,.064,.791,'grey')
    B(u-.058,d-.364,z+.441,.851,.065,.678,'iron')
    B(u-.058,d-.403,z+.441,.799,.051,.607,'dark')
    for j in range(2):
        D(u+.424,d-.382,z+.562+j*.124,.051,.049,'dark',18,True)
        D(u+.424,d-.411,z+.562+j*.124,.041,.015,'alum',16,True)
        B(u+.424,d-.421,z+.562+j*.124,.01,.009,.067,'dark')
    for j in range(8):B(u+.423,d-.359,z+.165+j*.031,.115,.016,.014,'iron')
    B(u+.431,d-.376,z+.117,.048,.023,.016,'red')
    B(u,d-.35,z+.049,.91,.018,.052,'iron')
    s.text('VECTOR   /   TV-88',u-.052,d-.365,z+.05,.041,'bone')
    # Image inside the glass, animated tape tracking and a moving sunset.
    x=u-.057;dep=d-.432;base=z+.441
    B(x,dep,base,.756,.009,.564,'grape')
    D(x,dep-.01,base+.039,.201,.005,'amber',40,True)
    for j in range(7):B(x,dep-.015,base-.095+j*.029,.431,.005,.004+j*.00042,'grape')
    for j in range(25):
        px=x+(j-12)*.0298
        h=.026+rng.random()**1.5*.143
        B(px,dep-.022,base-.109+h*.5,.031,.009,h,'iron')
        if h>.08:
            for q in range(3):B(px+.003,dep-.031,base-.067+.014*q,.011,.004,.006,'amber')
    B(x,dep-.029,base-.19,.752,.014,.172,'dark')
    for j in range(6):B(x,dep-.042,base-.117-.0058*j*j,.75,.005,.004,'glow')
    for j in range(-5,6):
        s.wire([(x+.008*j,dep-.046,base-.105),(x+.071*j,dep-.046,base-.273)],.002,'glow')
    s.text('PLAY  >',x-.239,dep-.048,base+.215,.053,'ice')
    s.text('SP',x+.297,dep-.048,base+.211,.048,'white')
    for j in range(27):
        B(x,dep-.051,base-.264+j*.02,.75,.003,.002,'iron')
    for j in range(2):
        o=k.box('Retail | sync',s.p(x,dep-.056,base),(.003,.741,.004+j*.002),s.mats['ice' if j else 'glow'])
        o.driver_add('location',2).driver.expression=f'{base+.259}-.52*((frame+{37*j})%{77+33*j})/{77+33*j}'
    s.light((u,3.236,1.79),'e748ab',9,.62,(u,2.78,.85))
    # Used stock and featured rental wall on the end panel.
    for j in range(4):vcr(2.153,3.817,1.003+j*.151,.707)
    for j in range(2):vhs(2.158,3.742,1.605+j*.094,.898)
    for j in range(3):art(-2.245+j*.476,5.295,1.739,.43,3+j)
    for j in range(5):
        B(-1.822+j*.069,3.652,1.246,.044,.064,.029,'rubber')
    for i,t in enumerate(['BUY','SELL','RENT']):
        u=-1.506+i*.588
        B(u,3.206,.549,.486,.058,.22,'grey')
        B(u,3.167,.55,.455,.03,.195,'dark')
        s.text(t,u,3.146,.55,.129,'accent')
