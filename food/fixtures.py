"""The working side of the counter, including the ticket rail and stock wall."""
from math import pi
from .kitchen import bottle, crock
from .marks import stamp


def counter(s):
    x, top, depth = (s.place[q] for q in ('counter_x', 'counter_top', 'counter_depth'))
    # Carcass, toe kick and inlaid boards along the service side.
    s.box((x+.065, 0, .47), (.695, 5.98, .841), 'port')
    s.box((x-.013, 0, .895), (.794, 6.03, .107), 'wood')
    for j in range(5):
        xx = x-depth/2+(j+.5)*depth/5
        s.box((xx, 0, top-.027), (depth/5-.002, 6.084, .054), 'cedar' if j%3 == 2 else 'wood')
    for j in range(6):
        y = j-2.5
        s.box((3.386, y, .492), (.049, .95, .627), 'cedar')
        for i in range(8):
            s.box((3.356, y+(i-3.5)*.109, .49), (.026, .095, .571),
                  'wood' if s.rng.random()>.3 else 'cedar')
        for sy in (-.444, .444):
            for sz in (.201, .793):
                s.disk((3.353, y+sy, sz), .014, .014, 'brass', 7, tilt=(0, pi/2, 0))
    s.box((3.302, 0, .843), (.036, 5.97, .016), 'lamp')
    for h, mat, radius in ((.94, 'brass', .019), (.142, 'steel', .036), (.23, 'brass', .025)):
        a = 3.255 if h!=.23 else 3.206
        s.rod((a, -3.014, h), (a, 3.014, h), radius, mat, 10)
    for i in (-2.83, -1.91, -.96, 0, .96, 1.91, 2.83):
        s.rod((3.207, i, .23), (3.391, i, .24), .018, 'steel')
    for i in range(76):
        y = s.rng.uniform(-2.987, 2.987)
        if abs(y)<.34:
            continue
        s.box((3.269, y, s.rng.uniform(.954, .994)), (.002, s.rng.uniform(.009, .046),
              s.rng.uniform(.002, .007)), 'cedar' if i%3 else 'bamboo')
    # Two slip-on lacquered panels carry the shop stamp at kneecap height.
    for y in (-2.48, 2.48):
        s.box((3.321, y, .499), (.05, .8, .484), 'cloth')
        stamp(s, s.icon, (3.292, y, .499), .038, 'stripe')
    s.emit('Counter · inlaid timber and foot rail')


def back(s):
    s.box((6.294, 0, 1.685), (.174, 6.39, 3.37), 'port')
    s.box((5.953, 0, .44), (.63, 6.12, .88), 'steel')
    s.box((5.948, 0, .914), (.712, 6.155, .068), 'iron')
    for i in range(8):
        y = (i-3.5)*.752
        s.box((5.628, y, .464), (.078, .716, .752), 'indigo')
        for h in (.65, .75):
            s.box((5.577, y, h), (.04, .375, .02), 'steel')
    for row in range(10):
        for j in range(25):
            s.box((6.18, (j-12)*.247, 1.041+row*.18), (.045, .239, .174),
                  'tile' if s.rng.random()>.13 else 'indigo')
    for y in (-3.12, 3.12):
        s.box((5.685, y, 1.778), (1.04, .128, 3.556), 'iron')
        for xx in (3.35, 5.2, 6.133):
            s.rod((xx, y, .04), (xx, y, 2.879+.048*(s.seed%4)+.135*(xx-2.81)), .052, 'steel')
            for z in (.139, .83, 1.0, 2.315, 2.7):
                s.disk((xx, y, z), .067, .048, 'brass', 8)
        for h in (.312, 1.051, 2.368):
            s.rod((3.35, y, h), (6.16, y, h), .038, 'iron')
        s.box((4.27, y, .68), (1.84, .075, .631), 'cloth')
    s.emit('Splashback · tile and pipework')


def stockpot(s, x, y, z, r, mat='steel'):
    h = r*1.48
    s.lathe((x, y, z), [(.89*r, 0), (r, .07*h), (r, h), (r*1.04, h*1.025),
            (r*.93, h*1.05)], mat, 16)
    s.disk((x, y, z+h*1.08), 1.013*r, h*.072, 'tin', 16, r*.69)
    s.disk((x, y, z+h*1.15), r*.204, .075*h, 'black', 10)
    for i in (-1, 1):
        s.box((x, y+i*r*1.13, z+.77*h), (.81*r, .34*r, .147*r), 'iron')
    for i in range(3):
        s.box((x-r-.001, y, z+h*(.54+.087*i)), (.004, r*.404, h*.028), 'tin')


