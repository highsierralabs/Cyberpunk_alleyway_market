"""Mercury Lane. Core shape helpers adapted from the authorized Koi House kit. All distances in metres, colours in sRGB hex."""
import bpy, math, json
from mathutils import Vector
from pathlib import Path
from math import pi, cos, sin
ROOT = Path(__file__).resolve().parents[1]
SC = bpy.context.scene
COL = None
def contract(key):
    return json.loads((ROOT/'contracts'/f'{key}.json').read_text(encoding='utf8'))
def group(name):
    global COL
    COL = bpy.data.collections.get(name)
    if not COL:
        COL = bpy.data.collections.new(name)
        SC.collection.children.link(COL)
    return COL
def rgb(c):
    if not isinstance(c,str): return tuple(c)[:3]
    return tuple(((x/255+.055)/1.055)**2.4 if x>10 else x/3294.6 for x in bytes.fromhex(c.lstrip('#')))
def mat(name,c,rough=.46,metal=0,emit=0,pixel=0,alpha=1):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    rgba=(*rgb(c),1)
    m.diffuse_color=rgba
    t=m.node_tree
    def node(kind,x,y):
        n=t.nodes.new(kind)
        n.location=(x,y)
        return n
    link=t.links.new
    p=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED')
    for k,v in [('Base Color',rgba),('Metallic',metal),('Roughness',rough),('Emission Color',rgba),('Emission Strength',emit)]: p.inputs[k].default_value=v
    if pixel:
        geo=node('ShaderNodeNewGeometry',-1190,100)
        snap=node('ShaderNodeVectorMath',-985,100)
        snap.operation='SNAP'
        snap.inputs[1].default_value=(pixel,)*3
        local=node('ShaderNodeVectorTransform',-1100,-120)
        local.vector_type='POINT'
        local.convert_from='WORLD'
        local.convert_to='OBJECT'
        link(geo.outputs['Position'],local.inputs[0])
        link(local.outputs[0],snap.inputs[0])
        tex=node('ShaderNodeTexWhiteNoise',-785,100)
        link(snap.outputs[0],tex.inputs[0])
        ramp=node('ShaderNodeValToRGB',-560,130)
        ramp.color_ramp.interpolation='CONSTANT'
        for i,(at,scale) in enumerate([(0,.46),(.085,.72),(.26,.91),(.62,1),(.88,1.24),(.98,1.64)]):
            el=ramp.color_ramp.elements[i] if i<2 else ramp.color_ramp.elements.new(at)
            el.position=at
            el.color=(*(x*scale for x in rgba[:3]),1)
        link(tex.outputs['Value'],ramp.inputs[0])
        link(ramp.outputs[0],p.inputs['Base Color'])
        if emit: link(ramp.outputs[0],p.inputs['Emission Color'])
    if alpha<1:
        out=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL')
        mix=node('ShaderNodeMixShader',325,320)
        trans=node('ShaderNodeBsdfTransparent',20,340)
        mix.inputs[0].default_value=alpha
        link(trans.outputs[0],mix.inputs[1])
        link(p.outputs[0],mix.inputs[2])
        link(mix.outputs[0],out.inputs[0])
    return m
def obj(name,data,pos=(0,0,0),rot=None):
    o=bpy.data.objects.new(name,data)
    (COL or SC.collection).objects.link(o)
    o.location=pos
    if rot is not None: o.rotation_euler=rot
    return o
def mesh(name,verts,faces,m,pos=(0,0,0),rot=None):
    d=bpy.data.meshes.new(name)
    d.from_pydata(verts,[],faces)
    d.update()
    if m: d.materials.append(m)
    return obj(name,d,pos,rot)
