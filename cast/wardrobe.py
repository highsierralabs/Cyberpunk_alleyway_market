"""Clothes are assembled in hip space. Loose silhouettes allow shoulders to rotate."""
from math import pi
from .parts import shoes


def trousers(s, hip, variant, accent, seated):
    """Separate the seat and knee heights so every stool uses the same contact."""
    T, O = s.tube, s.oval
    leg = 'denim' if variant % 3 else 'indigo'
    if seated:
        O((0,0,hip),(.175,.157,.097),leg)
    else:
        O((0,.011,hip),(.18,.138,.14),leg)
    for d in (-1, 1):
        seat = (d*.091, .012, hip)
        if seated:
            knee = (d*.123,-.402,hip-.011)
            ankle = (d*.127,-.287+d*.063,hip-.422)
        else:
            back = (1 if variant % 2 else -1)*d
            knee = (d*.109, -.036+back*.044,hip*.52)
            ankle = (d*(.128+.013*(variant%4)), .09*back, .117)
        T(seat,knee,.097,leg,.081,10)
        O(knee,(.082,.084,.081),leg,n=10,bands=5)
        T(knee,ankle,.078,leg,.052,10)
        x,y,z = ankle
        s.cyl((x,y,z+.061),.062,.045,accent if variant%2 else 'marine',10)
        s.cyl((x,y,z+.073),.063,.007,'pearl',10)
        shoes(s,ankle,'leather' if variant%2 else 'graphite',floor=z-.117,yaw=d*.14)


