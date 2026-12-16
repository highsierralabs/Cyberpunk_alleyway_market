"""Mercury Lane street kitchens. All scenery and motion are native Blender data."""
from .workshop import Shop
from . import kitchen, fixtures, steam, canvas, specials


# Name, specialty, shop mark, canopy, neon and menu.
HOUSES = {
    'W1': ('LUCKY FOLD', 'DUMPLINGS', 'pouch', 'a73135', 'ffb33b',
           ('PRAWN', 'PORK', 'CHIVE')),
    'W2': ('RED WAKE', 'WOK', 'pepper', '992740', 'ff6640',
           ('CHILLI PRAWN', 'BLACK BEAN', 'GINGER BEEF')),
    'W4': ('BLUE LILY', 'TEA', 'teapot', '174a64', '6af4b6',
           ('PEARL', 'MINT', 'JASMINE')),
    'W5': ('THREAD', 'NOODLES', 'bowl', '913243', 'ffb73f',
           ('PLUM PORK', 'MISO', 'YAKI')),
    'W7': ('FIN & FIRE', 'GRILL', 'fish', '235556', 'ff9741',
           ('MACKEREL', 'PRAWN', 'SQUID')),
    'E2': ('MOON BOWL', 'RAMEN', 'moon', '244979', 'ffc75f',
           ('SOFT EGG', 'ROAST PORK', 'BLACK GARLIC')),
    'E3': ('EMBER', 'GRILL', 'fire', '8e2937', 'fa6950',
           ('HOT RIBS', 'ONION', 'MELT')),
    'E6': ('KOI STICKS', 'SKEWERS', 'kebab', '553a73', 'ff8c42',
           ('PEPPER', 'BEEF', 'TAMARI')),
    'E7': ('ICE FEVER', 'SODA', 'ice', '196d73', '55e3ea',
           ('CITRUS', 'LITCHI', 'LIME')),
}


def build(k):
    block = k.contract('block')
    for bay in block['bays']:
        if bay['owner'] != 'food':
            continue
        s = Shop(k, block, bay, HOUSES[bay['id']])
        fixtures.counter(s)
        fixtures.back(s)
        fixtures.wall_stock(s)
        fixtures.hood(s)
        kitchen.burner(s)
        kitchen.hot_food(s)
        kitchen.service(s)
        canvas.roof(s)
        canvas.marquee(s)
        canvas.hanging(s)
        specials.furnish(s)
        steam.vapor(s)
        fixtures.light(s)
