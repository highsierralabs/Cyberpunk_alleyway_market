"""Different wares and prep stations for each house, kept off the action marks."""
from math import cos, sin, tau, pi, sqrt
from .marks import stamp
from .kitchen import bottle, dumpling, noodles, prawn, spring_onions
from .fixtures import stockpot


def menu(s, y):
    # The enamel panel doubles as an end screen behind the pass.
    x, z = 4.09, 1.547
    s.box((x, y, z), (.084, .865, 1.07), 'cedar')
    s.box((x-.051, y, z), (.024, .803, .986), 'port')
    for sign in (-1, 1):
        s.box((x-.071, y+sign*.391, z), (.016, .018, .965), 'brass')
        s.box((x-.071, y, z+sign*.48), (.016, .804, .018), 'brass')
        s.rod((x, y+sign*.298, .999), (x, y+sign*.298, 1.18), .028, 'steel')
    s.sign(s.kind, (x-.068, y, z+.343), min(.153, 1.055/len(s.kind)), 'neon')
    for i, dish in enumerate(s.stock):
        height = z+.117-.206*i
        price = str(4+(s.seed+3*i)%9)
        s.box((x-.066, y, height+.109), (.009, .711, .008), 'tile')
        stamp(s, s.seed+i, (x-.074, y-.279*s.face, height), .019, 'stripe')
        s.sign(dish, (x-.073, y-.004*s.face, height), min(.071, .665/len(dish)), 'chalk')
        s.sign(price, (x-.073, y+.296*s.face, height), .119, 'tube')
    # The current special is stamped on a small metal card at the lip.
    s.box((3.386, y, 1.096), (.057, .221, .172), 'brass')
    s.box((3.353, y, 1.096), (.013, .204, .153), 'paper')
    stamp(s, s.seed, (3.341, y-.051*s.face, 1.096), .014, 'clay')
    s.sign('%02d' % (4+s.seed%9), (3.341, y+.042*s.face, 1.096), .071, 'black')
    s.emit('Daily board and price slip')


def drawer(s, x, y, w, d, z=1., h=.099, color='steel'):
    s.box((x, y, z+h*.29), (w, d, h*.58), color)
    for sign in (-1, 1):
        s.box((x+sign*(w-.014)/2, y, z+.7*h), (.014, d, h*.6), color)
        s.box((x, y+sign*(d-.014)/2, z+.7*h), (w, .014, h*.6), color)
        s.box((x+sign*(w-.012)/2, y, z+h), (.024, d, .012), 'tin')


def steamers(s, x, y, count, lid):
    r, h = .205, .128
    for j in range(count):
        z = 1+j*h
        s.lathe((x, y, z), [(r-.025, 0), (r, .019), (r, h-.014), (r-.011, h),
              (r-.022, h), (r-.022, .034)], 'bamboo', 16)
        for z0 in (.015, h-.016):
            s.ring((x, y, z+z0), r-.004, .008, 'cedar', 16)
        s.box((x-r, y, z+h*.51), (.01, .059, .057), 'wood')
        for v in (-1, 1):
            s.disk((x-r-.008, y+.018*v, z+h*.51), .006, .008, 'brass', 7, tilt=(0, pi/2, 0))
    h0 = 1+count*h
    if lid:
        s.disk((x, y, h0+.012), r+.01, .041, 'wood', 16)
        s.disk((x, y, h0+.038), r-.006, .024, 'bamboo', 16, r-.031)
        for i in range(-3, 4):
            s.box((x+.04*i, y, h0+.052), (.013, 2*sqrt(.17**2-(i*.04)**2), .007), 'wood')
        s.tube([(x-.044, y, h0+.049), (x-.043, y, h0+.095),
                (x+.043, y, h0+.095), (x+.044, y, h0+.049)], .009, 'black')
    else:
        s.disk((x, y, h0-.026), .18, .009, 'scallion')
        for i in range(7):
            a, radius = i*tau/6, .112 if i else 0
            dumpling(s, (x+radius*cos(a), y+radius*sin(a), h0-.022), .052, a)


def dumplings(s):
    for x, y, height, lid in ((3.825, -1.502, 4, True), (3.486, -1.84, 1, False),
                              (3.581, -1.281, 2, False), (3.825, 2.606, 3, True),
                              (3.537, 2.249, 1, False)):
        steamers(s, x, y, height, lid)
    s.emit('Bamboo steamers · pleated bao')


