"""Repair counters and an analog movie rental. Static components batch by finish."""
from math import pi,cos,sin,tau
from random import Random
from mathutils import Vector,Matrix
from .gear import silicon
from .video import tape_shop

shops={
 'W3':('PATCH BAY','COMPONENTS   /   REPAIR','236d70','45ffda','B 07'),
 'E4':('LAST REWIND','VHS   /   RENTALS   /   VCR','6c244b','ff6183','V 09'),
 'E1':('SHORTWAVE','RADIO   /   ANTENNAS','1e4770','52dcfe','A 02'),
 'E5':('DATA VAULT','LOGIC   /   MEMORY','533273','c091ff','D 26'),
 'W6':('ROTOR','MOTORS   /   SALVAGE','703324','ff8240','P 24')
}
class Stall:
    def __init__(s,k,b):
        s.k=k
        s.id=b['id'];s.side=b['side'];s.y=b['y'];s.hot=s.id in ('E4','W3')
        s.title,s.tag,color,glow,s.num=shops[s.id]
        s.yaw=-s.side*pi/2
        s.r=Random(108+b['y']+b['side'])
        k.group('Retail | '+s.title)
        s.stock={}
        s.mats={}
        def mat(key,h,rough=.45,metal=0,emit=0,pixel=0):
            s.mats[key]=k.mat('Retail | '+key+' '+h,h,rough,metal,emit,pixel)
        mat('iron','182339',.31,.56,pixel=.032);mat('grey','647184',.34,.62,pixel=.024)
        mat('alum','b9c0bd',.27,.78,pixel=.016);mat('dark','090e19',.46,.12)
        mat('rubber','242534',.57,pixel=.011);mat('bone','eddfbf',.45,.11,pixel=.02)
        mat('brass','d9a04b',.31,.62);mat('clay','ae562c',.38,.3,pixel=.012)
        mat('wood','783d2a',.42,.16,pixel=.032);mat('face',color,.52,.15,pixel=.043)
        mat('pcb','0c7650',.36,.24,pixel=.012);mat('blue','235b95',.4,.27,pixel=.023)
        mat('pink','d54461',.34,.25,pixel=.01);mat('grape','543579',.43,.16)
        mat('saffron','efa42d',.39,.13);mat('teal','33bdaa',.38,.32)
        mat('accent',glow,emit=3.2);mat('white','fff2c1',emit=2.6)
        mat('ice','53f4fa',emit=2.35);mat('amber','ff8c32',emit=2.24)
        mat('red','ff2841',emit=3.1);mat('glow','d737ac',emit=1.8)
        s.palette=['pink','saffron','teal','blue','bone','grape','clay']
    def p(s,u,d,z):return (s.side*d,s.y-s.side*u,z)
    def mesh(s,vs,fs,m):
        v,f=s.stock.setdefault(m,([],[]));n=len(v)
        v.extend(s.p(*p) for p in vs)
        f.extend(tuple(n+j for j in face) for face in fs)
    def box(s,u,d,z,w,dep,h,m,angle=0):
        v=s.k.corners((w,dep,h))
        cs=cos(angle);sn=sin(angle)
        s.mesh([(u+a*cs-b*sn,d+b*cs+a*sn,z+c) for a,b,c in v],s.k.F,m)
    def disk(s,u,d,z,r,h,m,n=12,front=False):
        v=[]
        for side in (-.5,.5):
            for i in range(n):
                a=cos(i*tau/n)*r;b=sin(i*tau/n)*r
                v.append((u+a,d-side*h,z+b) if front else (u+a,d+b,z+side*h))
        f=[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
        s.mesh(v,f,m)
    def wire(s,coords,r,m,loop=False):
        return s.k.line('Retail | flex',[s.p(*p) for p in coords],r,s.mats[m],loop,n=0)
    def text(s,txt,u,d,z,size,m):
        return s.k.label('Retail | '+txt,txt,s.p(u,d,z),size,s.mats[m],(pi/2,0,s.yaw),depth=.0016)
    def light(s,p,col,power,size,target):
        return s.k.light('Retail | '+s.id,s.p(*p),col,power,size,s.p(*target))
    def flush(s):
        for m,(v,f) in s.stock.items():
            if v:s.k.mesh('Retail | '+s.id+' / '+m,v,f,s.mats[m])
    def shell(s):
        B=s.box
        B(0,6.18,1.51,6.29,.10,3.02,'iron')
        B(0,3.72,.471,6.08,.77,.94,'face')
        B(0,3.71,.963,6.14,.85,.074,'grey')
        B(0,3.34,.139,6.11,.16,.22,'iron')
        B(0,3.312,.802,6.1,.084,.045,'accent')
        B(0,3.285,.963,6.09,.016,.025,'brass')
        for i in range(-3,4):
            u=.848*i
            B(u,3.306,.519,.809,.06,.45,'iron')
            B(u,3.272,.519,.764,.023,.404,'rubber')
            B(u,3.245,.626,.294,.045,.045,'alum')
            for j in range(4):B(u+.212,3.243,.403+j*.042,.163,.012,.019,'dark')
            B(u-.22,3.251,.475,.144,.03,.085,'bone')
            B(u-.22,3.234,.476,.122,.01,.013,'clay')
        for side in (-1,1):
            for d in (3.37,5.95):
                B(3.02*side,d,1.545,.115,.115,3.09,'iron')
                for h in (.12,1.08,2.35,2.98):B(3.02*side,d,h,.161,.158,.069,'brass')
            B(3.059*side,4.98,.59,.095,1.94,1.18,'face')
            B(3.011*side,4.98,2.82,.085,2.25,.12,'brass')
            B(3.016*side,3.301,1.774,.045,.016,1.12,'accent')
            for j in range(2):
                s.wire([(side*(2.7-j*.28),3.06,2.95),(side*(2.94-j*.12),3.11,2.64-j*.19),(side*3,3.27,2.36),(side*3.02,3.29,2.05)],.013,'dark')
        # Folded metal valance with painted channels, ID badge and upper marquees.
        for i in range(20):
            u=(i-9.5)*.309
            B(u,4.58,3.057,.308,3.49,.099,'face' if i%5 else 'iron')
            B(u-.143,4.58,3.137,.025,3.49,.092,'grey')
        B(0,2.889,2.919,6.32,.16,.248,'iron')
        B(0,2.789,2.992,6.1,.034,.04,'accent')
        for i in range(14):
            u=(i-6.5)*.436
            B(u,2.819,2.825,.413,.111,.163,'face' if i%2 else 'grey')
        B(0,3.15,3.571,5.54,.224,.924,'iron')
        B(0,3.014,3.572,5.314,.067,.802,'dark')
        for a in (-1,1):
            B(0,2.978,3.57+a*.393,5.32,.027,.024,'accent')
            for j in range(4):
                B((2.373-j*.085)*a,2.96,3.56,.052,.027,.394-j*.075,'accent')
        s.text(s.title,0,2.947,3.662,.49 if s.id!='E4' else .445,'accent')
        s.text(s.tag,0,2.941,3.331,.154,'white')
        B(-2.69,3,2.428,.65,.109,.417,'face')
        s.text(s.num,-2.69,2.921,2.43,.212,'white')
        for a in (-1,1):
            B(a*1.515,3.83,2.8,2.69,.274,.122,'iron')
            B(a*1.515,3.82,2.73,2.52,.161,.04,'white')
            s.light((a*1.48,3.59,2.61),'ffdeb0' if s.id=='E4' else 'b7e3ff',54 if s.hot else 38,1.72,(a*1.4,3.95,.85))
        s.light((0,3.88,2.48),'ffe3c8',24,1.34,(0,4.69,1.35))
        s.light((0,5.48,2.63),'ff6081' if s.id=='E4' else '4cffe7',40,1.7,(0,5.91,1.76))
        s.light((0,2.94,3.51),'fa2355' if s.id=='E4' else '24e0ee',72,2.65,(0,1.5,.05))
        B(0,5.795,.448,5.97,.63,.89,'iron')
        for j in range(5):
            B(0,5.77,.855+j*.425,5.98,.646,.051,'grey')
            B(0,5.436,.878+j*.425,5.96,.024,.033,'brass' if j%2 else 'face')
        for j in range(-3,4):B(j*.977,5.86,1.73,.039,.55,1.741,'iron')
        for side in (-1,1):
            # Lockers stacked beside the booth.
            u=side*2.716
            for k in range(2):
                z=1.204+k*.399
                B(u,3.748,z,.416,.582,.397,'iron')
                B(u,3.446,z,.383,.02,.367,'grey')
                for m in range(5):
                    B(u,3.428,z-.126+m*.064,.359,.03,.056,'rubber')
                    B(u,3.403,z-.126+m*.064,.127,.02,.038,'bone')
                    B(u+.126,3.404,z-.126+m*.064,.022,.016,.009,'amber' if m%3 else 'ice')
        # Small till, seven keys and a card reader.
        u=-2.269
        B(u,3.612,1.11,.349,.39,.22,'dark')
        B(u,3.4,1.13,.282,.041,.116,'iron')
        s.text('CREDIT',u,3.376,1.135,.068,'ice')
        for j in range(12):B(u-.088+(j%4)*.059,3.501+j//4*.052,1.231,.044,.035,.02,'red' if j==11 else 'grey')
        for m in (-1,1):
            s.wire([(m*2.5,5.58,2.61),(m*2.3,5.42,2.23),(m*2.12,5.26,2.19),(m*1.9,5.49,2.48),(m*1.8,5.53,2.66)],.022,'brass')
    def bin(s,u,d,w,l,label,finish='grey',height=.128):
        B=s.box
        B(u,d,1.015,w,l,.03,'dark')
        for side in (-1,1):
            B(u+side*(w-.023)*.5,d,1+height/2,.023,l,height,finish)
            B(u,d+side*(l-.023)*.5,1+height/2,w,.024,height,finish)
        B(u,d-l*.5-.012,1.062,w*.73,.022,.081,'dark')
        if s.hot:s.text(label,u,d-l*.5-.026,1.062,.066,'white')
        B(u+w*.409,d-l*.5-.014,1.075,.057,.014,.024,'amber')
        B(u,d-l*.5,1+height,w,.035,.012,'brass')

def build(k):
    for b in k.contract('block')['bays']:
        if b['owner']!='retail':continue
        s=Stall(k,b)
        s.shell()
        if b['type']=='vhs':tape_shop(s)
        else:silicon(s)
        s.flush()
