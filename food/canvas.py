"""Cut and stitched awnings, rooftop vents, enamel signs and paper lights."""
from math import tau, pi, sin, cos, atan
from .marks import stamp, ICONS


def roof(s):
    # The face of the valance is recessed 2 cm from the canopy envelope.
    u = s.place['canopy_front']+.036
    back = 6.334
    z0 = 2.879 + (s.seed%4)*.048
    pitch = .128 + (s.seed%3)*.023
    panels = (13, 15, 17)[s.seed%3]
    width = 6.402/panels
    length = back-u
    def top(x):
        return z0+(x-u)*pitch
    def slope(a, b, y, w, offset, mat):
        s.quad([(a, y-w/2, top(a)+offset), (b, y-w/2, top(b)+offset),
                (b, y+w/2, top(b)+offset), (a, y+w/2, top(a)+offset)], mat)
    s.box(((u+back)/2, 0, top((u+back)/2)-.036),
          (length*(1+pitch*pitch)**.5, 6.422, .069), 'cloth', (0, -atan(pitch), 0))
    for j in range(panels):
        y = -3.201+width*(j+.5)
        # Distinct dye patterns by bay, split gores, rolled seams, double piping.
        repeat = (2, 4, 5, 3)[s.seed%4]
        mat = 'cloth' if j%repeat else 'stripe'
        if mat == 'stripe':
            inset = .024 if repeat == 2 else .007
            slope(u, back, y, width-2*inset, .003, 'stripe')
        if s.seed%3 == 0 or j%3 == 1:
            slope(u+.022, back-.011, y-.38*width, .027, .006, 'paper')
        s.rod((u, y-width/2, top(u)+.003), (back, y-width/2, top(back)+.003), .011, 'cedar', 5)
        # A small polygonal scallop and a sewn hem, with occasional dive cuts.
        edge = []
        for i in range(9):
            t = i/8-.5
            h = (.116 if s.seed%2 else .084)*max(0, 1-4*t*t)**.5
            edge.append((u-.008, y+t*width, z0-.153-h))
        s.quad([(u-.008, y-width/2, z0), *edge, (u-.008, y+width/2, z0)], mat)
        s.tube(edge, .012, 'bamboo' if mat=='stripe' else 'stripe', 5)
        s.disk((u-.015, y, z0-.057), .015, .013, 'brass', 7, tilt=(0, pi/2, 0))
    # A few patched holes, each with its own stitch line and no floating trim.
    for _ in range(4):
        x, t = s.rng.uniform(3.26, 5.36), s.rng.uniform(-2.9, 2.9)
        size = s.rng.uniform(.145, .292)
        slope(x, x+size, t, size*.83, .014, 'cedar')
        for j in range(3):
            a = x+size*(.2+j*.27)
            slope(a, a+.015, t-size*.39, .062, .019, 'bamboo')
    for y in (-3.194, 3.194, -1.563, 1.563):
        s.rod((u, y, top(u)-.086), (6.318, y, top(6.318)-.086), .027, 'iron')
    for x in (u+.048, 3.339, 6.105):
        s.rod((x, -3.248, top(x)-.124), (x, 3.248, top(x)-.124), .041, 'steel', 8)
    for y in (-3.116, 3.116):
        s.rod((3.36, y, 2.37), (u+.054, y, top(u)-.135), .027, 'brass')
    # Split curtains extend just below the scallops at some family kitchens.
    # Work from small, shared cross sections so the cloth catches edge light.
    if s.key in ('W1', 'E2', 'W4', 'W7'):
        number = 7 if s.key == 'E2' else 5
        for i in range(number):
            y = (i-(number-1)/2)*.557
            floor = 2.487+.047*sin(s.seed+i*1.3)
            floor = max(2.46, floor)
            x = u+.16
            for j in range(6):
                t, b = y-.267+j*.089, y-.267+(j+1)*.089
                def drape(q, lower):
                    return (x+.022*cos(28*(q-y))+(.018 if lower else 0), q,
                            floor+.012*cos(17*(q-y)) if lower else z0-.049)
                s.quad([drape(t, False), drape(t, True), drape(b, True), drape(b, False)],
                       'cloth' if i%3!=1 else 'port')
            s.box((x-.01, y, floor+.044), (.011, .49, .016), 'stripe')
            stamp(s, s.seed+i, (x-.027, y, (floor+z0-.113)/2), .029, 'paper')
    # Painted side flaps. Their hems stay above 2.45 m.
    for sign in (-1, 1):
        for j in range(5):
            x = 3.19+j*.596
            floor = 2.46 + .044*((j+s.seed)%3)
            ceiling = top(x)-.046
            y = 3.21*sign
            for i in range(5):
                a, b = x-.284+i*.1136, x-.284+(i+1)*.1136
                def panel(t, z):
                    return (t, y+.016*cos((t-x)*17.8), z)
                s.quad([panel(a, floor), panel(b, floor), panel(b, top(b)-.032),
                        panel(a, top(a)-.032)], 'cloth' if j%3 else 'port')
            s.box((x, y+.02*sign, floor+.058), (.564, .014, .016), 'stripe')
            if sign == -1:
                stamp(s, s.seed+j, (x, y-.021, (floor+ceiling)/2+.021), .038, 'paper', True)
    # Roof vent sits on a flashed base. Height capped by the cornice.
    x, y = 5.411, s.stove_y
    z = top(x)
    s.box((x, y, z+.034), (.856, .881, .153), 'iron', (0, -atan(pitch), 0))
    s.lathe((x, y, z), [(.336, .083), (.27, .178), (.238, .2), (.238, .426)], 'steel', 12)
    for zz in (.201, .352, .433):
        s.ring((x, y, z+zz), .239, .016, 'brass', 12)
    s.disk((x, y, z+.51), .238, .125, 'port')
    for i in range(8):
        a = tau*i/8
        s.rod((x+.238*cos(a), y+.238*sin(a), z+.42),
              (x+.238*cos(a), y+.238*sin(a), z+.57), .013, 'steel')
    s.disk((x, y, z+.588), .339, .09, 'iron', 12, .202)
    s.ring((x, y, z+.552), .33, .014, 'tin', 12)
    s.emit('Canvas, scallops and vent stack')


