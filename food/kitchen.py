"""Hot line, table service and individual garnishes."""
from math import cos, sin, tau, pi, sqrt
from mathutils import Euler, Vector

def burner(s):
    x, y, center = s.wok
    p = (x, y, center)
    r = s.radius
    s.box((x-.065, y, .979), (.79, .89, .048), 'iron')
    for i in (-1, 1):
        s.rod((3.415, y+i*.354, .956), (3.366, y+i*.354, .956), .046, 'steel', 12)
        s.rod((3.365, y+i*.354, .956), (3.354, y+i*.354, .956), .038, 'iron', 12)
        s.box((3.352, y+i*.354, .982), (.008, .008, .025), 'tube')
    s.lathe((x, y, 1), [(.313, .001), (.324, .016), (.301, .043), (.243, .046)], 'iron', 24)
    s.ring((x, y, 1.035), .303, .011, 'copper', 24)
    s.ring((x, y, 1.047), .276, .012, 'gas', 32)
    s.ring((x, y, 1.06), .25, .015, 'flare', 32)
    s.emit('Hot plate and gas manifold')
    for j in range(24):
        a = j*tau/24
        flare = s.rng.uniform(.044, .086)
        base = (x+.278*cos(a), y+.278*sin(a), 1.045)
        tip = (x+.31*cos(a+.024), y+.31*sin(a+.024), 1.045+flare)
        s.rod(base, tip, .019, 'coals' if j%4 == 0 else 'flare', 5, .002)
        s.disk((base[0], base[1], 1.058), .022, .028, 'gas', 6, .012)
    jets = s.emit('Dancing flame tips')
    jets.shape_key_add(name='Pilot')
    for i, name in enumerate(('Draft', 'Return')):
        key = jets.shape_key_add(name=name)
        for j, point in enumerate(key.data):
            amplitude = max(0, point.co.z - 1.072)
            angle = (j//22)*2.7 + i*3.4
            point.co.z += amplitude*.37*sin(angle)
            point.co.y += amplitude*.19*cos(angle)
        for j in range(7):
            key.value = .5+.5*cos(j*tau/6 + i*pi*.74)
            key.keyframe_insert('value', frame=1+j*(2+i+s.seed%3*.125))
    s.k.cycles(jets.data.shape_keys)
    for j in range(0, 24, 6):
        a = j*tau/24
        s.box((x+.252*cos(a), y+.252*sin(a), 1.06), (.133, .046, .049), 'iron', (0, 0, a))
    s.lathe(p, [(.104, -.062), (.185, -.044), (.238, -.018), (.283, .013),
                (.317, .054), (r, .094), (r-.01, .096), (.301, .052),
                (.26, .01), (.176, -.032), (.09, -.045)], 'iron', 32)
    s.ring((x, y, center+.094), r-.003, .007, 'steel', 32)
    s.ring((x, y, center+.07), r-.015, .003, 'brass', 32)
    # Handle is registered with the off-hand grip at 4.11, y+.47, 1.25.
    def at(t):
        return (4.11+.47*t, y+.47+t, 1.25+.23*t)
    s.rod((x+.141, y+.299, 1.174), at(-.088), .034, 'steel', 10, .018)
    s.rod((x+.118, y+.284, 1.166), (x+.146, y+.314, 1.182), .034, 'brass', 10)
    s.rod(at(-.101), at(.10), .026, 'cedar', 10)
    for t in (-.1, .09):
        s.rod(at(t), at(t+.011), .027, 'brass', 10)
    # Opposite loop, riveted into the outer lip.
    s.tube([(x-.09, y-.313, 1.18), (x-.086, y-.39, 1.215),
            (x-.069, y-.414, 1.225), (x+.07, y-.414, 1.225),
            (x+.09, y-.39, 1.215), (x+.09, y-.313, 1.18)], .013, 'steel')
    for dx in (-.088, .088):
        s.disk((x+dx, y-.317, 1.185), .019, .015, 'tin', 8)
    fire = s.light('Hob glow', (x-.337, y-.016, 1.093), 'ff5213', 4.2, .15)
    period = 29 + s.seed % 11
    for i, mult in enumerate((1., .82, 1.09, .94, 1.04, .89, 1.)):
        fire.data.energy = 4.2 * mult
        fire.data.keyframe_insert('energy', frame=1 + i*period/6)
    s.k.cycles(fire.data)
    s.emit('Cast iron and blue gas')


def dumpling(s, p, rad, yaw=0):
    x, y, z = p
    s.lathe(p, [(rad*.65, 0), (rad, rad*.32), (rad*.93, rad*.74), (rad*.58, rad*1.15),
                (rad*.2, rad*1.3)], 'tofu', 10)
    for i in range(6):
        a = yaw+i*tau/6
        s.rod((x+.88*rad*cos(a), y+.88*rad*sin(a), z+.72*rad),
              (x+.16*rad*cos(a+.45), y+.16*rad*sin(a+.45), z+1.36*rad),
              rad*.13, 'pith', 5, rad*.095)
    s.disk((x, y, z+rad*1.33), rad*.16, rad*.11, 'scallion', 7)


def noodles(s, p, radius, count=6, thick=.003):
    x, y, z = p
    for i in range(count):
        a = s.rng.random()*tau
        c, t = cos(a), sin(a)
        length = s.rng.uniform(.55, .85)*radius
        skew = s.rng.uniform(-.26, .26)*radius
        curve = []
        for j in range(21):
            u = (j-10)/10
            v = skew + radius*(.17*cos(6.6*u+a) + .085*cos(10*u-a))
            curve.append((x+c*u*length-t*v, y+t*u*length+c*v, z+thick*(.9*cos(8*u-a)+i*.17)))
        s.tube(curve, thick, 'vermicelli' if i%3 else 'tofu', 5)


def egg(s, p, radius, tilt):
    # Marinated egg with a cut, slightly sunken yolk and glossy catchlight.
    r = radius
    rot = Euler(tilt).to_matrix()
    def local(dx, dy, dz):
        return Vector(p) + rot @ Vector((r*dx, r*dy, r*dz))
    s.lathe(p, [(.25*r, -.7*r), (.75*r, -.52*r), (.96*r, -.2*r), (r, 0),
                (.92*r, .1*r)], 'pith', 12, tilt=tilt)
    s.disk(local(.09, .015, .1), r*.62, r*.12, 'amber', 12, r*.55, tilt)
    s.disk(local(.09, .015, .18), r*.53, r*.07, 'honey', 12, .48*r, tilt)
    s.disk(local(-.14, .21, .224), r*.1, r*.012, 'tofu', 7, tilt=tilt)


def spring_onions(s, p, extent, amount, radius):
    x, y, z = p
    for i in range(amount):
        a = tau*s.rng.random()
        r = extent*sqrt(s.rng.random())
        point = (x+cos(a)*r, y+sin(a)*r, z+radius*s.rng.random())
        tilt = (s.rng.uniform(-.6, .6), s.rng.uniform(-.6, .6), a)
        s.ring(point, radius, radius*.31, 'scallion' if i%3 else 'bok choy', 7, tilt)


def prawn(s, p, yaw, r):
    x, y, z = p
    # Folded tail, curled back and bands of pink shell.
    for j in range(8):
        a = yaw + .55*j
        mid = (x+cos(a)*r, y+sin(a)*r, z+sin(j*.44)*r*.45)
        rr = (.48-j*.031)*r
        s.disk(mid, rr, r*.61, 'shrimp' if j%3 else 'fat', 7, rr*.85, (pi/2, 0, a))
    a = yaw + 4.1
    s.rod((x+cos(a)*r, y+sin(a)*r, z),
          (x+cos(a+.57)*r*1.4, y+sin(a+.57)*r*1.4, z+r*.44),
          .11*r, 'chili', 5, r*.4)


def hot_food(s):
    x, y, _ = s.wok
    z = s.surface
    soup = s.key in ('W4', 'E2', 'E7')
    s.disk((x, y, z-.009), .283, .018, 'miso' if not soup else 'amber', 32, .304)
    if s.key == 'W1':
        for i in range(10):
            r, a = (.107, i*tau/3) if i<3 else (.224, (i-3)*tau/7)
            dumpling(s, (x+r*cos(a), y+r*sin(a), z-.013), .063, a)
    elif s.key in ('E3', 'E6', 'W7'):
        for i in range(-2, 3):
            ys = y+i*.085
            s.rod((x-.3, ys, z+.024), (x+.25, ys+.085, z+.055), .0065, 'bamboo')
            for j in range(-2, 3):
                s.box((x+j*.076, ys+.04+j*.013, z+.039),
                      (.072, .064, .05), ['pork','chili','shrimp','bok choy','pork'][j],
                      (i*.26, j*.17, .15))
    elif s.key in ('W4', 'E7'):
        for i in range(7):
            a, r = tau*i/7, .194
            p = (x+r*cos(a), y+r*sin(a), z)
            s.disk(p, .063, .014, 'lemon', 12)
            s.disk((p[0], p[1], z+.008), .052, .005, 'honey', 12)
            for j in range(5):
                s.box((p[0], p[1], z+.011), (.003, .107, .002), 'tofu', (0, 0, j*pi/5))
    else:
        noodles(s, (x, y, z+.002), .288, 10, .0062)
        for i in range(43):
            a = i*2.4
            r = .254*sqrt(s.rng.random())
            p = (x+r*cos(a), y+r*sin(a), z+s.rng.uniform(.001, .022))
            if i%7 == 0:
                s.box(p, (.045, .041, .031), 'tofu', (.08, a*.21, -a))
            elif i%4 == 0:
                s.ring(p, .017, .0068, 'chili', 9, (a, .3, .3))
            else:
                s.box(p, (.017, .06, .016), ('bok choy', 'scallion', 'chili', 'honey')[i%4],
                      (s.rng.uniform(-.42, .43), .22, -a))
        if s.key == 'W2':
            for i in range(4):
                a = i*pi/2+.2
                prawn(s, (x+.187*cos(a), y+.187*sin(a), z+.027), a, .039)
        else:
            egg(s, (x-.073, y-.078, z+.023), .055, (.21, -.33, .2))
        spring_onions(s, (x, y, z+.024), .2, 17, .009)
    for _ in range(35):
        a, r = tau*s.rng.random(), s.rng.uniform(.16, .28)
        s.disk((x+cos(a)*r, y+sin(a)*r, z+.002), s.rng.uniform(.002, .009), .004, 'honey', 6)
    s.emit('Sizzling ' + s.bay['type'])


def bowl(s, p, flavor=0):
    x, y, z = p
    glaze = ('indigo', 'clay', 'teal')[flavor%3]
    s.disk((x, y, z-.13), .077, .01, glaze, 20)
    s.lathe(p, [(.073, -.127), (.103, -.109), (.13, -.082), (.154, -.029),
                (.158, -.006), (.155, 0), (.148, 0), (.143, -.023),
                (.12, -.074), (.077, -.104)], 'porcelain', 24)
    s.lathe(p, [(.105, -.107), (.132, -.081), (.145, -.053)], glaze, 24, False)
    for r, zz, width, mat in ((.155, -.019, .0024, glaze), (.158, -.006, .0027, 'brass'),
                             (.15, -.039, .002, glaze), (.127, -.088, .0025, 'brass')):
        s.ring((x, y, z+zz), r, width, mat, 24)
    for i in range(16):
        a = tau*i/16
        s.box((x+.137*cos(a), y+.137*sin(a), z-.071), (.003, .013, .013),
              'paper', (pi/4, .437, a))
    s.disk((x, y, z-.03), .136, .021, 'miso', 24, .144)
    noodles(s, (x, y, z-.016), .143, 8, .0038)
    # The central chopstick path remains clear. Nori stands on the far side.
    for i in (-1, 1):
        s.box((x+.108, y+i*.032, z+.029), (.003, .068, .102),
              'nori', (.21*i, .23, i*.29))
        for j in range(4):
            s.box((x+.108+.002*j, y+i*.032+.008*j, z+.033+j*.011),
                  (.004, .027, .0028), 'jade', (.27*i, .22, i*.29))
    egg(s, (x-.034, y-.066, z+.002), .044, (.41, -.35, .22))
    for j in range(2):
        q = (x-.053+j*.05, y+.052+j*.013, z-.003+j*.009)
        rot = (-.14, -.23, .1)
        s.disk(q, .044, .012, 'pork', 11, tilt=rot)
        s.ring((q[0]-.001, q[1], q[2]+.006), .034, .004, 'fat', 13, rot)
        s.ring((q[0]-.001, q[1], q[2]+.007), .017, .002, 'shrimp', 10, rot)
    spring_onions(s, (x+.048, y-.041, z-.001), .039, 15, .0063)
    s.emit('Bowl %d · soft egg and rolled pork' % (flavor+1))


def crock(s, x, y, z):
    s.lathe((x, y, z), [(.044, 0), (.049, .015), (.055, .129),
              (.057, .136), (.051, .137), (.046, .114)], 'clay', 12)
    s.ring((x, y, z+.126), .055, .003, 'bamboo', 12)
    for j in range(13):
        a = j*2.4
        r = .03*sqrt(j/13)
        h = s.rng.uniform(.218, .28)
        s.rod((x+r*cos(a), y+r*sin(a), z+.02), (x+2.08*r*cos(a), y+2.08*r*sin(a), z+h),
              .0027, 'bamboo' if j%4 else 'black', 5, .0046)


def bottle(s, x, y, z, i, height=None):
    h = height or s.rng.uniform(.19, .31)
    r = h*.185
    body = ('ruby', 'jade', 'amber', 'indigo', 'clay', 'teal')[i%6]
    wrap = ('paper', 'honey', 'chalk', 'stripe')[i%4]
    s.lathe((x, y, z), [(r*.87, 0), (r, h*.04), (r, h*.64), (r*.82, h*.7),
                (r*.39, h*.78), (r*.37, h*.98)], body, 10)
    s.disk((x, y, z+.965*h), .46*r, .10*h, 'brass' if i%3 else 'chili', 10)
    s.disk((x, y, z+.38*h), 1.012*r, .315*h, wrap, 10)
    s.disk((x, y, z+.26*h), 1.025*r, .019*h, body, 10)
    s.disk((x-r, y, z+.414*h), .55*r, .005, body, 8, tilt=(0, pi/2, 0))
    s.box((x-r-.003, y, z+.414*h), (.003, .42*r, .42*r), wrap, (pi/4, 0, 0))


def stool(s, y, i):
    x, h = s.place['customer_x'], s.place['stool_height']
    for a in [pi*(j+.5)/2 for j in range(4)]:
        s.rod((x+.183*cos(a), y+.183*sin(a), .013),
              (x+.132*cos(a), y+.132*sin(a), h-.068), .017, 'steel')
        s.disk((x+.183*cos(a), y+.183*sin(a), .015), .023, .03, 'black', 8)
    s.ring((x, y, .21), .165, .013, 'brass', 12)
    s.disk((x, y, h-.067), .198, .034, 'cedar', 16)
    s.ring((x, y, h-.056), .193, .009, 'brass', 16)
    s.lathe((x, y, h), [(.193, -.048), (.211, -.035), (.21, -.013), (.19, 0)],
            'clay' if i%2 else 'cloth', 16)


def service(s):
    z = s.place['counter_top']
    for i, (x, y, rim_z) in enumerate(s.seats):
        stool(s, y, i)
        s.box((x+.023, y, z+.001), (.45, .65, .002), 'port')
        for dy in (-.29, .29):
            s.box((x+.023, y+dy, z+.0023), (.445, .008, .0006), 'stripe')
        s.lathe((x+.063, y-.258, z+.002), [(.031, 0), (.047, .097), (.041, .105),
                (.039, .099), (.036, .055)], 'teal', 12)
        s.disk((x+.063, y-.258, z+.094), .039, .002, 'amber')
        s.emit('Place setting %d' % (i+1))
        bowl(s, (x, y, rim_z), i)
    for j in (-1, 1):
        y = j*(.76 if s.key!='E2' else 2.04)
        crock(s, 3.728, y, z)
        for i in range(3):
            bottle(s, 3.90+i*.029, y+j*.132*(i-1), z, i, [.229, .196, .251][i])
        s.disk((3.532, y, z+.036), .054, .072, 'indigo')
        s.disk((3.532, y, z+.076), .059, .011, 'brass')
        s.disk((3.532, y, z+.093), .017, .024, 'black')
        s.rod((3.524, y+.037, z+.056), (3.48, y+.109, z+.116), .005, 'bamboo')
    s.emit('Chopstick pots and table condiments')
