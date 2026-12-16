"""Handheld objects, built around the grip. Scalloped umbrella adapted from the cafe."""
from math import sin, cos, tau, pi


def umbrella(s,cloth,panel_color,light):
    T, P, O = s.tube, s.path, s.oval
    T((0,0,-.18),(0,0,.997),.013,'steel')
    T((0,0,-.134),(0,0,.101),.023,'jet')
    P([(0,0,-.125),(0,0,-.189),(0,-.031,-.219),(0,-.074,-.218),(0,-.094,-.171)],.019,'jet')
    T((0,0,.482),(0,0,.555),.028,'gold')
    T((0,0,.909),(0,0,1.046),.031,'brass',.016)
    s.cyl((0,0,.933),.075,.045,'jet',12,.04)
    N=12
    for i in range(N):
        def panel(t):
            a=(i+t)*tau/N
            drape=sin(pi*t)
            return [(r*cos(a),r*sin(a),z) for r,z in
                    ((.01,.934),(.303,.902-.007*drape),(.54,.801-.015*drape),
                     (.696,.675-.015*drape),(.748-.019*drape,.553+.041*drape))]
        strips=[panel(j/3) for j in range(4)]
        for j in range(3):
            a,b=strips[j:j+2]
            s.mesh(a+b,[(k,k+1,k+6,k+5) for k in range(4)],panel_color if i%4==1 else cloth)
            T(a[-1],b[-1],.0075,light if i%3 else 'gold')
            if j==1:
                T(a[-1],(a[-1][0],a[-1][1],a[-1][2]-.027),.0035,'beads')
        rib=strips[0]
        P(rib,.007,'steel')
        T((0,0,.529),rib[2],.007,'steel')
        O(rib[-1],(.014,.014,.017),'gold',n=8)


def reader(s, accent, light):
    """A two-sided handheld terminal with a few stacked status rows."""
    B, T = s.box,s.tube
    B((0,0,.016),(.098,.019,.179),'jet')
    B((0,.01,.016),(.089,.004,.165),'graphite')
    B((0,-.01,.016),(.094,.004,.169),accent)
    for i in range(5):
        B((-.007*(-1)**i,.013,.076-.024*i),(.051+i*.002,.002,.009),
          light if i%2 else 'pearl')
    for j in range(2):
        T((-.029,-.011,.078-.022*j),(-.029,-.017,.078-.022*j),.009,'jet',n=9)
    B((.009,-.014,-.034),(.035,.004,.005),light)


def soda(s, color, light):
    s.rings([(-.084,.031,.031),(-.079,.038,.038),(.071,.05,.05),
             (.076,.051,.051)],color,14)
    s.cyl((0,0,.083),.054,.015,'linen',14,.053)
    s.cyl((0,0,.094),.046,.011,'pearl',14,.041)
    s.cyl((0,0,.049),.049,.01,light,14,.05)
    s.cyl((0,0,-.041),.042,.006,'gold',14)
    s.tube((-.01,0,.095),(-.007,.003,.194),.0055,'rose',n=7)
    s.tube((-.007,.003,.194),(.004,.028,.211),.0055,'rose',n=7)


def skewer(s):
    s.tube((0,0,-.076),(0,0,.243),.0045,'noodle',n=6)
    for i in range(4):
        s.box((0,0,.075+.042*i),(.051,.041,.04),
              ('glaze','peppers','scallion','glaze')[i],(.1,.15,i*.57))
        for j in range(2):
            s.box((.008*(-1)**j,-.021,.072+.042*i),(.005,.011,.023),
                  'brass',(-.1,.31,.17))


def cassette(s):
    """VHS shell lies flat. Reels, spine sticker and label face +Z."""
    B, C = s.box, s.cyl
    B((0,0,0),(.188,.103,.025),'jet')
    B((0,-.052,.001),(.19,.009,.021),'graphite')
    B((0,-.012,.013),(.178,.066,.004),'graphite')
    B((0,-.008,.016),(.068,.053,.002),'cream knit')
    B((0,.005,.018),(.061,.013,.003),'cherry')
    B((-.008,-.009,.018),(.046,.004,.002),'marine')
    B((0,.052,.001),(.099,.002,.017),'saffron')
    for d in (-1,1):
        C((d*.059,-.004,.017),.021,.004,'jet',14)
        C((d*.059,-.004,.019),.014,.004,'pearl',12)
        C((d*.059,-.004,.022),.007,.003,'graphite',8)
        for j in range(5):
            B((d*.083,.012-.007*j,.016),(.008,.003,.002),'jet')


def board(s):
    B = s.box
    B((0,0,0),(.171,.103,.009),'bottle')
    B((0,-.048,.004),(.14,.013,.003),'gold')
    for j in range(17):
        B((-.064+.008*j,-.049,.006),(.0015,.014,.001),'bottle')
    for i in range(3):
        B((-.058+.052*i,.008,.009),(.033,.036,.009),'jet')
        for j in range(4):
            B((-.07+.052*i+j*.008,-.014,.008),(.004,.009,.002),'steel')
    for j in range(5):
        B((-.066+j*.018,.039,.006),(.011,.007,.006),'jade')
    B((.072,.028,.012),(.02,.032,.019),'pearl')
    B((.065,.001,.007),(.01,.005,.005),'sun')
