"""Mercury Lane cast. Each bay uses the same local frame, with -Y toward work."""
from math import pi
from mathutils import Vector
from .parts import Wardrobe
from .rig import Actor
from .actions import cooking, dining
from . import browsing, crowd, walk


# Hair silhouette, skin, hair colour, jacket, lining and light piping.
LOOKS = [
    ('knot','tan','hair','linen','teal','sun'),
    ('phones','peach','copper','teal','saffron','mint'),
    ('curly','umber','hair','mustard','marine','ice'),
    ('bob','cream','indigo','cherry','soda','rose'),
    ('crest','espresso','silver','marine','magenta','lilac'),
    ('cap','peach','plum','saffron','bottle','mint'),
    ('braids','umber','hair','soda','violet','sun'),
    ('twin','tan','algae','violet','berry','mint'),
    ('knot','cream','copper','storm','magenta','ice'),
    ('curly','peach','plum','bottle','melon','sun'),
    ('cap','espresso','hair','wax','cobalt','lilac'),
    ('phones','tan','silver','wine','jade','rose'),
    ('crest','tan','hair','magenta','saffron','mint'),
    ('bob','umber','orchid','marine','iris','ice'),
    ('braids','espresso','plum','berry','lime','sun'),
    ('twin','cream','hair','midnight','cherry','rose'),
    ('crest','peach','hair','linen','wine','ice'),
    ('curly','espresso','silver','storm','rust','sun'),
    ('bob','tan','berry','ultraviolet','marine','lilac'),
    ('knot','umber','hair','bottle','saffron','sun'),
    ('shield','peach','algae','cobalt','berry','mint'),
    ('cap','umber','hair','violet','lime','lilac'),
    ('shield','tan','copper','marine','soda','rose'),
    ('phones','espresso','plum','saffron','jet','ice'),
    ('bob','tan','plum','jade','linen','sun'),
    ('braids','umber','hair','iris','marine','lilac'),
    ('crest','cream','orchid','bottle','soda','mint'),
    ('twin','peach','plum','melon','cream knit','sun')
]


def market(w,block):
    cfg, contacts = block['bay'], block['contacts']
    wok, bar = contacts['W2'],contacts['E2']
    seat = cfg['stool_height']+.096
    cook_style = {'W2':0,'E2':5,'W1':9,'W4':13,'W5':16,'W7':19,'E3':8,'E6':4,'E7':7}
    for i, b in enumerate(block['bays']):
        side, y, name = b['side'],b['y'],b['id']
        w.k.group('Cast | '+name+' / '+b['type'])
        if b['owner'] == 'retail':
            browsing.stall(w,block,b,i,LOOKS)
            continue
        vendor_y = y+.72 if name=='E2' else y
        vendor = (side*cfg['vendor_x'],vendor_y)
        colors = LOOKS[cook_style[name]]
        a = Actor(w,name+' chef',vendor,-side*pi/2,colors,'cook',i+3,.925+.018*(i%3))
        contact = Vector((0,abs(wok['wok_center'][0])-cfg['vendor_x'],wok['wok_food_z']))
        # Handle rises toward +Y in world space. Reverse handedness on the east.
        grip = Vector((-side*.47,4.11-cfg['vendor_x'],1.25))
        cooking(a,contact,grip,side,101+(i*13)%35,i*31%89)
        if name in ('E2','W1','W5'):
            ys = bar['diners_y'] if name=='E2' else [y+cfg['stool_offsets_y'][-1]]
            for j,cy in enumerate(ys):
                style = [3,1,2][j] if name=='E2' else (14 if name=='W1' else 7)
                actor = Actor(w,name+' diner '+str(j+1),(side*cfg['customer_x'],cy),
                              side*pi/2,LOOKS[style],'eat',style,seat)
                bowl = Vector((0,cfg['customer_x']-bar['bowls_x'],bar['bowl_rim_z']))
                period, offset = [(138,36),(147,9),(171,84)][j] if name=='E2' else (136+i,15*i)
                dining(actor,bowl,1 if name=='E2' or name=='W1' else -1,period,offset,name=='W1')
        else:
            crowd.standing(w,b,i,LOOKS,cfg)


def build(k):
    w = Wardrobe(k)
    block = k.contract('block')
    market(w,block)
    crowd.groups(w,block,LOOKS)
    walk.commuters(w,k.contract('cut'),LOOKS)
