"""Mercury Lane lens paths, practical fill and optical diffusion."""
import bpy
from math import cos, sin, pi, exp
from mathutils import Vector

def staging(i,x):
    # Normalized rack and dolly path. Each value includes the outgoing handles.
    u = .56*x + .44*(.5-.5*cos(pi*x))
    v = sin(pi*u)
    def L(a,b):return a+(b-a)*u
    def V(a,b):return Vector(a).lerp(Vector(b),u)
    if i==1:
        eye=V((-3.79,-12.37,.37),(-1.73,-12.07,2.18))+Vector((-.25*v,0,-.26*v))
        dest=V((-1.25,-3.27,.64),(.22,1.73,3.85))+Vector((.35*v,1.0*v,.44*v))
        return eye,dest,L(33,29)
    if i==2:
        eye=V((.17,-1.23,1.62),(-.95,7.4,1.74))+Vector((-.19*v,0,.23*v))
        dest=V((-.93,10.7,3.04),(.61,15.21,1.66))+Vector((-1.4*v,0,.43*v))
        return eye,dest,L(23,30)
    if i==3:
        a=L(-.656,.257)
        r=L(2.99,2.49)
        eye=Vector((-4.19+r*cos(a),15+r*sin(a),L(1.954,1.59)+.059*v))
        dest=V((-4.08,14.925,1.372),(-4.326,15.045,1.461))
        return eye,dest,L(40,42)
    if i==4:
        eye=V((3.39,13.861,1.643),(3.831,14.055,1.444))
        dest=V((3.072,15.158,1.268),(3.087,15.048,1.329))+Vector((-.115*v,0,.034*v))
        return eye,dest,L(30,35.45)
    if i==5:
        eye=V((-2.582,21.584,1.896),(-.695,22.491,1.937))
        dest=V((-3.633,22.547,1.126),(-3.666,24.016,1.344))
        return eye,dest,L(41,31)
    if i==6:
        eye=V((.97,30.497,1.737),(.448,32.694,1.882))
        dest=V((3.636,31.422,1.553),(3.706,32.841,1.407))
        return eye,dest,L(33.5,28)
    if i==7:
        a=L(.641,-.258)
        eye=Vector((-.55+3.74*sin(a),37-3.74*cos(a),L(1.288,1.818)))
        dest=V((-.536,37.16,1.291),(-.374,37.24,1.465))
        return eye,dest,L(33,30.5)
    if i==8:
        # Crane past the luminous bell and come over the vendors' shoulder.
        eye=V((-2.83,33.18,7.58),(-1.63,42.46,3.57))+Vector((1.854*v,0,3.217*v))
        dest=V((1.357,39.56,4.44),(-.491,47.87,1.36))+Vector((.135*v,0,-1.241*v))
        return eye,dest,L(25,31.8)
    if i==9:
        eye=V((.83,52.7,1.22),(-.256,55.51,2.06))
        dest=V((-.67,62.91,2.15),(.014,63.72,3.006))
        return eye,dest,L(25.2,25.95)
    u=(1-cos(pi*x))*.5
    u=(exp(.63*u)-1)/(exp(.63)-1)
    eye=V((.11,11.32,6.79),(0,-11.35,13.76))+Vector((.32*sin(pi*u),0,1.4*sin(pi*u)))
    dest=V((.12,25.65,3.211),(0,16.66,2.589))
    return eye,dest,L(38,25.5)


def local_lighting(k):
    k.group('Light | reflected shop windows')
    # Broad, skewed pools. Illuminate from below umbrella height without losing the shadows.
    for p,col,power,r,target in [
        ((-2.5,34.2,1.75),'ff9660',83,2.3,(-.3,37,1.28)),
        ((1.7,35.93,1.53),'56cfeb',38,1.91,(-.56,37.25,1.43)),
        ((.45,38.76,2.39),'ff6498',50,1.75,(-.7,37.36,1.63)),
        ((-2.15,8.29,2.12),'ff9a65',78,2.61,(.5,11.1,1.06)),
        ((2.28,10.05,1.64),'83d4ff',35,1.44,(.37,11.22,1.43)),
        ((-1.77,44.68,2.4),'ff884f',87,2.32,(-.87,47,1.07)),
        ((1.88,47.61,2.08),'76cdff',47,1.4,(-.58,47.24,1.4)),
        ((.39,56.8,2.2),'787fff',67,2.7,(-1.5,59.12,1.63)),
        ((2.45,57.9,1.86),'ee63c0',52,1.96,(1.2,59.6,1.24)),
        ((2.5,31.67,2.31),'ffaf7c',27,1.87,(4.41,32.25,1.45)),
        ((2.17,33.47,1.84),'82c7ff',21,1.11,(3.5,33.48,1.3)),
        ((-2.2,24.9,2.3),'5bfbf1',23,1.36,(-3.4,24.4,1.05)),
        ((-2,15.1,2.14),'ffb582',18,1.85,(-4.4,15,1.41)),
        ((3.64,14.66,1.91),'ffd596',8,.87,(2.78,15,1.32))]:
        k.light('Light | market bounce',p,col,power,r,target)


def grade(s):
    """Two scales of scatter. A narrow halo follows the tubes and a softer wash hits mist."""
    s.view_layers[0].use_pass_mist=True
    mist=s.world.mist_settings
    mist.start=9
    mist.depth=102
    mist.falloff='QUADRATIC'
    tree=bpy.data.node_groups.new('Mercury / rain diffusion','CompositorNodeTree')
    s.compositing_node_group=tree
    tree.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
    rl=tree.nodes.new('CompositorNodeRLayers')
    rl.location=(-1050,60)
    mix=tree.nodes.new('ShaderNodeMix')
    mix.data_type='RGBA'
    mix.location=(-630,60)
    tree.links.new(rl.outputs['Mist'],mix.inputs[0])
    tree.links.new(rl.outputs['Image'],mix.inputs[6])
    mix.inputs[7].default_value=(.021,.04,.118,1)
    image=mix.outputs[2]
    for i,(title,threshold,strength,size) in enumerate([
        ('Halation • edges',1.15,.48,.37),('Bloom • humidity',1.42,.26,.71)]):
        g=tree.nodes.new('CompositorNodeGlare')
        g.label=title
        g.location=(-330+260*i,60)
        for key,value in [('Type','Fog Glow'),('Quality','Low'),('Threshold',threshold),('Strength',strength),('Size',size),('Saturation',1.15)]:
            g.inputs[key].default_value=value
        tree.links.new(image,g.inputs['Image'])
        image=g.outputs['Image']
    out=tree.nodes.new('NodeGroupOutput')
    out.location=(215,60)
    tree.links.new(image,out.inputs[0])
    s.render.use_compositing=True
    s.cycles.denoising_use_gpu=True
