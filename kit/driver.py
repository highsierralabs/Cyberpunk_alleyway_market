"""Worker-isolated previews and clean production assembly."""
from pathlib import Path
import sys, bpy, importlib, time, json
sys.dont_write_bytecode = True
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
import kit as k
mode,*args=sys.argv[sys.argv.index('--')+1:]
cut=k.contract('cut')
block=k.contract('block')
s=k.setup()
s.render.use_persistent_data=True

def part(task):
    mod=cut['modules'][task]
    k.group(mod.title()+' | Main')
    before=set(s.objects)
    t=time.monotonic()
    importlib.import_module(mod).build(k)
    added=set(s.objects)-before
    print('BUILT',task,mod,len(added),round(time.monotonic()-t,2),'s',flush=True)
    assert any(o.type=='MESH' for o in added),mod+' produced no meshes'
    assert not any(o.type=='CAMERA' for o in added),mod+' left a camera'

def testlight(y):
    k.group('Preview only')
    k.light('Fill',(0,y-1,5),'bcd8ff',405,5,(0,y,0))
    k.light('Key',(-2,y-2,2.9),'ff9d53',110,3,(-4,y,1.3))
    k.light('Rim',(2,y+1,3.2),'f766ac',125,3,(4,y,1.3))

def staging(fixture=False):
    k.group('Guide')
    k.box('Ground',(0,30,-.11),(60,120,.22),k.mat('Wet proxy','28344b',.19,.31,pixel=.08))
    if not fixture: return
    steel=k.mat('Steel','203962',.36,.52,pixel=.065)
    ivory=k.mat('Edge','ffba51',emit=3)
    aqua=k.mat('Aqua','39eddf',emit=2)
    for b in block['bays']:
        side,y=b['side'],b['y']
        k.box('Counter',(side*3.69,y,.5),(.84,6,1),steel,.03)
        k.box('Trim',(side*3.253,y,.965),(.03,6,.032),ivory)
        k.box('Canopy',(side*4.4,y,2.86),(3.5,6.2,.09),steel)
        k.box('Fascia',(side*2.65,y,2.82),(.04,6.2,.11),aqua)
        k.light('Work light',(4*side,y,2.55),'ffa257',120,2,(side*3.6,y,.5))
    k.cyl('Wok',block['contacts']['W2']['wok_center'],.18,.195,steel,16,top=.345)
    k.cyl('Broth',(-3.89,15,1.16),.294,.015,ivory,16)
    k.cyl('Cook',(-4.58,15,.94),.22,1.02,aqua,8,top=.25)
    k.cyl('Head',(-4.57,15,1.61),.15,.3,ivory,10)
    k.rod('Ladle',(-4.31,14.83,1.37),(-3.89,15,1.16),.022,aqua)
    k.box('Sign envelope',(0,1.1,5.95),(6,.14,3.3),steel)
    k.label('Guide','MERCURY LANE',(0,1,6),.62,ivory)
    k.box('End',(0,64.5,4),(13,.7,8),steel)
    k.label('Club','UMBRA',(0,64,4),1,aqua)

if mode=='production':
    from production import shoot
    shoot.run(k,args,part)
elif mode in ('fixture','preview','validate','gate'):
    fixture=mode=='fixture'
    task='T00' if fixture else args[0]
    out=root/'.scratch'/task
    out.mkdir(parents=True,exist_ok=True)
    if mode=='gate':
        for name in args: part(name)
        s.frame_set(1736)
        print('Assembled',len(s.objects),'objects')
    elif mode=='validate':
        part(task)
        s.frame_set(390)
        s.frame_set(1631)
    else:
        if not fixture: part(task)
        if task!='T01': staging(fixture)
        shots=[3,10] if fixture else cut['preview'][task]
        if len(args)>3: shots=[int(args[3])]
        w=int(args[2]) if len(args)>2 else (640 if fixture else 960)
        for i in shots:
            a=cut['shots'][i-1]
            frame=int(args[1]) if len(args)>1 else a['start']+95
            s.frame_set(frame)
            testlight(a['view'][1][1])
            cam=k.camera('Study %02d'%i,*a['view'])
            k.render(out/f'view{i:02d}-f{frame:04d}.png',w,5 if fixture else 8)
else: raise ValueError(mode)
