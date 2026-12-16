"""Wind-driven rain bands and offset rings. Native motion with no cache."""
from math import pi, tau, sin, cos, sqrt
from random import Random
import bpy

def shower(k):
    rng=Random(163)
    k.group('FX | silver rain')
    def veil(index,color,power,amount):
        m=k.mat('FX | silver mist %d'%index,color,.39,.43,emit=power,alpha=amount)
        nodes=m.node_tree.nodes
        links=m.node_tree.links
        mix=next(n for n in nodes if n.type=='MIX_SHADER')
        c=nodes.new('ShaderNodeCameraData')
        ramp=nodes.new('ShaderNodeMapRange')
        ramp.inputs[1].default_value=1.23
        ramp.inputs[2].default_value=3.06
        ramp.inputs[3].default_value=0
        ramp.inputs[4].default_value=amount
        links.new(c.outputs['View Distance'],ramp.inputs[0])
        links.new(ramp.outputs[0],mix.inputs[0])
        return m
    rows=[b['y'] for b in k.contract('block')['bays'][:7]]
    # Each ribbon has a kink so it remains visible from the side. Groups return above view.
    for i,(period,count,width,color,power,amt) in enumerate([
        (59,143,.0034,'84acdb',.76,.37),(71,95,.0043,'badff9',.97,.41),
        (53,52,.0049,'c4e8ff',1.12,.47)]):
        m=veil(i,color,power,amt)
        for j in range(period):
            vertices=[];faces=[]
            for _ in range(count):
                y=rng.uniform(-13.5,64.1)
                x=rng.uniform(-9,9) if y<1 else rng.uniform(-6.28,6.28)
                if y>2.7 and abs(x+.22)>2.56 and any(abs(y-b)<3.48 for b in rows) and rng.random()<.85: continue
                z=rng.uniform(-.22,.22)
                h=rng.uniform(.059,.186)*(1.23 if i==2 else 1)
                w=width*rng.uniform(.62,1.15)
                dx=-.106*h
                n=len(vertices)
                vertices.extend([(x,y,z),(x+dx*.21-w,y-w*.38,z+.21*h),(x+dx,y+.025*h,z+h),(x+dx*.21+w,y+w*.49,z+.21*h)])
                faces.append((n,n+1,n+2,n+3))
            ob=k.mesh('FX | drizzle %d.%02d'%(i,j),vertices,faces,m)
            ob.visible_shadow=ob.visible_diffuse=ob.visible_glossy=False
            p=f'((frame-1+{j})%{period})/{period}'
            ob.driver_add('location',2).driver.expression='20.6-21.1*'+p
            ob.driver_add('location',0).driver.expression='-1.97+2.235*'+p
    k.group('FX | capillary waves')
    silver=k.mat('FX | puddle edge','85b0d3',.19,.69,emit=.105)
    crown=k.mat('FX | bead','9acbdf',.13,.51,emit=.364)
    # Morph rings radially in object space. A phase group contains unrelated centers.
    for j in range(18):
        samples=[]
        for i in range(13):
            y=rng.uniform(-10,3.33) if i<5 else rng.uniform(2.8,62)
            x=rng.uniform(-5.2,5.2) if i<5 else rng.uniform(-2.41,2.41)
            if -1.25<y<.4: y=1.14+y*.33
            samples.append((x,y,rng.uniform(.56,1.33),rng.uniform(0,tau)))
        polys=[];indices=[]
        def points(t):
            v=[]
            for x,y,r,a in samples:
                grade=-.115 if y<0 else 0
                for shift in [0,.18]:
                    u=max(0,min(1,(t-shift)/(1-shift)))
                    radius=r*(.012+.153*sqrt(u))
                    w=(1-u)*.007*r if 0<u<1 else 0
                    for n in range(19):
                        angle=n*tau/18+a
                        for side in (-1,1):
                            # Interrupted glints along the ripple, with no lit edge after decay.
                            glint=max(.0,.4+.58*sin(3*angle+a)+.27*cos(7*angle-a))
                            d=radius+side*w*glint
                            v.append((x+d*cos(angle),y+d*sin(angle),grade+.006+.0015*side*glint*(1-u)))
                        p=len(v)-1
                        if n and t==0:
                            polys.append((p-3,p-2,p,p-1));indices.append(int(n%5==2))
                for n in range(4):
                    angle=a+n*1.571
                    q=max(0,min(1,t*2.65))
                    dx=x+.084*r*cos(angle)*q
                    dy=y+.084*r*sin(angle)*q
                    h=grade+.241*r*q*(1-q)
                    w=.009*r*(1-q) if t>0 else 0
                    p=len(v)
                    v.extend([(dx-w,dy,.011+h),(dx,dy-w,.011+h),(dx+w,dy,.011+h),(dx,dy,.011+h+w*2.6)])
                    if t==0:
                        polys.extend([(p,p+1,p+3),(p+1,p+2,p+3)]);indices.extend([1,1])
            return v
        ob=k.mesh('FX | raindrop %02d'%j,points(0),polys,silver)
        ob.data.materials.append(crown)
        for p,t in zip(ob.data.polygons,indices):p.material_index=t
        ob.visible_shadow=False
        ob.shape_key_add(name='Basis')
        period=26+j%5*2
        for a in range(1,8):
            sk=ob.shape_key_add(name='Ripple %02d'%a,from_mix=False)
            for p,co in zip(sk.data,points(a/8)):p.co=co
            sk.driver_add('value').driver.expression=f'max(0,1-fabs(((frame+{j*7})%{period})*8/{period}-{a}))'
