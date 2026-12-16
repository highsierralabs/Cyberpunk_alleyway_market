"""House marks and a local set of invented counter shorthand, drawn in tiles."""

ICONS = {
    'pouch': (
        '  #  #  #  ',
        '   #####   ',
        '    ###    ',
        '   ## ##   ',
        '  ## # ##  ',
        ' ##  #  ## ',
        '##       ##',
        '#   # #   #',
        '##       ##',
        ' ######### ',
    ),
    'pepper': (
        '       ### ',
        '       #   ',
        '     ####  ',
        '    ##  ## ',
        '    #  ### ',
        '   ## #### ',
        '   ######  ',
        '# ######   ',
        '######     ',
        ' ###       ',
    ),
    'teapot': (
        '    ###    ',
        '  #######  ',
        '   #   #   ',
        '# #######  ',
        '###     ###',
        ' ##  #  # #',
        '  #     ###',
        '  ##   ##  ',
        '   #####   ',
        '   ## ##   ',
    ),
    'bowl': (
        '   #  #  # ',
        '  #  #  #  ',
        '   #  #  # ',
        '           ',
        '###########',
        '#         #',
        ' ##     ## ',
        '  #######  ',
        '   ## ##   ',
        '  #######  ',
    ),
    'fish': (
        '    ###    ',
        '  ####  #  ',
        ' ##  ### ##',
        '##       ##',
        '#  #  #  # ',
        '##    #  ##',
        ' ###  ## ##',
        '   #####   ',
        '    ##     ',
        '           ',
    ),
    'moon': (
        '   #####   ',
        '  ###      ',
        ' ###   #   ',
        ' ###  ###  ',
        '  ###  #   ',
        '   #####   ',
        '           ',
        '###########',
        ' ##     ## ',
        '   #####   ',
    ),
    'fire': (
        '     #     ',
        '     ##    ',
        '    ####   ',
        '  # ### #  ',
        ' ### ## ## ',
        ' ##  #  ## ',
        ' #   #   # ',
        ' ## ### ## ',
        '  #######  ',
        '    ###    ',
    ),
    'kebab': (
        '       #   ',
        '      # # #',
        '     #   # ',
        '    # # #  ',
        '   #   #   ',
        '  # # #    ',
        ' #   #     ',
        '  # #      ',
        '  ##       ',
        ' #         ',
    ),
    'ice': (
        '    #    # ',
        '   ###  #  ',
        '    #  #   ',
        ' ######### ',
        ' #   #   # ',
        '  # ### #  ',
        '  #   # #  ',
        '  # #   #  ',
        '   #   #   ',
        '   #####   ',
    ),
}
# Five by seven tile clusters derived from shop diagrams for bowl, fire,
# peppers, parcel, kettle, depth and surcharge. They do not transliterate text.
SEALS = [
    (14, 4, 31, 17, 14, 4, 10), (4, 22, 12, 5, 14, 10, 17),
    (12, 5, 30, 4, 14, 17, 14), (2, 15, 16, 23, 21, 23, 1),
    (13, 5, 29, 5, 29, 6, 9), (16, 11, 5, 31, 5, 7, 9),
    (31, 5, 29, 1, 29, 21, 31), (2, 15, 10, 31, 4, 14, 17),
    (17, 31, 5, 21, 7, 29, 4), (5, 23, 13, 21, 29, 5, 11),
]


def stamp(s, key, p, pitch, mat, side=False, raised=.005):
    if isinstance(key, int):
        rows = [''.join('#' if n & 1<<i else ' ' for i in range(4, -1, -1))
                for n in SEALS[key % len(SEALS)]]
    else:
        rows = ICONS[key]
    x, y, z = p
    for i, row in enumerate(rows):
        j = 0
        while j<len(row):
            if row[j] == ' ':
                j += 1
                continue
            end = j+1
            while end < len(row) and row[end] == '#':
                end += 1
            h = z + ((len(rows)-1)/2-i)*pitch
            dx = (end+j-len(row))*pitch/2
            if side:
                s.box((x+s.side*dx, y, h), ((end-j)*pitch, raised, pitch), mat)
            else:
                s.box((x, y+s.face*dx, h), (raised, (end-j)*pitch, pitch), mat)
            j = end