def outline(w, h, radius, skew=0):
    points = []
    for i, (a, b) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        for j in range(5):
            theta = (i+j/4)*pi/2
            z = b*(h/2-radius)+radius*sin(theta)
            points.append((a*(w/2-radius)+radius*cos(theta)+z*skew, z))
    return points


def cabinet(s, x, y, z, w, h, radius, skew, mat):
    ring = outline(w, h, radius, skew)
    n = len(ring)
    vertices = [(x+d, y+t, z+v) for d in (-.086, .086) for t,v in ring]
    faces = [tuple(range(n-1,-1,-1)), tuple(range(n, n*2))]
    faces += [(i, (i+1)%n, (i+1)%n+n, n+i) for i in range(n)]
    s.shape(vertices, faces, mat)
    for diff, r, wire, color in ((.039, .019, .019, 'neon'), (.107, .048, .008, 'brass')):
        points = outline(w-diff, h-diff, max(.018, radius-r), skew)
        s.tube([(x-.094, y+t, z+v) for t,v in points], wire, color, 7, True)


def marquee(s):
    direction = s.face
    y = direction * ((s.seed%5)-2)*.18
    h = 3.596 + (s.seed%3)*.075
    w = 3.548 + .085*len(s.name)
    x = 3.113
    for t in (y-w*.382, y+w*.382):
        s.box((x+.123, t, 3.167), (.091, .076, .793), 'steel')
        s.rod((x+.1, t, h+.18), (x+.91, t, 3.074), .034, 'brass')
    center = y+direction*.405
    mark_y = y-direction*(w/2-.453)
    if s.key in ('W5', 'E6'):
        # Individually hung lightboxes with one letter each.
        letters = s.name.replace(' ', '')
        span = (w-.89)/len(letters)
        s.box((x+.071, y, h-.198), (.094, w, .071), 'iron')
        s.box((x+.071, y, h+.259), (.094, w, .071), 'iron')
        for j, letter in enumerate(letters):
            t = center+direction*(j-(len(letters)-1)/2)*span
            top = h+.064+.048*cos(j*.93)
            s.box((x, t, top), (.167, span-.027, .608), 'cloth' if j%2 else 'indigo')
            s.box((x-.09, t, top+.284), (.026, span-.046, .026), 'tube')
            s.sign(letter, (x-.093, t, top), span*1.02, 'neon', depth=.009)
        s.box((x, center, h-.335), (.13, w-1.17, .189), 'port')
        s.sign('   '.join(s.kind), (x-.073, center, h-.34), .148, 'tube')
    else:
        skew = direction*.48 if s.key in ('W2','E3') else 0
        radius = .359 if s.key in ('W4','E7') else .071
        cabinet(s, x, y, h, w, .788, radius, skew,
                'indigo' if s.key in ('W4', 'E2', 'E7') else 'port')
        size = min(.508, 4.12/len(s.name))
        s.sign(s.name, (x-.109, center, h+.083), size, 'neon', depth=.011)
        s.sign('   '.join(s.kind), (x-.109, center, h-.202), .135, 'tube')
        inside, outside = .102*len(s.kind)+.107, w/2-.693
        for sign in (-1, 1):
            s.box((x-.106, center+sign*(outside+inside)/2, h-.201),
                  (.022, outside-inside, .018), 'stripe')
        if s.key in ('W1', 'W7'):
            for sign in (-1, 1):
                t = y+sign*(w/2-.158)
                s.rod((x, t, h-.391), (x, t, h-.586), .019, 'brass')
                s.disk((x, t, h-.615), .05, .111, 'clay', 9, .022)
            s.rod((x, y-w/2-.119, h+.402), (x, y+w/2+.119, h+.402), .029, 'bamboo')
        elif skew:
            for j in range(3):
                t = y+direction*(w/2+.035+.092*j)
                s.rod((x, t-.151*direction, h-.319), (x, t+.151*direction, h+.319),
                      .024, 'neon' if j<2 else 'brass')
        elif s.key == 'E2':
            s.ring((x+.113, mark_y, h), .544, .025, 'neon', 24, (0, pi/2, 0))
        else:
            for i in range(-2, 3):
                t = y+direction*(w/2+.15-abs(i)*.06)
                s.rod((x, t, h+i*.113), (x, t+direction*(.31-.077*abs(i)), h+i*.113),
                      .028, 'neon' if i%2 else 'tube')
    s.disk((x-.132, mark_y, h), .456, .115, 'brass', 16, tilt=(0, pi/2, 0))
    s.disk((x-.201, mark_y, h), .433, .028, 'cloth', 16, tilt=(0, pi/2, 0))
    s.ring((x-.221, mark_y, h), .399, .021, 'tube', 24, (0, pi/2, 0))
    stamp(s, s.icon, (x-.23, mark_y, h), .05, 'tube', raised=.027)
    # Narrow cross-face reads in the oblique entrance view.
    x, y, z = 3.317, -2.965, 3.478
    s.box((x, y, z), (.826, .122, 1.284), 'port')
    s.box((x-.416, y, z), (.012, .018, 1.211), 'neon')
    for direction in (-1, 1):
        for xx in (-.377, .377):
            s.box((x+xx, y+.065*direction, z), (.023, .022, 1.246), 'neon')
        for zz in (-.609, .609):
            s.box((x, y+.065*direction, z+zz), (.773, .022, .023), 'neon')
        stamp(s, s.icon, (x, y+.072*direction, z+.21), .053, 'neon', True, .016)
        for i in range(3):
            stamp(s, s.seed+i, (x+(i-1)*.211, y+.074*direction, z-.325), .031, 'tube', True, .017)
    s.emit('Marquee and side blade')


