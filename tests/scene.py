"""Inspect the reopened .blend, never a live build session."""
import bpy, sys, json
from pathlib import Path
from mathutils import Vector
s=bpy.context.scene
root=Path(__file__).resolve().parents[1]
cut=json.loads((root/'contracts/cut.json').read_text())
markers=sorted((m for m in s.timeline_markers if m.camera),key=lambda m:m.frame)
out={}
def pose(cam):
    return tuple(round(v,5) for row in cam.matrix_world for v in row)+(round(cam.data.lens,4),)
external=[i.name for i in bpy.data.images if i.source=='FILE' and i.filepath and not i.packed_file and not Path(bpy.path.abspath(i.filepath)).exists()]
out['reopen']=bool(s.frame_end==cut['frames'] and s.frame_start==1 and s.render.fps==24 and not external and not bpy.data.libraries and len(s.objects)>200)
print('REOPEN',len(s.objects),'objects','unresolved',external)
roles={name:[o for o in s.objects if o.get('action_role')==name] for name in ('cook','eat','browse')}
def observed(o):
    ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get())
    # Sample transformed points, including keyed vertex poses.
    if ev.type=='MESH' and len(ev.data.vertices):
        verts=ev.data.vertices
        return tuple(round(v,4) for j in range(0,len(verts),max(1,len(verts)//15)) for v in ev.matrix_world @ verts[j].co)
    return tuple(round(v,4) for row in ev.matrix_world for v in row)
motion={}
for role,f in zip(roles,[404,605,816]):
    obs=roles[role]
    samples=[]
    for t in (f,f+13,f+32,f+67,f+115):
        s.frame_set(t)
        samples.append(tuple(observed(o) for o in obs))
    # Require independent per-object evidence. One moving arm cannot stand in for the rest.
    counts=[len(set(series)) for series in zip(*samples)]
    motion[role]=min(counts,default=0)
    print('LIMBS',role,len(counts),'minimum distinct observations',motion[role])
print('ACTION samples',motion)
out['actions']=all(v>=2 for v in motion.values())
cam_ok=len(markers)==10 and len({m.camera.name for m in markers})==10
for a,m in zip(cut['shots'],markers):
    s.frame_set(a['start'])
    first=pose(m.camera)
    cam_ok &= m.frame==a['start'] and s.camera==m.camera
    s.frame_set(a['end'])
    cam_ok &= first!=pose(m.camera) and s.camera==m.camera
if markers:
    s.frame_set(1920)
    final=pose(s.camera)
    cam_ok &= final[-1]<first[-1] and s.camera.location.z>5
    for f in range(1921,2161):
        s.frame_set(f)
        if s.camera!=markers[-1].camera or pose(s.camera)!=final: cam_ok=False; break
out['cameras']=bool(cam_ok)
print('MARKERS',len(markers),'hold through',s.frame_current)
Path(sys.argv[-1]).write_text(json.dumps(out))