F=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def corners(size):
    x,y,z=[a*.5 for a in size]
    return [(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]
def box(name,pos,size,m,bevel=0,rot=None):
    o=mesh(name,corners(size),F,m,pos,rot)
    if bevel:
        mod=o.modifiers.new('Edge glint','BEVEL')
        mod.width=min(bevel,min(size)*.4)
        mod.segments=1
        mod.harden_normals=True
    return o
def boxes(name,items,m):
    v,f=[],[]
    for pos,size in items:
        i=len(v)
        v.extend((x+pos[0],y+pos[1],z+pos[2]) for x,y,z in corners(size))
        f.extend(tuple(i+k for k in face) for face in F)
    if v: return mesh(name,v,f,m)
def cyl(name,pos,r,h,m,n=12,rot=None,top=None):
    v=[(rad*cos(i*2*pi/n),rad*sin(i*2*pi/n),z) for rad,z in [(r,-h/2),(r if top is None else top,h/2)] for i in range(n)]
    f=[tuple(reversed(range(n))),tuple(range(n,n*2))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    return mesh(name,v,f,m,pos,rot)
def rod(name,a,b,r,m,n=8):
    a,b=Vector(a),Vector(b)
    return cyl(name,(a+b)/2,r,(b-a).length,m,n,(b-a).to_track_quat('Z','Y').to_euler())
def line(name,pts,r,m,cyclic=False,n=1):
    d=bpy.data.curves.new(name,'CURVE')
    d.dimensions='3D'
    d.bevel_depth=r
    d.bevel_resolution=n
    d.resolution_u=1
    s=d.splines.new('POLY')
    s.points.add(len(pts)-1)
    for p,co in zip(s.points,pts): p.co=(*co,1)
    s.use_cyclic_u=cyclic
    d.materials.append(m)
    return obj(name,d)
def label(name,body,pos,size,m,rot=(pi/2,0,0),depth=.005,align='CENTER'):
    d=bpy.data.curves.new(name,'FONT')
    d.body=body
    d.align_x=align
    d.align_y='CENTER'
    d.size=size
    d.extrude=depth
    d.resolution_u=3
    d.materials.append(m)
    return obj(name,d,pos,rot)
def light(name,pos,c,power,size=1,target=None):
    d=bpy.data.lights.new(name,'AREA' if target is not None else 'POINT')
    d.color=rgb(c)
    d.energy=power
    o=obj(name,d,pos)
    if target is not None:
        d.shape='DISK'
        d.size=size
        o.rotation_euler=(Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
    else: d.shadow_soft_size=size
    return o
def camera(name,pos,target,lens=40):
    d=bpy.data.cameras.new(name)
    d.lens=lens
    d.clip_end=400
    d.clip_start=.035
    o=obj(name,d,pos,(Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler())
    SC.camera=o
    return o
def setup():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    global SC
    SC=bpy.context.scene
    group('00 | Moonlight')
    SC.world=bpy.data.worlds.new('Mercury | midnight')
    SC.world.use_nodes=True
    bg=next(n for n in SC.world.node_tree.nodes if n.type=='BACKGROUND')
    bg.inputs[0].default_value=(.022,.047,.105,1)
    bg.inputs[1].default_value=.52
    SC.render.engine='CYCLES'
    prefs=bpy.context.preferences.addons['cycles'].preferences
    devices=prefs.get_devices_for_type('OPTIX')
    if any(d.type=='OPTIX' for d in devices):
        prefs.compute_device_type='OPTIX'
        for d in devices: d.use=d.type=='OPTIX'
        SC.cycles.device='GPU'
    SC.cycles.samples=16
    SC.cycles.denoising_use_gpu=True
    SC.cycles.use_animated_seed=False
    SC.render.resolution_x=1920
    SC.render.resolution_y=1080
    SC.frame_start=1
    SC.frame_end=2160
    SC.cycles.max_bounces=5
    SC.cycles.transparent_max_bounces=12
    SC.cycles.sample_clamp_indirect=5
    SC.cycles.use_denoising=True
    SC.render.image_settings.file_format='PNG'
    SC.render.image_settings.color_mode='RGB'
    SC.render.resolution_percentage=100
    SC.render.fps=24
    SC.view_settings.view_transform='AgX'
    SC.view_settings.look='AgX - Medium High Contrast'
    SC.view_settings.exposure=.45
    light('Moon through cloud',(-7,-6,19),'9fcfff',2900,11,(0,8,0))
    light('Downtown bounce',(11,-9,10),'7499ff',1650,9,(0,0,4))
    bpy.context.preferences.filepaths.save_version=0
    return SC
def render(path,width=960,samples=8):
    SC.render.resolution_x=width
    SC.render.resolution_y=width*9//16
    SC.cycles.samples=samples
    SC.render.filepath=str(Path(path).resolve())
    bpy.ops.render.render(write_still=True)

def pivot(name,pos=(0,0,0),rot=None):
    return obj(name,None,pos,rot)

def parent_keep(child,root):
    # Parenting world-space construction under an unscaled root.
    child.parent=root
    child.matrix_parent_inverse=root.matrix_basis.inverted()
    return child

def cycles(ob, channels=None, interpolation='BEZIER'):
    if not ob.animation_data or not ob.animation_data.action: return
    action=ob.animation_data.action
    for layer in action.layers:
        for strip in layer.strips:
            for bag in strip.channelbags:
                for fc in bag.fcurves:
                    if channels and fc.data_path not in channels: continue
                    for pt in fc.keyframe_points: pt.interpolation=interpolation
                    if not any(m.type=='CYCLES' for m in fc.modifiers): fc.modifiers.new('CYCLES')

def aim(o,target):
    o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
    return o
