"""Umbra, the listening room. A slatted setting sun and hand-built neon type."""
from math import pi, sin, cos, sqrt

from .forms import Batch


def pulse(k, data, attr, base, phase, swing=.18):
    for i in range(9):
        setattr(data, attr, base*(1+swing*cos(phase+i*pi/4)))
        data.keyframe_insert(data_path=attr,frame=1+i*3)
    # Shader-socket keys live in the node tree, light keys on the light.
    k.cycles(data.id_data)


def palette(k,m):
    def add(key,tint,emit=.0,metal=.18,rough=.38):
        m[key] = k.mat('City | Umbra | '+key,tint,rough,metal,emit)
    add('lacquer','211735',metal=.59,rough=.196)
    add('violet chrome','5b396e',metal=.69,rough=.24)
    add('velvet','531c54',metal=.09,rough=.57)
    add('onyx','120e1f',metal=.47,rough=.154)
    add('felt','100921',metal=.045,rough=.822)
    add('plum','2d163c',metal=.34,rough=.33)
    add('amethyst','6924ff',1.74)
    add('plasma','ed27fb',2.13)
    add('lilac','e5c4ff',3.35)
    add('grape','4711ac',1.23)
    add('orchid','be53ff',1.3)
    add('beacon','ff268c',2.67)
    for i,c in enumerate(('370bef','5210ff','6e13ff','8a1aff','b01aff','db23ff','ff37df','ff70b9')):
        key = 'band '+str(i)
        add(key,c,1.46)
        p = next(node for node in m[key].node_tree.nodes if node.type=='BSDF_PRINCIPLED')
        # Matte black substrate under the phosphor, separated from sconce highlights.
        p.inputs['Base Color'].default_value=(.002,.001,.005,1)
        p.inputs['Specular IOR Level'].default_value=.015
        pulse(k,p.inputs['Emission Strength'],'default_value',1.46,.232*i,.24)


def sunset(g):
    radius, z = 1.21,4.725
    # Chords cut from a true disk. Thick upper bands, wider gaps toward the base.
    bounds = [(-1,-.908),(-.815,-.713),(-.622,-.497),(-.406,-.25),
              (-.169,.021),(.093,.304),(.369,.608),(.662,1)]
    for i,(low,high) in enumerate(bounds):
        def extent(f):
            return radius*sqrt(max(1e-6,1-f*f))
        ys = [low+(high-low)*j/12 for j in range(13)]
        pts = [(extent(f),z+f*radius) for f in ys]+[(-extent(f),z+f*radius) for f in reversed(ys)]
        g.prism(pts,-.395,-.287,'band '+str(i))
    for x in (-1,1):
        for q in range(4):
            w = .578-.087*q
            g.box(x*(1.482+w/2),-.301,z+.087-.131*q,w,.088,.032,'orchid')
    for j in range(2):
        rad = 1.521+j*.114
        pts = [(rad*cos(i*pi/32),-.287,z+rad*sin(i*pi/32)) for i in range(33)]
        g.line(pts,.024 if j==0 else .013,'grape',6)
    # Clipped perspective lines over the dance floor horizon.
    for i in range(11):
        x = (i-5)*.473
        g.line([(x,-.253,3.424),(x*.576,-.253,4.061)],.019,'grape')
    for j in range(5):
        g.box(0,-.253,4.073-.591*(j/5)**1.616,4.785,.038,.024,'grape')
    for s in (-1,1):
        for x,h,r in ((1.724,5.461,.121),(2.098,5.755,.045),(1.427,5.9,.048),(2.316,5.081,.065)):
            g.box(s*x,-.289,h,r*.31,.048,r*2.14,'plasma')
            g.box(s*x,-.286,h,r*1.587,.049,r*.286,'plasma')
    wash = g.light('Umbra | violet halo',(0,-.683,4.773),'7810f5',48,2.61,(0,-.026,4.72))
    pulse(g.k,wash.data,'energy',48,.64)
    pool = g.light('Umbra | pulse',(0,-.849,4.226),'a439ff',239,3.18,(0,-3.112,.037))
    pulse(g.k,pool.data,'energy',239,1.884,.26)


