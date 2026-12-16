"""Backlit vapor. Native shape keys advect soft-edged strands up from the food."""
from math import cos, sin, tau, exp
import bpy


def vapor_material(k):
    name = 'Food | steam · scattered amber light'
    if m := bpy.data.materials.get(name):
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.diffuse_color = (.96, .77, .62, .13)
    t = m.node_tree
    t.nodes.clear()

    def node(type_name, x, y):
        n = t.nodes.new(type_name)
        n.location = (x, y)
        return n

    # The vapor adds light without turning a camera ray opaque. A nodal
    # transparent mix would sample hard black holes at single-digit samples.
    density = node('ShaderNodeAttribute', -520, -20)
    density.attribute_name = 'Mist'
    emission = node('ShaderNodeEmission', -280, -20)
    emission.inputs[0].default_value = (*k.rgb('ffeada'), 1)
    t.links.new(density.outputs['Fac'], emission.inputs['Strength'])
    transparent = node('ShaderNodeBsdfTransparent', -280, 150)
    light = node('ShaderNodeAddShader', -30, 80)
    t.links.new(transparent.outputs[0], light.inputs[0])
    t.links.new(emission.outputs[0], light.inputs[1])
    out = node('ShaderNodeOutputMaterial', 180, 80)
    t.links.new(light.outputs[0], out.inputs[0])
    return m


def steam(s, origin, size, number, index):
    k = s.k
    small = number == 1
    rows, cols = (21, 8) if small else (36, 10)
    theta = .4 if s.side < 0 else 1.02
    width_axis = (-s.side*sin(theta), cos(theta), 0)
    period = (61 + (s.seed + index*7) % 21) if small else (86 + s.seed % 29)
    seed = (s.seed + 31*index) * 2.17
    weights, fs = [], []
    basis, cos1, sin1, cos2, sin2 = [], [], [], [], []

    for strand in range(number):
        offset = (strand-(number-1)/2)*.135
        phase = seed + strand*2.23
        height = 1.06 + .15*sin(phase)
        head = .16 if strand%2 else -.145
        for row in range(rows+1):
            u = row/rows
            z = height*u
            drift = head*u*u + offset + .025*sin(phase+u*6)
            wave = .021 + .147*u
            curl = 11.4*u+1.8*u*u-phase
            amp = (.026+u*.144)*(.92+.21*sin(u*13+phase))
            for col in range(cols+1):
                v = 2*col/cols - 1
                # At each height, the four harmonic targets are orthogonal
                # sine/cosine displacement fields. Their influence keys slide
                # the ridges upward without any jumps or frame callbacks.
                base_x = drift+v*amp
                d = -.06*strand + .06*sin(u*5+phase)
                def point(w, back, h):
                    return (size*(w*width_axis[0] + back*cos(theta)),
                            size*(w*width_axis[1] + back*s.side*sin(theta)), size*h)
                basis.append(point(base_x, d, z))
                a = wave + v*amp*.27
                cos1.append(point(base_x+a*sin(curl), d+.033*u*cos(curl), z+.027*u*sin(curl)))
                sin1.append(point(base_x-a*cos(curl), d+.033*u*sin(curl), z-.027*u*cos(curl)))
                cos2.append(point(base_x+.28*a*cos(curl*1.76), d, z+.013*u*sin(2*curl)))
                sin2.append(point(base_x+.28*a*sin(curl*1.76), d, z-.013*u*cos(2*curl)))
                opacity = (.165 if strand < 2 else .085) * (1 if not small else .61)
                mask = max(0, 1-v*v)**2.65
                weights.append(opacity*mask*(1-u)**1.45*(1-exp(-32*u))*
                               (.85+.15*cos(18*u+phase)))
                if row and col:
                    j = len(basis)-1
                    fs.append((j-cols-2, j-cols-1, j, j-1))

    o = k.mesh(s.tag + ('Soup mist %d' % index if small else 'Thermal plumes'),
               basis, fs, vapor_material(k), s.world(origin))
    o.visible_shadow = o.visible_diffuse = o.visible_glossy = o.visible_transmission = False
    o.data.attributes.new(name='Mist', type='FLOAT', domain='POINT').data.foreach_set('value', weights)
    o.shape_key_add(name='Still air')
    for name, coords, fn, harmonic in [('Rise', cos1, cos, 1), ('Spread', sin1, sin, 1),
                                        ('Fold', cos2, cos, 2), ('Eddy', sin2, sin, 2)]:
        kb = o.shape_key_add(name=name)
        kb.slider_min = -1
        kb.data.foreach_set('co', [a for p in coords for a in p])
        for j in range(13):
            kb.value = fn(tau*j/12)
            kb.keyframe_insert(data_path='value', frame=1+period*j/(12*harmonic))
    k.cycles(o.data.shape_keys)


def vapor(s):
    x, y, _ = s.wok
    steam(s, (x, y, s.surface+.008), .94 if s.key == 'W2' else .78, 3, 0)
    for i, p in enumerate(s.seats):
        steam(s, p, .34, 1, i+1)
