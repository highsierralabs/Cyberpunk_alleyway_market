"""Light all departments, bake ten independent lens moves and save a portable scene."""
from pathlib import Path
import bpy
from .direction import staging, local_lighting, grade

def run(k,args,part):
    root=Path(__file__).resolve().parents[1]
    cut=k.contract('cut')
    for task in cut['modules']:
        part(task)
    s=k.SC
    local_lighting(k)
    grade(s)
    s.name='Mercury Lane • A night market'
    s.render.compositor_device='GPU'
    s.render.fps=cut['fps']
    s.frame_start,s.frame_end=1,cut['frames']
    s.render.resolution_percentage=100
    s.cycles.max_bounces=3
    s.cycles.use_denoising=True
    s.render.filepath='//renders/frame_'
    k.group('Cameras | Ten movements')
    for shot in cut['shots']:
        i=shot['id']
        name='%02d | %s'%(i,shot['name'])
        cam=k.camera(name,*staging(i,0))
        a=shot['render_start']
        b=shot['end'] if i==10 else shot['render_end']
        # Retain a half second of real camera travel on each side of a transition.
        prev=cam.rotation_euler.copy()
        for f in sorted(set(range(a,b+1,3))|{a,b,shot['start'],shot['end']}):
            eye,target,lens=staging(i,(f-a)/(b-a))
            cam.location=eye
            prev=(target-eye).to_track_quat('-Z','Y').to_euler('XYZ',prev)
            cam.rotation_euler=prev
            cam.data.lens=lens
            cam.keyframe_insert('location',frame=f)
            cam.keyframe_insert('rotation_euler',frame=f)
            cam.data.keyframe_insert('lens',frame=f)
        s.timeline_markers.new(name,frame=shot['start']).camera=cam
    s.camera=min((o for o in s.objects if o.type=='CAMERA'),key=lambda c:c.name)
    s.frame_set(1)
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type!='VIEW_3D': continue
            space=area.spaces.active
            space.overlay.show_overlays=False
            space.shading.type='SOLID'
            space.shading.color_type='MATERIAL'
            space.shading.show_cavity=True
            space.region_3d.view_perspective='CAMERA'
            space.region_3d.view_camera_zoom=5
    out=root/'.scratch/T07'/Path(cut['scene']).name
    out.parent.mkdir(parents=True,exist_ok=True)
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True,relative_remap=False)
    print('SCENE',len(s.objects),'objects',len(s.timeline_markers),'moves',out.stat().st_size,'bytes')