def wordmark(g):
    # Angular monoline, split A crossbar and a narrow M. No external fonts.
    letters = [
        [[(-.293,.313),(-.293,-.17),(-.16,-.312),(.153,-.312),(.293,-.17),(.293,.313)]],
        [[(-.329,-.313),(-.329,.313),(0,-.052),(.329,.313),(.329,-.313)]],
        [[(-.262,-.313),(-.262,.313),(.124,.313),(.245,.226),(.245,.09),(.131,.0),
          (-.254,.0)],[(.131,.0),(.256,-.082),(.256,-.221),(.128,-.313),(-.262,-.313)]],
        [[(-.268,-.313),(-.268,.313),(.142,.313),(.261,.205),(.261,.057),(.132,-.057),(-.259,-.057)],
         [(.041,-.057),(.289,-.313)]],
        [[(-.358,-.313),(0,.313),(.358,-.313)],[(-.052,-.141),(.246,-.141)]]
    ]
    g.box(0,-.437,3.018,5.616,.247,.872,'onyx')
    for n,letter in enumerate(letters):
        for stroke in letter:
            for depth,rad,mat in ((-.582,.071,'violet chrome'),(-.646,.037,'lilac')):
                pts = [((n-2)*.942+x,depth,3.027+z) for x,z in stroke]
                g.line(pts,rad,mat,8)
                for p in pts:
                    g.face(*p,rad,.032,mat,8)
    for s in (-1,1):
        for j in range(3):
            g.box(s*(2.424+j*.097),-.592,3.035,.035,.063,.481-.103*j,'plasma')


def door(g):
    # Entry plane is at 64 m. The glass leaves and listening room are recessed.
    for s in (-1,1):
        g.box(s*.649,.543,1.266,1.274,.201,2.552,'glass')
        g.box(s*1.428,.191,1.291,.242,1.028,2.661,'onyx')
        g.box(s*1.527,-.352,1.297,.093,.093,2.592,'amethyst')
        g.box(s*1.274,.131,1.226,.036,.186,2.454,'beacon')
        g.box(s*.026,.405,1.266,.041,.057,2.511,'brass')
        g.box(s*.169,.311,1.208,.046,.069,.705,'silver')
        for z in (.889,1.531):
            g.box(s*.169,.347,z,.038,.127,.042,'brass')
        for t in range(11):
            x = (.38+t*.074)*s
            g.box(x,.417,1.404,.034,.044,.064+.499*abs(cos(t*.686+.872*s)),'grape')
        g.box(s*.651,.424,.202,1.236,.062,.224,'iron')
        g.box(s*.657,.368,.319,1.221,.063,.021,'orchid')
        g.box(s*.648,.408,2.263,1.264,.087,.046,'orchid')
        for j in range(3):
            a = 1.641+j*.129
            g.box(s*a,-.296,1.254,.092,.504,2.509,'violet chrome')
            g.box(s*a,-.551,1.32,.018,.036,2.365,'grape')
    g.box(0,.2,2.557,3.429,1.358,.133,'onyx')
    g.box(0,.107,2.476,2.594,.188,.03,'plasma')
    g.box(0,.339,-.02,3.048,1.117,.061,'onyx')
    g.box(0,-.178,.021,2.991,.094,.017,'brass')
    g.box(0,-.317,2.468,2.829,.176,.061,'lilac')
    g.light('Umbra | entry',(0,-.369,2.392),'dd76ff',102,1.839,(0,-.201,.159))


def poster(g,side):
    x, z = side*4.65,1.852
    g.box(x,-.539,z,1.246,.263,2.114,'silver')
    g.box(x,-.692,z,1.129,.074,2.016,'onyx')
    g.box(x,-.733,z,1.016,.028,1.891,'plum')
    for i in range(9):
        a = (i-4)*.086
        g.box(x+a,-.76,z+.047,.059,.026,.679+.433*cos(i*1.78),'grape')
    for j in range(4):
        g.face(x,-.794-j*.016,z+.096,.405-j*.069,.021,
               ('beacon','lacquer','violet chrome','onyx' if side<0 else 'copper')[j],24)
    g.face(x,-.869,z+.093,.048,.025,'milk')
    g.label('LIVE' if side<0 else 'DUB',x,-.781,z+.714,.221,'lilac',1.28)
    g.label('23  00' if side<0 else '01  30',x,-.78,z-.714,.142,'orchid',1.15)
    for sign in (-1,1):
        g.box(x+sign*.532,-.776,z,.026,.044,1.991,'plasma')
    g.box(x,-.85,z+1.11,1.493,.592,.108,'steel')
    g.box(x,-.952,z+1.042,.784,.095,.036,'gold')