def sliced(s, x, y, z, color):
    for i in range(7):
        a = s.rng.uniform(-.063, .068)
        s.disk((x+a, y+.031*(i-3), z+.026), .051, .019, color, 10, tilt=(.41, .1, .01))
        s.ring((x+a, y+.031*(i-3)-.004, z+.035), .036, .006, 'fat', 9, (.41, .1, 0))


def prep(s, side):
    # Three recessed mise-en-place pans. Avoid turning the counter into a
    # continuous fence of props across the line of the cook's hands.
    for k in range(3):
        y = side*(1.245+.369*k)
        x = 3.712
        drawer(s, x, y, .49, .353)
        if k == 2:
            sliced(s, x, y, 1.065, 'pork')
        for i in range(22 if k!=2 else 5):
            dx, dy = s.rng.uniform(-.19, .19), s.rng.uniform(-.122, .122)
            a = s.rng.random()*tau
            mat = (('scallion', 'bok choy'), ('chili', 'honey'), ('shrimp', 'pork'))[k][i%2]
            z = s.rng.uniform(1.075, 1.117)
            if k == 1:
                s.ring((x+dx, y+dy, z), .031, .014, mat, 8, (.63*cos(a), .65*sin(a), 0))
            else:
                s.box((x+dx, y+dy, z), (.043, .103, .026), mat, (sin(a)*.51, .16, a))
        s.box((3.466, y, 1.048), (.009, .132, .059), 'paper')
        stamp(s, k+s.seed, (3.459, y, 1.048), .006, 'black', raised=.002)


def peppers(s, x, y, top):
    s.rod((x, y, top+.17), (x, y, top-.523), .009, 'bamboo')
    for i in range(9):
        a = 2.428*i
        z = top-i*.048
        def point(radius, dz):
            return (x+radius*cos(a), y+radius*sin(a), z+dz)
        s.rod(point(0, 0), point(.054, -.026), .009, 'scallion', 6)
        s.rod(point(.042, -.019), point(.091, -.071), .025, 'chili', 7, .031)
        s.rod(point(.091, -.071), point(.118, -.133), .031, 'clay', 7, .014)
        s.rod(point(.118, -.133), point(.162, -.153), .014, 'chili', 7, .001)


def wok(s):
    prep(s, -1)
    prep(s, 1)
    for y in (-1.77, 1.882):
        peppers(s, 4.29, y, 2.326)
        s.rod((4.29, y, 2.38), (4.29, y, 3.028), .011, 'black')
    stockpot(s, 3.819, 2.687, 1., .204, 'copper')
    # A cook's board with half a citrus, dark sauce trails and a fan of prawns.
    x, y = 3.63, 2.342
    s.box((x, y, 1.018), (.512, .33, .036), 'bamboo')
    for i in range(3):
        prawn(s, (x-.157+i*.123, y-.035, 1.068), 1.19+i*.14, .046)
    s.disk((x+.128, y+.075, 1.056), .059, .04, 'lemon')
    s.disk((x+.128, y+.075, 1.078), .05, .005, 'honey')
    s.emit('Chilli strings and prep trays')


def leaves(s, x, y, z, scale=1):
    r = .109*scale
    s.disk((x, y, z+.077*scale), r*.73, .154*scale, 'copper', 10, r)
    s.ring((x, y, z+.152*scale), r, .012*scale, 'brass', 10)
    for i in range(13):
        a = i*2.4
        h = s.rng.uniform(.145, .374)*scale
        def point(d, t, v):
            return (x+r*(d*cos(a)-t*sin(a)), y+r*(d*sin(a)+t*cos(a)), z+.14*scale+v*h)
        s.quad([point(.17, 0, 0), point(1.16, -.35, .59), point(1.82, 0, .94),
                point(1.13, .36, .57)], 'scallion' if i%2 else 'bok choy')


def teapot(s, x, y, z, r, mat):
    s.lathe((x, y, z), [(r*.48, 0), (r*.87, r*.24), (r, r*.66), (r*.83, r*1.04),
              (r*.51, r*1.26)], mat, 12)
    s.disk((x, y, z+1.27*r), r*.57, r*.15, 'brass', 12, r*.36)
    s.disk((x, y, z+1.41*r), .149*r, .17*r, 'black')
    s.rod((x, y-r*.65, z+.64*r), (x, y-r*1.47, z+1.13*r), .289*r, mat, 9, .139*r)
    s.rod((x, y-r*1.47, z+1.13*r), (x, y-r*1.58, z+1.36*r), .14*r, mat, 9, .177*r)
    s.tube([(x, y+r*(.76+.65*cos(a*pi/10)), z+r*(.67+.46*sin(a*pi/10)))
            for a in range(-5, 6)], .089*r, 'brass', 7)


