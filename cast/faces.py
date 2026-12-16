"""Heads, ears, accessories and expressions. The original cafe cast supplied
the initial skull sections and four hairstyles. All coordinates are local, front -Y.
"""
from math import sin, cos, pi, tau


def portrait(s, style, skin, hair, accent, light):
    O, T, P, B = s.oval, s.tube, s.path, s.box
    shadow = 'cocoa' if skin in ('espresso', 'umber') else 'blush'
    jaw = .085 if style in ('curly', 'cap', 'crest') else .071
    s.rings([(-.151, .046, .052, 0, -.044), (-.134, jaw, .079, 0, -.029),
             (-.089, .101, .101, 0, -.014), (-.035, .123, .121, 0, -.004),
             (.021, .123, .13), (.094, .109, .121, 0, .006),
             (.132, .075, .082, 0, .008), (.154, .028, .033, 0, .009)],
            skin, 16, pi/16)
    for d in (-1, 1):
        O((d*.119,.001,-.036),(.022,.031,.042),skin,n=9)
        O((d*.135,-.004,-.037),(.008,.017,.026),shadow,n=8)
        arch = .009 if d < 0 else .014
        P([(d*.025,-.128,.001),(d*.056,-.119,arch),(d*.082,-.098,.004)],.0056,
          'plum' if hair in ('copper', 'silver', 'berry', 'orchid') else 'hair',n=6)
        if style in ('knot','phones','bob','twin'):
            O((d*.074,-.097,-.054),(.021,.005,.008),shadow,(0,0,d*.63),n=8,bands=4)
        if style in ('twin', 'braids', 'bob', 'crest'):
            T((.138*d,-.002,-.054),(.145*d,-.001,-.078),.009,'gold',.006)
            B((.145*d,-.002,-.087),(.012,.012,.023),light,(0,.1*d,0))
    s.mesh([(-.016,-.119,-.063),(.016,-.119,-.063),(0,-.128,-.008),
            (0,-.148,-.058),(0,-.127,-.069)],
           [(0,3,2),(3,1,2),(0,4,3),(3,4,1)],skin)
    if style in ('knot','bob','braids','crest','phones'):
        # Metallic inlays below the cheek, including the temple facing the lens.
        for d in (-1, 1):
            P([(d*.076,-.091,-.066),(d*.09,-.075,-.069),
               (d*.105,-.059,-.05),(d*.112,-.044,-.049)],.0027,'gold',n=5)
            T((d*.087,-.083,-.062),(d*.097,-.074,-.052),.0028,light,n=5)
    # Hair volume behind the ear plane and a fitted upper cap.
    O((0,.062,.018),(.133,.109,.151),hair,n=14,bands=7)
    s.rings([(.035,.131,.139,0,.005),(.075,.133,.144,0,.005),
             (.127,.113,.12,0,.009),(.166,.07,.076,0,.01),(.176,.028,.033,0,.011)],hair,14)
    if style=='knot':
        O((-.017,.143,.147),(.086,.08,.08),hair,(.23,.11,0))
        O((-.004,.14,.177),(.069,.075,.057),'plum',(.4,0,0))
        T((-.059,.101,.119),(.05,.14,.143),.042,'rust')
        T((-.102,.173,.16),(.113,.126,.21),.008,'gold',.004)
        for d in (-1,1):
            O((d*.111,-.054,.009),(.022,.035,.082),hair,(.12,.16*d,0))
            O((d*.134,-.008,-.064),(.011,.01,.012),'gold',n=8)
            s.halo((d*.139,-.008,-.085),.019,.004,'gold','Y',10)
        for i in range(6):
            x=-.087+i*.033
            O((x,-.105+.038*abs(x)/.091,.068),(.042,.036,.065),hair,(-.2,.426,.05))
        s.rings([(.046,.139,.149),(.081,.14,.151)],accent,14,offset=(0,.007,0),caps=False)
        s.rings([(.052,.14,.15),(.059,.141,.152)],'gold',14,offset=(0,.007,0),caps=False)
        B((.052,-.136,.065),(.025,.009,.025),light,(0,.786,.32))
    elif style=='curly':
        # Sculpted curly crop, trimmed beard, round brass spectacles.
        for i in range(13):
            a=tau*i/13
            O((.101*cos(a),.122*sin(a),.105+.014*cos(i*2.34)),(.045,.041,.051),hair,n=8,bands=5)
        for i in range(7):
            a=tau*i/7
            O((.057*cos(a),.059*sin(a),.157),(.053,.052,.048),hair,n=8,bands=5)
        O((0,-.057,-.131),(.078,.058,.035),hair,n=12)
        for d in (-1,1):
            P([(d*.119,-.04,.056),(d*.115,-.036,-.062),(d*.091,-.067,-.104),
               (d*.05,-.088,-.125)],.017,hair)
            x=d*.056
            s.halo((x,-.138,-.023),.04,.0039,'brass','Y',16)
            T((d*.095,-.137,-.02),(d*.131,.007,-.007),.004,'brass')
        T((-.016,-.14,-.019),(.016,-.14,-.019),.0033,'gold')
    elif style=='phones':
        s.rings([(-.181,.151,.095,0,.092),(-.11,.146,.122,0,.081),
                 (.044,.127,.112,0,.051),(.112,.095,.097,0,.035)],hair,14)
        for j in range(-3,4):
            O((j*.037,-.108+.0063*j*j,.078),(.033,.039,.069-abs(j)*.005),
              hair,(-.12,-.28,.065*j),n=9)
        for d in (-1,1):
            O((d*.113,-.033,-.041),(.03,.066,.133),hair,(.085,-.117*d,0))
            T((d*.121,-.007,-.016),(d*.158,-.007,-.016),.071,'jet',n=14)
            T((d*.155,-.007,-.016),(d*.169,-.007,-.016),.061,accent,n=14)
            T((d*.168,-.007,-.016),(d*.175,-.007,-.016),.047,'gold',n=14)
            T((d*.173,-.007,-.016),(d*.178,-.007,-.016),.038,'oxide',n=14)
            T((d*.178,-.007,-.016),(d*.18,-.007,-.016),.017,light,n=10)
        P([(.155*cos(pi*i/10),.006,.018+.171*sin(pi*i/10)) for i in range(11)],.014,'oxide')
    elif style=='cap':
        for j in range(8):
            a=tau*j/8
            O((.105*cos(a),.102*sin(a),.052),(.038,.038,.07),hair,n=8,bands=5)
        s.rings([(.055,.148,.152),(.126,.143,.153),(.18,.103,.119),(.206,.056,.058)],accent,12)
        s.cyl((0,0,.066),.155,.047,'midnight',14)
        s.cyl((0,0,.058),.157,.008,light,14)
        for j in range(3):
            B((-.041+.014*j,-.155,.077),(.009,.01,.026),'gold',(0,-.32,0))
    elif style=='crest':
        # Piecewise swept metal-coloured pompadour with a shaved, etched temple.
        for j in range(8):
            a=j*.38-.12
            O((0,-.112*cos(a),.08+.099*sin(a)),(.056,.06,.059),hair,
              (-.7,.12,0),n=8,bands=5)
            O((-.025,-.119*cos(a),.112+.102*sin(a)),(.033,.034,.046),accent,
              (-.76,.2,0),n=8,bands=4)
        for d in (-1,1):
            for z in (.019,.005):
                P([(d*.113,-.06,z),(d*.128,-.025,z-.012),
                   (d*.128,.021,z-.003)],.004,'graphite')
            O((d*.135,.003,-.029),(.016,.028,.028),'jet',n=8)
            T((d*.15,.003,-.029),(d*.154,.003,-.029),.016,light,n=8)
    elif style=='shield':
        # Angled wraparound rain shield with a telemetry bar at one temple.
        for j in range(-3,4):
            O((j*.033,-.073+.004*j*j,.117),(.038,.093,.072),
              hair,(-.35,.48,.05*j),n=9,bands=5)
        visor = [(-.132,-.047),(-.111,-.119),(-.068,-.148),
                 (0,-.155),(.068,-.148),(.111,-.119),(.132,-.047)]
        upper = [(x,y,.009-.004*abs(x/.13)) for x,y in visor]
        lower = [(x,y,-.045-.019*sin(pi*j/6)) for j,(x,y) in enumerate(visor)]
        s.mesh(lower+upper,[(j,j+1,j+8,j+7) for j in range(6)],'visor film')
        P(upper,.008,'graphite')
        P(lower,.0038,light)
        for d in (-1,1):
            T((d*.128,-.052,-.016),(d*.133,.024,-.012),.011,'jet')
            B((d*.134,-.033,-.016),(.02,.05,.045),'gold')
            B((d*.145,-.039,-.016),(.01,.021,.024),light)
        for i in range(3):
            T((.082,-.141,-.009-.009*i),(.094,-.134,-.009-.009*i),.0028,light)
    elif style=='braids':
        for j in range(9):
            a = -.27 + j*(pi+.54)/8
            x, y = .115*cos(a), .124*sin(a)+.006
            p = (x,y,.103)
            for t in range(7):
                q = (x*(1.07+.038*t)+.006*cos(t+j),y+.017*t,.052-.054*t)
                T(p,q,.029 if t<5 else .024,accent if t==5 else hair,.027 if t<5 else .022,7)
                O(q,(.026,.026,.029),hair,n=7,bands=4)
                p=q
        for j in range(5):
            O((-.074+j*.037,-.009,.142),(.027,.127,.051),hair,(.32,0,0),n=8,bands=4)
    elif style in ('bob','twin'):
        for j in range(-3,4):
            O((j*.034,-.114+.0046*j*j,.072+.008*j),(.041,.03,.053),
               hair,(-.25,.53,.05*j),n=8,bands=5)
        for d in (-1,1):
            O((d*.118,-.033,-.013),(.022,.041,.096),hair,(.25,-.11*d,0),n=9)
            if style=='bob':
                O((d*.115,.021,-.073),(.046,.1,.135),hair,(.2,-.164*d,0),n=10)
                O((d*.147,.003,-.076),(.02,.034,.126),accent,(.2,-.15*d,0),n=9)
            else:
                O((d*.124,.069,.135),(.087,.087,.085),hair,n=12)
                T((d*.095,.043,.115),(d*.104,.051,.125),.085,'gold',n=12)
                T((d*.109,.054,.128),(d*.117,.062,.136),.089,light,n=12)
            for j in range(2):
                T((d*.115,-.084,.021+.018*j),(d*.139,-.028,.003+.018*j),.005,
                  light if j else 'gold')
        if style=='bob':
            O((0,.107,-.058),(.151,.093,.158),hair,n=12)


def eyes(s, style):
    """Blink by compressing the entire lash line about its own center."""
    for d in (-1, 1):
        x=d*.052
        rot=(0,-d*.1,d*.405)
        s.oval((x,-.115,0),(.022,.0078,.0125),'hair',rot,n=10,bands=5)
        s.oval((x-.002,-.121,-.002),(.011,.004,.009),'plum',rot,n=8,bands=4)
        s.oval((x-.005,-.124,.003),(.0038,.0025,.0039),'paper',n=7,bands=4)
        s.oval((x+.002,-.125,-.006),(.002,.001,.0018),'sun',n=6,bands=3)
        if style in ('knot','phones','bob','twin'):
            s.tube((d*.066,-.112,.004),(d*.084,-.104,.011),.0046,'hair',.001)
            s.tube((d*.066,-.111,.004),(d*.081,-.105,.004),.0038,'hair',.001)


def lips(s, skin):
    color = 'mouth' if skin not in ('espresso','umber') else 'lip'
    s.path([(-.026,.006,.003),(-.005,-.001,-.001),(.011,0,-.001),(.026,.006,.003)],
           .0038,color,n=7)
    s.oval((0,-.001,-.001),(.021,.005,.0042),'lip',n=10,bands=4)