def wings(g):
    for s in (-1,1):
        # Stepped fins climb like level meters, interrupted by the corner marquees.
        g.box(4.669*s,-.119,3.367,3.367,.36,6.79,'iron')
        for j in range(15):
            x=3.105+j*.222
            h=5.22+.991*cos(j*.404+.194)
            g.box(s*x,-.309,h/2,.134,.296,h,'violet chrome' if j%3==0 else 'lacquer')
            if j%3==0:
                g.box(s*x,-.471,h/2,.028,.032,h,'grape')
            g.box(s*x,-.481,h-.57,.112,.067,.672,'plasma' if j%3==1 else 'amethyst')
        for i in range(4):
            x = 2.313+i*.317
            h = 6.949-i*.294
            g.line([(s*x,-.341,3.558),(s*x,-.341,h-.81),
                    (s*(x-.81),-.341,h),(s*.691,-.341,h)],.044,'violet chrome')
            g.line([(s*x,-.389,3.556),(s*x,-.389,h-.81),
                    (s*(x-.81),-.389,h),(s*.691,-.389,h)],.02,'orchid')
        for j in range(21):
            g.box(s*2.334,-.349,.155+j*.11,.734,.314,.059,'violet chrome')
        for j in range(4):
            g.box(s*2.334,-.514,.181+j*.561,.683,.063,.029,'grape')
        for j in range(2):
            x = 2.922+j*.123
            g.box(s*x,-.524,1.697,.037,.084,3.382,'beacon' if j==0 else 'amethyst')
        poster(g,s)
        g.light('Umbra | pilaster',(s*3.427,-.744,2.911),'ae37fb' if s<0 else '5528fa',
                89,.904,(s*3.49,-.679,.187))
        g.light('Umbra | street spill',(s*2.98,-1.305,1.923),'ff2787' if s<0 else '632dff',53,.567)


def rail(g):
    for s in (-1,1):
        x = 2.842*s
        for i in range(3):
            y = -1.022-i*1.331
            g.rod((x,y,0),(x,y,.067),.204,'iron',16,.168)
            g.rod((x,y,.063),(x,y,.112),.146,'silver',12,.059)
            g.rod((x,y,.091),(x,y,.953),.038,'steel',10)
            g.rod((x,y,.856),(x,y,.915),.057,'brass',12)
            g.rod((x,y,.94),(x,y,1.004),.071,'silver',10,.053)
            g.rod((x,y,.952),(x,y,.98),.073,'lilac',10)
            if i<2:
                g.line([(x,y-1.331*j/12,.89-.223*sin(pi*j/12)) for j in range(13)],.034,'velvet',8)


def club(k,m,block):
    k.group('City | Umbra')
    palette(k,m)
    g = Batch(k,m,'Umbra | listening room',(0,block['club_y'],0))
    g.box(0,4.861,5.75,13,7.94,11.5,'plum')
    g.box(0,.461,7.025,13,.974,8.968,'lacquer')
    for s in (-1,1):
        g.box(s*4.011,.497,1.365,4.976,1,2.73,'plum')
    g.box(0,-.038,4.852,5.97,.193,4.075,'felt')
    g.box(0,-.168,7.329,12.954,.667,.224,'iron')
    g.box(0,-.539,7.331,11.449,.096,.054,'grape')
    for j in range(18):
        x = (j-8.5)*.682
        g.box(x,-.083,9.437,.588,.179,2.783,'glass' if j%4 else 'shut1')
        g.box(x,-.19,9.437,.064,.072,2.824,'violet chrome')
        g.box(x,-.2,8.221,.568,.08,.076,'dim' if j%3 else 'grape')
    door(g)
    sunset(g)
    wordmark(g)
    wings(g)
    rail(g)
    g.done()
