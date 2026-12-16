"""Render independent cameras with overlap. Adapted from the apartment motion queue."""
from pathlib import Path
import bpy,sys,time,hashlib,json
root=Path(__file__).resolve().parents[1]
p=root/'.scratch/T07'
cut=json.loads((root/'contracts/cut.json').read_text())
s=bpy.context.scene
args=sys.argv[sys.argv.index('--')+1:]
mode=args[0]
assert mode in ('full','study','sample')
s.render.resolution_percentage=40 if mode=='study' else 100
s.render.use_persistent_data=True
s.render.image_settings.file_format='JPEG'
s.render.image_settings.quality=97
s.cycles.samples=9
s.cycles.use_adaptive_sampling=False
s.cycles.max_bounces=3
s.cycles.use_denoising=True
s.cycles.denoising_use_gpu=True
s.render.compositor_device='GPU'
s.render.compositor_precision='AUTO'
s.cycles.device='GPU'
prefs=bpy.context.preferences.addons['cycles'].preferences
devices=prefs.get_devices_for_type('OPTIX')
if any(d.type=='OPTIX' for d in devices):
    prefs.compute_device_type='OPTIX'
    for d in devices:d.use=d.type=='OPTIX'
else:
    s.cycles.device='CPU'
    print('No OptiX device found. Using CPU.',flush=True)
s.cycles.use_animated_seed=False
print('RENDER',s.cycles.device,s.cycles.samples,flush=True)
t0=time.monotonic()
cams=[m.camera for m in sorted(s.timeline_markers,key=lambda m:m.frame) if m.camera]
assert len(cams)==len(cut['shots'])
for marker in list(s.timeline_markers):
    s.timeline_markers.remove(marker)
# Changing a source creates a fresh queue. Never mix partial frames across scenes.
h=hashlib.sha256(Path(bpy.data.filepath).read_bytes())
h.update(Path(__file__).read_bytes())
h.update((root/'contracts/cut.json').read_bytes())
queue=p/h.hexdigest()[:16]
for shot,cam in zip(cut['shots'],cams):
    i=shot['id']
    if args[1:] and i not in map(int,args[1:]): continue
    lo,hi=shot['render_start'],shot['render_end']
    s.camera=cam
    print('SHOT',i,cam.name,lo,hi,flush=True)
    if mode!='full':
        frames=[lo,(lo+shot['end'])//2,shot['end']] if mode=='study' else [shot['start']+85]
        for j,f in enumerate(frames):
            s.frame_set(f)
            assert s.camera==cam
            s.render.filepath=str(p/mode/f'c{i:02d}-{j}.jpg')
            bpy.ops.render.render(write_still=True)
            print('STUDY',i,f,round(time.monotonic()-t0,2),flush=True)
        continue
    dst=queue/f'cam{i:02d}'
    dst.mkdir(parents=True,exist_ok=True)
    def intact(f):
        path=dst/f'f{f:04d}.jpg'
        if not path.exists() or path.stat().st_size<1000:return False
        with path.open('rb') as fd:
            fd.seek(-2,2)
            return fd.read()==bytes([255,217])
    for f in range(lo,hi+1):
        old=dst/f'f{f:04d}.jpg'
        if old.exists() and not intact(f):old.replace(old.with_suffix('.partial'))
    s.render.use_overwrite=False
    s.render.use_placeholder=False
    s.frame_start=lo
    s.frame_end=hi
    s.frame_set(lo)
    s.render.filepath=str(dst/'f')
    bpy.ops.render.render(animation=True)
    assert all(intact(f) for f in range(lo,hi+1)),cam.name
    print('COMPLETE',i,round(time.monotonic()-t0,2),flush=True)
if mode=='full':
    (p/'queue.txt').write_text(queue.name)
print('ELAPSED',round(time.monotonic()-t0,2),flush=True)