def tea(s):
    for j in (-1, 1):
        y = j*1.649
        s.box((3.7, y, 1.036), (.669, 1.14, .072), 'cedar')
        for i in range(12):
            s.box((3.689, y+.09*(i-5.5), 1.08), (.63, .072, .016), 'bamboo')
        teapot(s, 3.849, y, 1.088, .147, 'teal' if j<0 else 'clay')
        for i in range(-2, 3):
            t = y+i*.188
            s.disk((3.532, t, 1.096), .077, .021, 'porcelain')
            s.disk((3.532, t, 1.149), .049, .091, 'teal', 12, .069)
            s.disk((3.532, t, 1.193), .059, .006, 'amber')
        leaves(s, 3.808, y+j*.402, 1.088, .84)
    leaves(s, 3.79, 2.65, 1., 1.48)
    s.emit('Jasmine · tea flight and hand-thrown pots')


def ticket_machine(s, x, y):
    s.box((x, y, 1.455), (.512, .608, .91), 'indigo')
    s.box((x-.26, y, 1.442), (.031, .57, .847), 'steel')
    s.box((x-.281, y, 1.745), (.022, .517, .171), 'port')
    s.sign('ORDER', (x-.297, y, 1.75), .117, 'led')
    for i in range(4):
        for j in range(3):
            t, z = y+.127*(i-1.5), 1.592-j*.118
            s.box((x-.284, t, z), (.037, .101, .084), 'iron')
            s.box((x-.307, t, z+.016), (.009, .082, .036), 'chalk')
            s.box((x-.31, t, z-.019), (.018, .066, .018), 'exit' if (i+j)%4 == 1 else 'led')
    s.box((x-.291, y, 1.187), (.049, .395, .116), 'iron')
    s.box((x-.317, y, 1.198), (.011, .282, .053), 'black')
    s.box((x-.339, y, 1.172), (.058, .222, .017), 'paper', (0, -.38, 0))
    s.box((x, y, 1.914), (.527, .619, .018), 'brass')


def ramen(s):
    ticket_machine(s, 3.811, -2.645)
    # Stacks of side plates, a tea flask and a little jar of bamboo shoots.
    for i in range(5):
        z = 1.011+i*.029
        s.disk((3.668, 2.674, z), .123, .025, 'porcelain', 16, .158)
        s.ring((3.668, 2.674, z+.012), .154, .004, 'indigo', 16)
    teapot(s, 3.881, 2.343, 1., .104, 'teal')
    leaves(s, 3.932, -2.151, 1., .67)
    s.emit('Self-service ticket machine and side plates')


def noodles_to_go(s):
    prep(s, -1)
    for i in range(6):
        x, y = 3.555+i%2*.239, 2.265+i//2*.244
        s.box((x, y, 1.094), (.19, .19, .188), 'paper')
        stamp(s, 'bowl', (x-.098, y, 1.101), .011, 'clay')
        for j in (-1, 1):
            s.box((x+.11*j, y, 1.214), (.008, .181, .077), 'paper', (0, .48*j, 0))
        noodles(s, (x, y, 1.185), .104, 4, .005)
        spring_onions(s, (x, y, 1.193), .067, 7, .009)
    s.emit('Takeaway cartons and fresh toppings')


def fish(s, x, y, z, i):
    # Whole market fish in the ice bed, angled fins and gills.
    s.lathe((x, y, z), [(.025, -.144), (.071, -.064), (.076, .052),
             (.039, .16), (.012, .199)], 'steel' if i%2 else 'teal', 9, tilt=(pi/2, 0, 0))
    for j in (-1, 1):
        s.box((x, y-.225, z+.036*j), (.024, .115, .047), 'shrimp', (-.65*j, 0, .02))
        s.disk((x+.05*j, y+.095, z+.027), .022, .018, 'paper', 9, tilt=(0, pi/2, 0))
        s.disk((x+.062*j, y+.095, z+.027), .012, .016, 'black', 9, tilt=(0, pi/2, 0))
    s.ring((x, y+.047, z), .076, .006, 'brass', 10, (pi/2, 0, 0))
    s.box((x, y, z+.069), (.017, .097, .068), 'chili', (.28, 0, 0))


