"""Refurbished hardware with sockets, edge connectors, cable coils and service lamps."""
from math import sin,cos,tau,pi

def silicon(s):
    B=s.box; D=s.disk; rng=s.r
    hot=s.id=='W3'
    def fan(u,d,z,r,front=False):
        def p(ox,oy,h):return (u+ox,d-h,z+oy) if front else (u+ox,d+oy,z+h)
        if front:B(u,d,z,2.13*r,.064,2.13*r,'iron')
        else:B(u,d,z,2.13*r,2.13*r,.063,'iron')
        D(*p(0,0,.033),r,.011,'dark',16,front)
        for j in range(8):
            a=j*tau/8
            points=[p(cos(a+t)*r*h,sin(a+t)*r*h,.042) for t,h in [(0,.23),(.37,.9),(.91,.86),(.45,.39)]]
            s.mesh(points,[(0,1,2,3)],'grey')
        D(*p(0,0,.046),.29*r,.02,'black' if 'black' in s.mats else 'rubber',10,front)
        D(*p(0,0,.058),.15*r,.006,'brass',10,front)
        for a in (-1,1):
            for b in (-1,1):D(*p(.88*r*a,.88*r*b,.034),.056*r,.006,'alum',6,front)
    def pcb(u,d,z,w,h,c):
        B(u,d,z,w,h,.018,c)
        B(u-.12*w,d,z+.021,.338*w,h*.48,.03,'dark')
        B(u-.12*w,d,z+.038,.234*w,h*.34,.009,'grey')
        for i in range(7):
            B(u+(.44-.036*i)*w,d-h*.422,z+.011,.022*w,.126*h,.004,'brass')
            if hot:
                B(u+(.018*i-.18)*w,d+.316*h,z+.012,.006,.135*h,.005,'alum')
                B(u-(.085+.043*i)*w,d-.307*h,z+.011,.005,.11*h,.005,'brass')
        for i in range(3):
            B(u+w*.306,d+h*(i-1)*.224,z+.027,.208*w,.141*h,.036,'rubber')
            if hot:B(u+w*.306,d+h*(i-1)*.224,z+.046,.086*w,.013*h,.003,'bone')
        for j in (-1,1):
            D(u-w*.396,d+.303*h*j,z+.044,.049*w,.071,'alum',8)
            D(u-w*.396,d+.303*h*j,z+.081,.041*w,.005,'blue',8)
    labels=['RAM  8G','FANS','MAIN BOARD','CABLES','LOGIC','CELL  9V']
    if s.id=='W6':labels=['FANS','CELL  9V','ROTOR','LOGIC','FANS','CABLES']
    if s.id=='E1':labels=['CABLES','CELL  9V','FM  94','FANS','RADIO','RAM  8G']
    if s.id=='E5':labels=['LOGIC','RAM  8G','CABLES','MAIN BOARD','CELL  9V','LOGIC']
    for i,category in enumerate(labels):
        u=-1.735+i*.698
        d=3.649
        s.bin(u,d,.667,.621,category,'teal' if i%3==0 else 'grey',.105)
        if category=='FANS':
            for j in range(4):fan(u-.143+(j%2)*.285,d-.137+(j//2)*.276,1.094,.124)
        elif category=='RAM  8G':
            for j in range(8):
                a=u+(j%2-.5)*.289;b=3.44+(j//2)*.131
                B(a,b,1.115,.257,.106,.025,'pcb' if j%3 else 'blue')
                B(a,b-.046,1.129,.215,.012,.007,'brass')
                for h in range(5):B(a+(h-2)*.043,b+.011,1.139,.034,.054,.021,'dark')
        elif category=='CABLES':
            for j in range(6):
                cx=u+(-.144 if j%2 else .144);cy=d+(j//2-1)*.177
                D(cx,cy,1.065,.082,.057,'rubber')
                for q in range(3):s.wire([(cx+.091*cos(t*tau/14),cy+.079*sin(t*tau/14),1.111+.016*q) for t in range(14)],.012,['pink','brass','teal'][j%3],True)
                B(cx,cy+.063,1.166,.024,.063,.04,'dark')
                B(cx+.069,cy-.072,1.134,.063,.036,.021,'bone')
        elif category=='MAIN BOARD':
            for q in range(2):pcb(u+.034-q*.03,d,1.057+.085*q,.521,.464,'blue' if q==0 else 'pcb')
        elif category in ('FM  94','RADIO'):
            for j in range(3):
                a=u+(j-1)*.192
                B(a,3.64,1.191,.174,.136,.316,'rubber')
                B(a,3.565,1.239,.14,.019,.062,'ice')
                for h in range(4):B(a,3.564,1.115+.02*h,.127,.01,.009,'grey')
                D(a+.063,3.665,1.477,.011,.315,'dark',6)
        elif category=='LOGIC':
            for j in range(4):pcb(u+(j%2-.5)*.299,d+(j//2-.5)*.264,1.095,.269,.216,'pcb' if j%3 else 'teal')
        else:
            for j in range(12):
                x=u+(j%4-1.5)*.143
                y=d+(j//4-1)*.159
                D(x,y,1.108,.059,.15,'clay' if j%3 else 'blue',10)
                D(x,y,1.19,.055,.021,'grey',10)
                D(x,y,1.21,.023,.02,'brass',8)
    # Workshop cubbies full of used chargers, radio sets and test instruments.
    for col in range(6):
        u=(col-2.5)*.977
        for row in range(4):
            z=.882+row*.425
            kind=(row+2*col+s.y)%5
            if kind==1:
                for j in range(3):
                    a=u+(j-1)*.294
                    B(a,5.746,z+.171,.278,.427,.326,'dark')
                    fan(a,5.527,z+.181,.119,True)
            elif kind in (0,3):
                for j in range(5):
                    a=u+(j-2)*.17
                    height=rng.uniform(.237,.377)
                    B(a,5.753,z+height/2,.15,.432,height,rng.choice(s.palette))
                    B(a,5.531,z+.138,.113,.013,.102,'bone')
                    B(a,5.52,z+.147,.071,.012,.021,'iron')
            else:
                for j in range(2):
                    a=u+(j-.5)*.433
                    B(a,5.759,z+.165,.417,.442,.332,'grey' if j else 'blue')
                    B(a,5.529,z+.192,.283,.041,.166,'iron')
                    B(a-.023,5.502,z+.197,.183,.023,.111,'pcb' if kind==2 else 'dark')
                    B(a-.023,5.487,z+.197,.108,.009,.014,'ice')
                    for m in range(3):D(a-.082+.086*m,5.501,z+.053,.027,.025,'rubber' if m else 'red',8,True)
    # A component cage and working bench oscilloscope, next to the labeled bins.
    a=2.212
    B(a,3.746,1.271,.508,.442,.542,'bone')
    B(a,3.512,1.287,.459,.036,.383,'iron')
    B(a-.045,3.488,1.29,.306,.023,.287,'dark')
    for q in range(-2,3):
        B(a-.044+q*.052,3.471,1.288,.003,.005,.246,'pcb')
        B(a-.044,3.471,1.288+q*.05,.265,.005,.003,'pcb')
    s.wire([(a-.176+.008*j,3.464,1.288+.07*sin(.56*j)*cos(.063*j)) for j in range(34)],.005,'ice')
    for q in range(3):D(a+.155,3.475,1.17+q*.122,.039,.038,'amber' if q==2 else 'grey',12,True)
    s.text('RX  /  20 MHz',a,3.512,1.047,.051,'dark')
    for i in range(4):
        u=-1.2+i*.796
        B(u,3.264,.636,.411,.046,.195,'bone')
        s.text(['2 / 10','15 CR','AS IS','TESTED'][i],u,3.235,.636,.094,'dark')