def wall_stock(s):
    # Keep markers to either side of the cook, including at the offset ramen line.
    d = s.stove_y
    for side in (-1, 1):
        a, b = sorted((d+side*.87, side*2.985))
        mid = (a+b)/2
        for j in (a+.022, b-.022):
            s.box((5.91, j, 1.81), (.069, .049, 1.74), 'brass')
        for i, h in enumerate((1.383, 1.856, 2.341)):
            s.box((6.011, mid, h-.032), (.403, b-a, .064), 'cedar')
            s.box((5.802, mid, h-.034), (.021, b-a, .031), 'brass')
            if i == 1:
                s.box((5.836, mid, h-.072), (.023, b-a-.06, .014), 'led')
            cursor = a+.13
            col = 0
            while cursor < b-.085:
                if (i+col+s.seed)%7 == 0 and cursor < b-.245:
                    for n in range(4):
                        s.disk((5.993, cursor+.063, h+.041+n*.046), .071, .079, 'porcelain', 10, .122)
                        s.ring((5.993, cursor+.063, h+.074+n*.046), .116, .005, 'indigo', 10)
                    cursor += .298
                elif i == 2:
                    s.disk((5.993, cursor, h+.105), .087, .208, 'clay' if col%3 else 'teal')
                    s.disk((5.993, cursor, h+.214), .09, .026, 'brass')
                    s.box((5.904, cursor, h+.113), (.009, .075, .118), 'paper')
                    cursor += .226
                else:
                    bottle(s, 5.955, cursor, h, col+s.seed+i)
                    cursor += .142+s.rng.random()*.034
                col += 1
        stockpot(s, 5.903, mid, .948, .207, 'copper' if side<0 else 'steel')
        if b-a>1.73:
            stockpot(s, 5.96, mid+.62, .948, .173)
            crock(s, 5.79, mid-.62, .948)
    # Suspended pans and ladles against a clean field of blue tile.
    for y in (d-.53, d+.51):
        s.rod((6.035, y, .951), (6.035, y, 2.67), .026, 'brass')
        for z in (1.139, 2.182):
            s.disk((6.035, y, z), .036, .07, 'steel')
    s.rod((5.837, d-.861, 2.138), (5.837, d+.861, 2.138), .022, 'steel')
    for n in range(7):
        y = (n-3)*.237+d
        h = 1.61 + s.rng.uniform(-.083, .114)
        s.ring((5.836, y, 2.123), .042, .008, 'brass', 10, (pi/2, 0, 0))
        s.rod((5.835, y, 2.083), (5.835, y, h), .017, 'steel')
        s.rod((5.835, y, 2.076), (5.835, y, 1.918), .024, 'cedar')
        if n%2:
            s.disk((5.835, y, h), .093, .044, 'copper', 12, .074, (0, pi/2, 0))
            s.ring((5.813, y, h), .092, .009, 'brass', 12, (0, pi/2, 0))
        else:
            s.box((5.824, y, h), (.027, .086, .132), 'tin', (0, .27, 0))
    s.emit('Oil, spirits, pots and spare utensils')


def hood(s):
    y = s.stove_y
    s.box((5.314, y, 2.854), (.842, 1.255, .664), 'steel')
    v = [(x, y+t, z) for x, t, z in [(4.152, -.965, 2.29), (6.03, -.965, 2.29),
        (6.03, .965, 2.29), (4.152, .965, 2.29), (4.92, -.671, 2.707),
        (5.853, -.671, 2.707), (5.853, .671, 2.707), (4.92, .671, 2.707)]]
    s.shape(v, s.k.F, 'iron')
    s.box((5.089, y, 2.277), (1.965, 2.018, .078), 'copper')
    for i in range(24):
        s.box((5.023, y+(i-11.5)*.073, 2.218), (1.57, .052, .053), 'steel', (.37, 0, 0))
    s.box((4.145, y, 2.229), (.041, 1.889, .039), 'tube')
    # Spring clips on the pass. Leave head and moving forearms clear.
    for direction in (-1, 1):
        start, end = y+.535*direction, y+1.494*direction
        s.rod((5.392, start, 1.989), (5.392, end, 1.989), .013, 'brass')
        for t in (start, end):
            s.rod((5.392, t, 1.989), (5.392, t, 2.263), .007, 'iron')
        s.rod((5.392, y+direction*.872, 2.263), (5.392, end, 2.263), .014, 'steel')
        for j in range(5):
            q = start+direction*(.084+.194*j)
            h = s.rng.uniform(.187, .284)
            s.box((5.383, q, 1.974-h/2), (.005, .145, h), 'paper' if j%3 else 'bamboo')
            s.box((5.371, q, 1.972), (.029, .033, .059), 'clay' if j%2 else 'steel')
            for i in range(4):
                s.box((5.379, q+.007*(i%2), 1.906-.027*i),
                      (.003, s.rng.uniform(.044, .107), .008), 'black' if i else 'clay')
    s.emit('Extraction hood and order rail')


def light(s):
    # A warm strip across the pass, reflected fire under the wok and a
    # cool cross-light on the tile keep the hands readable in silhouette.
    y = s.stove_y
    s.light('Cooking line', (3.53, y-.17, 2.42), 'ffbf79', 61, 1.67, (4.136, y, 1.04))
    s.light('Backsplash', (5.42, y+.014, 2.139), '4ae5fb', 32, 1.54, (5.988, y-.3, 1.54))
    for j in (-1, 1):
        s.light('Paper shade', (3.406, j*1.932, 1.916), 'ff9950' if j==-1 else s.tint,
                33 if j==-1 else 42, .32)