def grill(s):
    for side in (-1, 1):
        x, y = 3.673, side*1.717
        drawer(s, x, y, .632, 1.263, 1., .122, 'iron')
        if s.key == 'W7' and side<0:
            s.box((x, y, 1.081), (.594, 1.226, .033), 'porcelain')
            for i in range(39):
                s.box((x+s.rng.uniform(-.251, .251), y+s.rng.uniform(-.545, .545), 1.109),
                      (.079, .093, .046), 'tin', (.36, .23, i*2.4))
            for i in range(6):
                fish(s, x+.184*(i%3-1), y+.574*(i//3-.5), 1.164, i)
            continue
        for i in range(16):
            t = y-.57+i*.076
            s.box((x, t, 1.08), (.574, .061, .018), 'coals' if i%3==1 else 'black')
            s.rod((x-.309, t, 1.123), (x+.309, t, 1.123), .009, 'steel')
        for i in range(7):
            t = y-.496+.167*i
            s.rod((x-.38, t, 1.165), (x+.26, t, 1.165), .006, 'bamboo')
            for j in range(5):
                mat = (('pork', 'shrimp', 'bok choy', 'chili', 'pork') if s.key=='E6'
                       else ('pork', 'pork', 'amber', 'shrimp', 'fat'))[(j+i)%5]
                s.box((x+.098*(j-2), t, 1.165), (.086, .119, .079), mat,
                      (s.rng.uniform(-.38, .38), 0, s.rng.uniform(-.16, .16)))
                if mat == 'pork':
                    for a in (-1, 1):
                        s.box((x+.098*(j-2)+a*.019, t, 1.205), (.008, .098, .004), 'cedar', (0, 0, .16))
    s.emit('Charcoal braziers and market catch')


def drinks(s):
    x = 3.779
    for i, mat in enumerate(('chili', 'honey', 'bok choy')):
        y = -1.302-i*.393
        s.box((x, y, 1.079), (.469, .386, .158), 'steel')
        s.box((x+.139, y, 1.249), (.183, .376, .198), 'indigo')
        s.disk((x, y, 1.362), .187, .085, 'brass')
        s.disk((x, y, 1.613), .169, .453, mat, 16)
        for h in (1.398, 1.801):
            s.ring((x, y, h), .169, .011, 'tin')
        s.disk((x, y, 1.852), .185, .037, 'iron')
        s.rod((x, y, 1.378), (x-.211, y, 1.378), .029, 'steel')
        s.disk((x-.21, y, 1.353), .032, .082, 'brass')
        s.rod((x-.21, y, 1.386), (x-.248, y, 1.469), .015, 'black')
        s.box((x-.168, y, 1.614), (.019, .179, .188), 'paper')
        stamp(s, s.seed+i, (x-.182, y, 1.616), .021, 'teal')
    for i in range(9):
        x, y = 3.529+(i%3)*.192, 1.23+.225*(i//3)
        s.disk((x, y, 1.104), .059, .208, 'teal' if i%2 else 'clay', 12, .081)
        s.disk((x, y, 1.217), .086, .018, 'paper')
        s.rod((x, y, 1.217), (x+.042, y+.029, 1.334), .008, 'honey')
    leaves(s, 3.722, 2.619, 1., 1.67)
    s.emit('Cold press juice dispensers and lidded cups')


def storage(s):
    # Nest return crates within the end screens, never out in the pavement.
    for direction in (-1, 1):
        x, y = 4.725, direction*2.712
        for j in range(1+int((s.seed+direction)%3!=0)):
            z = j*.352
            s.box((x, y, z+.026), (.69, .563, .052), 'cedar')
            for sign in (-1, 1):
                for t in (-1, 1):
                    s.box((x+sign*.314, y+t*.248, z+.173), (.048, .048, .346), 'wood')
                for k in range(3):
                    s.box((x+sign*.34, y, z+.081+k*.106), (.023, .543, .082), 'bamboo')
                    s.box((x, y+sign*.273, z+.081+k*.106), (.69, .024, .082), 'wood')
        for i in range(6):
            bottle(s, x+(i%3-1)*.183, y+(i//3-.5)*.228, z+.052, i+4, .382)
    s.emit('Return crates under the side curtains')


def furnish(s):
    menu(s, 2.621 if s.key=='E2' else -2.662)
    storage(s)
    {
        'W1': dumplings, 'W2': wok, 'W4': tea, 'W5': noodles_to_go,
        'W7': grill, 'E2': ramen, 'E3': grill, 'E6': grill, 'E7': drinks,
    }[s.key](s)
