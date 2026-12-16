"""Two different corner businesses and the signal company's street furniture."""


def platform(g, w):
    """Night bus office. Eight-bay route diagram above a bench and fare machine."""
    g.box(0,-.195,1.94,w-1.1,.17,3.82,'iron')
    g.box(0,-.761,3.292,w-.65,1.529,.183,'steel')
    g.box(0,-1.41,3.515,w-.593,.308,.612,'pitch')
    g.box(0,-1.574,3.798,w-.603,.051,.06,'pink')
    g.box(0,-1.568,3.226,w-.614,.044,.034,'gold')
    g.label('NIGHT   BUS',.341,-1.584,3.51,.379,'milk',1.27)
    for side in (-1,1):
        x = side*(w/2-.555)
        g.box(x,-1.133,1.574,.09,.118,3.161,'steel')
        g.box(x,-1.128,.76,.21,.151,.259,'caution')
        for j in range(3):
            g.rod((x-side*(.239+j*.214),-1.581,3.393),
                  (x-side*(.037+j*.214),-1.581,3.665),.044,'pink',6)
        g.box(side*2.007,-1.036,3.177,3.918,.089,.072,'milk')
    # Recessed route diagram and branching interchange.
    g.box(-.297,-.327,2.009,3.93,.193,1.88,'steel')
    g.box(-.297,-.444,2.009,3.78,.088,1.748,'wall1')
    for q, (color,z) in enumerate((('gold',1.587),('jade',1.858),('pink',2.434))):
        pts = [(-1.983,-.518,z),(-.821,-.518,z),(-.338,-.518,2.113),(1.393,-.518,2.113)]
        if q == 2:
            pts = [(-1.661,-.513,2.666),(-.97,-.513,2.666),(-.424,-.513,2.113),
                   (.432,-.513,2.113),(.873,-.513,1.662),(1.393,-.513,1.662)]
        g.line(pts,.026,color)
        for x,y,h in pts:
            g.face(x,-.552,h,.056,.035,'bone',8)
    for x in (-.326,.417):
        g.face(x,-.581,2.113,.103,.044,'milk',12)
        g.face(x,-.603,2.113,.057,.031,'iron',12)
    for i in range(6):
        g.box(-.884+i*.263,-.493,1.331,.167,.031,.039,'bone')
    for sign in (-1,1):
        g.box(sign*1.137-.237,-.78,.243,.132,.479,.486,'steel')
    for i in range(4):
        g.box(-.237,-.569-i*.154,.535,3.294,.121,.079,'brass')
    g.box(-3.084,-.37,1.983,1.223,.283,1.826,'steel')
    g.box(-3.084,-.538,1.983,1.11,.076,1.711,'pitch')
    for j in range(2):
        g.label(('08','16')[j],-3.094,-.589,2.392-j*.751,.486,('gold','jade')[j])
        for bar in range(4):
            g.box(-3.435+bar*.221,-.591,2.103-j*.751,.149,.021,.032,'bone')
    # Bright tactile ticket machine with a shadow gap under its canopy.
    g.box(2.832,-.598,1.202,1.42,.791,2.412,'wine')
    g.box(2.832,-1.023,1.448,1.309,.118,1.802,'iron')
    g.box(2.832,-1.107,1.813,.926,.087,.539,'dim')
    g.box(2.832,-1.163,1.991,.834,.08,.037,'ice')
    for j in range(3):
        for t in range(4):
            g.box(2.519+t*.094,-1.125,1.346-j*.107,.073,.064,.066,'silver')
    g.box(3.155,-1.146,1.227,.256,.141,.17,'blue')
    g.box(3.155,-1.221,1.227,.189,.02,.037,'jade')
    g.box(2.832,-1.124,.816,1.052,.225,.18,'steel')
    g.box(2.832,-1.259,.826,.754,.071,.087,'ink')
    g.box(2.832,-.724,2.44,1.445,1.091,.113,'bone')
    g.label('FARE',2.835,-1.121,2.238,.174,'gold',1.148)
    g.light('Kiosk canopy',(0,-1.361,2.979),'ffa060',135,3.071,(0,-.439,1.14))


def stock(g, i, x, tier, j, h, rng):
    if i==3:
        color = ('wine','sea','blue','rust','brass')[(j+tier)%5]
        g.rod((x,-.509,h),(x,-.509,h+.231),.063,color,8)
        g.rod((x,-.509,h+.198),(x,-.509,h+.232),.065,'silver',8)
        g.rod((x,-.509,h+.113),(x,-.509,h+.166),.066,'bone',8)
    elif i==21:
        if j in (1,3):
            g.box(x,-.509,h+.184,.297,.189,.369,'blue')
            g.face(x,-.622,h+.161,.119,.033,'pitch',12)
            g.face(x,-.636,h+.161,.062,.028,'steel',12)
            g.face(x,-.647,h+.299,.038,.034,'silver',8)
    else:
        a = rng.uniform(.113,.273)
        g.box(x,-.452,h+a/2,.127,.109,a,rng.choice(('blue','wine','sea','brass','iron')))


def kerbside(k, m, batch):
    g = batch(k,m,'Crossing controller',(-5.491,.443,0))
    g.box(0,0,.167,.872,.631,.334,'iron')
    g.box(0,0,.962,.813,.563,1.365,'steel')
    g.box(0,0,1.678,.926,.656,.101,'blue')
    for j in range(4):
        g.box(0,-.301,.567+j*.089,.657,.103,.042,'blue')
    g.box(0,-.293,1.243,.632,.091,.612,'iron')
    g.box(0,-.35,1.243,.571,.047,.556,'blue')
    for i in range(4):
        g.box(-.169+i*.115,-.379,1.378,.059,.018,.031,'jade' if i<3 else 'signal')
    g.box(.136,-.387,1.167,.172,.088,.107,'caution')
    g.box(-.078,-.385,1.099,.081,.038,.19,'silver')
    g.label('GRID    8',0,-.305,.931,.082,'bone',1.137)
    g.line([(.336,.228,1.081),(.492,.228,1.081),(.554,.228,.99),(.554,.228,.203),
            (.667,.228,.102),(.816,.228,.102)],.043,'iron')
    g.done()
    g = batch(k,m,'Fluted pedestrian guards')
    for side in (-1,1):
        x=side*3.285
        g.rod((x,.386,.005),(x,.386,.12),.184,'iron',10,.138)
        g.rod((x,.386,.082),(x,.386,.836),.105,'blue',10)
        for j in range(3):
            g.rod((x,.386,.286+j*.194),(x,.386,.385+j*.194),.111,
                  'caution' if j!=1 else 'bone',10)
        g.rod((x,.386,.826),(x,.386,.915),.113,'steel',10,.082)
        g.rod((x,.386,.83),(x,.386,.853),.117,'gold',10)
    g.done()