def lantern(s, x, y, z, r, h, hang, color, symbol, street=False):
    # Pleated silk stretched over circular hoops. Wrap the dark motif around
    # the shade instead of floating a flat square in front of the cylinder.
    s.rod((x, y, z+h*.54), (x, y, hang), .011, 'black', 6)
    s.lathe((x, y, z), [(r*.6, -h*.5), (r*.85, -h*.443), (r, -h*.323),
            (r, h*.323), (r*.85, h*.443), (r*.6, h*.5)], color, 16)
    for sign in (-1, 1):
        s.disk((x, y, z+sign*h*.519), r*.615, h*.054, 'black', 16)
        s.ring((x, y, z+sign*h*.52), r*.618, r*.034, 'brass', 16)
    for i in range(-5, 6):
        k = abs(i)
        radius = r * (.899 if k==5 else .993)
        s.ring((x, y, z+h*i*.08), radius, r*(.031 if k>3 else .015),
               'clay' if k>3 else 'copper', 16)
    if not street:
        s.rod((x, y, z-h*.53), (x, y, z-h*.681), .007, 'brass')
        s.disk((x, y, z-h*.72), .018, .061, 'clay', 7, .007)
    rows = ICONS[symbol]
    pitch = r*.13
    for angle in ((pi, 1.5*pi) if street else (pi,)):
        for i, row in enumerate(rows):
            for j, char in enumerate(row):
                if char != '#':
                    continue
                # Slightly raised ink follows the pleats.
                a = angle + (j-5)*.139*s.side
                xx, yy = x+1.018*r*cos(a), y+1.018*r*sin(a)
                s.box((xx, yy, z+(4.5-i)*pitch), (.012, .143*r, pitch*1.01), 'black', (0, 0, a))


def hanging(s):
    for j in (-1, 1):
        y = j*1.932
        lantern(s, 3.406, y, 2.304+.024*(s.seed%4), .201, .586, 2.969,
                'tube' if j<0 else 'lamp', s.icon, j<0)
        lantern(s, 4.884, s.stove_y+j*1.097, 2.014, .154, .414, 2.894, 'lamp', s.icon)
        # Three little lights continue the rhythm into the corners.
        for q in (-1, 0, 1):
            x = 3.757+(q+1)*.45
            z = 2.239+.119*q*q
            s.rod((x, j*2.838, z), (x, j*2.838, 2.998), .008, 'iron')
            s.disk((x, j*2.838, z), .045, .068, 'brass', 10)
            s.lathe((x, j*2.838, z), [(.024, -.132), (.068, -.102), (.069, -.062),
                    (.04, -.03)], 'tube', 8)
    s.emit('Silk lanterns and festoons')