def jacket(s, skin, coat, accent, light, variant, mode):
    """A fixed shoulder line and fitted neck under the animated head."""
    T, O, B, P = s.tube, s.oval, s.box, s.path
    full = mode in ('vendor','cook')
    hood = variant % 3 == 0 and not full
    broad = variant % 4 in (1, 3)
    width = .021 if broad else 0
    hem = .177 if full else .198
    depth = .132 if full else .153
    s.rings([(-.049,hem+width,depth,0,.01),(.051,hem+width,depth,0,.013),
             (.185,.155+width,.117),(.354,.184+width,.139,0,-.032),
             (.461,.201+width,.134,0,-.059),(.519,.168+width,.103,0,-.072),
             (.562,.096,.082,0,-.084)],coat,14,pi/14)
    T((0,-.081,.492),(0,-.146,.666),.079,skin,.067,11)
    s.rings([(.502,.155,.124,0,-.078),(.536,.126,.107,0,-.082),
             (.574,.094,.086,0,-.097),(.583,.089,.084,0,-.099)],accent,14,caps=False)
    if full:
        s.rings([(-.183,.207,.157,0,.015),(.014,.204,.156,0,.018),
                 (.167,.178,.138)],accent,12,caps=False)
        s.rings([(.124,.188,.143),(.169,.186,.142)],'leather',12,caps=False)
        bib=[(-.144,-.091,.146),(0,-.147,.146),(.144,-.091,.146),
             (-.135,-.154,.325),(0,-.186,.325),(.135,-.154,.325),
             (-.131,-.175,.438),(0,-.208,.438),(.131,-.175,.438)]
        s.mesh(bib,[(i,i+1,i+4,i+3) for i in (0,1,3,4)],accent)
        P(bib[-3:], .006, 'brass')
        for d in (-1,1):
            brace=[(d*.105,-.188,.414),(d*.117,-.18,.474),
                   (d*.124,-.140,.527),(d*.12,-.066,.55),
                   (d*.136,.009,.512),(d*.11,.055,.434),(-d*.11,.13,.164)]
            P(brace,.016,'leather')
            for joint in brace[1:-1]:
                O(joint,(.016,.016,.016),'leather',n=7,bands=4)
            O((d*.11,-.196,.43),(.011,.007,.011),'gold',n=8)
        B((-.042,-.202,.375),(.099,.015,.046),'graphite',(.1,0,-.19))
        for i in range(3):
            B((-.067+i*.019,-.211,.374),(.01,.009,.024),light,(.1,-.32,-.19))
        B((0,-.144,-.018),(.204,.022,.104),'leather')
        B((0,-.159,.018),(.202,.006,.011),'brass')
        for j in range(3):
            B((.144+j*.014,-.075,.021),(.016,.087,.258-j*.014),'linen',(0,-.048,0))
        return
    if mode in ('chat','walk','queue','browse') and variant%5 in (1,2):
        # A long vinyl hem with a reflective return above the knees.
        s.rings([(-.213,.245,.224,0,.019),(-.127,.233,.201,0,.02),
                 (-.049,.22+width,.181,0,.018),(.059,.201+width,.158,0,.012)],
                coat,14,caps=False)
        s.rings([(-.202,.246,.224,0,.019),(-.178,.243,.217,0,.019)],accent,14,caps=False)
        s.rings([(-.168,.242,.215,0,.019),(-.161,.241,.214,0,.019)],light,14,caps=False)
        P([(0,-.204,-.205),(0,-.167,-.081),(0,-.143,.006)],.01,'graphite')
    if hood:
        O((0,.083,.449),(.211,.127,.143),accent,(.29,0,0))
        O((0,.064,.507),(.186,.125,.085),coat,(.26,0,0))
        for d in (-1,1):
            P([(d*.136,.029,.541),(d*.13,-.086,.554),(d*.057,-.191,.488)],.034,accent)
            P([(d*.062,-.188,.486),(d*.072,-.199,.428),(d*.067,-.186,.345)],.004,'linen')
            T((d*.067,-.186,.36),(d*.069,-.186,.337),.007,'brass')
    elif variant%3==1:
        # Raised reflective collar and the thin return seam along the nape.
        s.rings([(.453,.197,.146,0,-.048),(.503,.192,.144,0,-.054),
                 (.572,.162,.131,0,-.068),(.59,.143,.122,0,-.069)],accent,14)
        s.rings([(.563,.168,.134,0,-.068),(.573,.165,.134,0,-.068)],light,14,caps=False)
    else:
        O((0,-.092,.54),(.151,.136,.065),accent,(.11,0,0))
        O((0,-.093,.573),(.127,.118,.051),'cream knit',(.16,0,0))
        P([(.076,-.175,.562),(.111,-.171,.471),(.059,-.185,.289)],.032,accent)
    P([(0,-.132,-.01),(0,-.128,.157),(0,-.178,.353),(0,-.197,.455),
       (0,-.186,.522)],.009,'graphite')
    B((0,-.196,.433),(.017,.016,.039),'gold')
    s.rings([(-.046,.205+width,.16,0,.012),(-.016,.204+width,.159,0,.012)],accent,14)
    if variant%2:
        # Waterproof sling, with an illuminated clasp across the back.
        P([(-.153,-.071,.083),(-.13,-.134,.234),(.105,-.178,.467),
           (.128,-.101,.547),(.129,.019,.507),(-.122,.139,.164)],.022,'graphite')
        B((-.063,.142,.242),(.263,.103,.166),'midnight',(.081,.18,0))
        B((-.064,.188,.262),(.244,.032,.092),accent,(.081,.18,0))
        B((-.017,.204,.226),(.033,.018,.039),'gold',(0,.18,0))
        B((-.095,.208,.272),(.077,.01,.009),light,(0,.18,0))
    else:
        # Broken-wing patch. The lettering is deliberately kept off the actors.
        for d in (-1,1):
            for j in range(3):
                B((d*(.047-.01*j),.111,.364-.033*j),
                  (.081-.021*j,.02,.024),light if j==1 else accent,(.02,-.4*d,0))


def sleeve(s, coat, skin, accent, light, upper, rolled):
    """Long axis +Z, unscaled length .303 m. Only that axis follows the solve."""
    O, T = s.oval, s.tube
    if upper:
        O((0,0,.004),(.087,.086,.089),coat,n=10,bands=5)
        s.rings([(0,.084,.082),(.086,.089,.089),(.181,.075,.074),
                 (.234,.079,.076),(.306,.066,.067)],coat,10)
        if not rolled:
            s.cyl((0,0,.115),.089,.046,accent,10,.088)
            s.cyl((0,0,.151),.087,.009,light,10,.086)
        O((0,0,.302),(.066,.068,.068),coat,n=10,bands=5)
    elif rolled:
        T((0,0,0),(0,0,.068),.068,coat,.064,10)
        T((0,0,.049),(0,0,.308),.056,skin,.031,10)
        s.cyl((0,0,.072),.069,.043,'linen',10,.065)
        s.cyl((0,0,.249),.043,.03,'jet',10,.041)
        s.cyl((0,0,.259),.043,.007,light,10,.041)
    else:
        s.rings([(0,.067,.068),(.084,.068,.069),(.182,.055,.056),
                 (.231,.058,.057),(.251,.049,.049)],coat,10)
        s.cyl((0,0,.252),.052,.051,accent,10,.048)
        T((0,0,.267),(0,0,.31),.039,skin,.031,10)
        s.cyl((0,0,.261),.053,.008,'pearl',10,.051)
