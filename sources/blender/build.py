import bpy,math,random,sys
from mathutils import Vector,Matrix
random.seed(11)
T='//tex/';import os;os.chdir('/home/claude/lib3d')
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
S.unit_settings.system='METRIC'
def img(n,nc=False):
    i=bpy.data.images.load(os.path.abspath('tex/'+n),check_existing=True)
    if nc:i.colorspace_settings.name='Non-Color'
    return i
def mat(name,c=None,n=None,rough=.8,metal=0,alpha=False,col=(1,1,1),em=0,ns=1.,rtex=None):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;b=nt.nodes.get('Principled BSDF');o=nt.nodes
    b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Base Color'].default_value=(*col,1)
    if c:
        t=o.new('ShaderNodeTexImage');t.image=img(c);nt.links.new(t.outputs['Color'],b.inputs['Base Color'])
        if alpha:nt.links.new(t.outputs['Alpha'],b.inputs['Alpha'])
    if n:
        t=o.new('ShaderNodeTexImage');t.image=img(n,True);k=o.new('ShaderNodeNormalMap');k.inputs['Strength'].default_value=ns;nt.links.new(t.outputs['Color'],k.inputs['Color']);nt.links.new(k.outputs['Normal'],b.inputs['Normal'])
    if rtex:
        t=o.new('ShaderNodeTexImage');t.image=img(rtex,True);nt.links.new(t.outputs['Color'],b.inputs['Roughness'])
    if em:b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=em
    return m
M=dict(wood=mat('Wood_Dark','wood_c.jpg','wood_n.png',.72),stone=mat('Stone_Block','stone_c.jpg','stone_n.png',.9),vault=mat('Vault_Plaster','vault_c.jpg','vault_n.png',.93),
 metal=mat('Metal_Rusty','metal_c.jpg','metal_n.png',.58,.55),floor=mat('Floor_Slab','floor_c.jpg','floor_n.png',.6,rtex='floor_r.png'),grate=mat('Metal_Grate','grate.png',None,.6,.4,alpha=True),
 books=mat('Books_Atlas','books_c.jpg',None,.78),letters=mat('Letters_Atlas','letters.png',None,.85,alpha=True),web0=mat('Cobweb_A','web0.png',None,1,alpha=True),web1=mat('Cobweb_B','web1.png',None,1,alpha=True),web2=mat('Cobweb_C','web2.png',None,1,alpha=True),
 red=mat('Red_Thread',col=(.42,.012,.014),rough=.7),cord=mat('Cord',col=(.22,.17,.11),rough=.9),sky=mat('Skylight_Glass',col=(.72,.86,1.),em=5.),warm=mat('Lamp_Bulb',col=(1.,.56,.22),em=60.),dark=mat('Void',col=(.004,.005,.006),rough=1),card=mat('Cardboard',col=(.20,.135,.08),rough=.9),enamel=mat('Lamp_Enamel',col=(.04,.05,.045),rough=.35,metal=.3))
class MB:
    def __init__(s):s.v=[];s.f=[];s.uv=[];s.m=[];s.mats=[]
    def mi(s,m):
        if m not in s.mats:s.mats.append(m)
        return s.mats.index(m)
    def face(s,p,uv,m):
        n=len(s.v);s.v+=[tuple(q) for q in p];s.f.append(tuple(range(n,n+len(p))));s.uv+=uv;s.m.append(s.mi(m))
    def box(s,c,d,m,sc=.5,mt=None,grain=None,off=None):
        x,y,z=[q/2 for q in d];P=[Vector((a*x,b*y,e*z)) for e in(-1,1) for b in(-1,1) for a in(-1,1)]
        F=[((0,2,3,1),0,1),((4,5,7,6),0,1),((0,1,5,4),0,2),((2,6,7,3),0,2),((0,4,6,2),1,2),((1,3,7,5),1,2)]
        g=max(range(3),key=lambda i:d[i]) if grain is None else grain;o=off or (random.random(),random.random())
        for q,a,b in F:
            u,v=(b,a) if b==g and m=='wood' else (a,b);pts=[P[i] for i in q]
            uv=[((p[u]+c[u])*sc+o[0],(p[v]+c[v])*sc+o[1]) for p in pts] if m!='wood' else [(p[u]*sc+o[0],p[v]*sc*1.0+o[1]) for p in pts]
            w=[(mt@p if mt else p)+Vector(c) for p in pts];s.face(w,uv,m)
    def tube(s,pts,r,m,n=6,sc=1.):
        pts=[Vector(p) for p in pts];R=[];l=0;up=Vector((0,0,1))
        for i,p in enumerate(pts):
            t=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized();a=t.cross(up);a=a.normalized() if a.length>1e-3 else Vector((1,0,0));b=t.cross(a)
            if i:l+=(p-pts[i-1]).length
            R.append(([p+(a*math.cos(2*math.pi*k/n)+b*math.sin(2*math.pi*k/n))*r for k in range(n)],l))
        for (A,la),(B,lb) in zip(R,R[1:]):
            for k in range(n):
                j=(k+1)%n;s.face([A[k],A[j],B[j],B[k]],[(k/n*.3,la*sc),((k+1)/n*.3,la*sc),((k+1)/n*.3,lb*sc),(k/n*.3,lb*sc)],m)
    def obj(s,name,coll,smooth=False,link=True):
        me=bpy.data.meshes.new(name);me.from_pydata(s.v,[],s.f);u=me.uv_layers.new(name='UVMap');u.data.foreach_set('uv',[q for p in s.uv for q in p])
        for m in s.mats:me.materials.append(M[m])
        me.polygons.foreach_set('material_index',s.m)
        if smooth:me.polygons.foreach_set('use_smooth',[True]*len(s.f))
        me.update();
        if smooth:me.validate()
        if not link:return me
        o=bpy.data.objects.new(name,me);coll.objects.link(o);return o
def C(n):
    c=bpy.data.collections.new(n);S.collection.children.link(c);return c
cA,cS,cB,cL,cW,cP,cT=[C(n) for n in('Architecture','Shelves','Walkways','Letters_Threads','Cobwebs','Props','Lights')]
def inst(me,name,coll,loc,rot=0,sx=1):
    o=bpy.data.objects.new(name,me);o.location=loc;o.rotation_euler=(0,0,rot);o.scale=(sx,1,1);coll.objects.link(o);return o
BAY=5.;NB=10;TH=3.2;HX=5.0;ZS=9.9;RV=5.85;PIER=.95
# ---- book: local case frame x along shelf, y depth (front = -y), z up
def book(b,x,z,w,h,d,yf,lean=0,flat=False,cell=None):
    cell=random.randrange(31) if cell is None else cell;cu,cv=(cell%8)/8,1-(cell//8+1)/4;e=.004;U=lambda a,c:(cu+e+a*(1/8-2*e),cv+e/2+c*(1/4-e));pc=((31%8)/8,0);PU=lambda a,c:(pc[0]+.01+a*.1,.01+c*.22)
    q=[(0,0),(1,0),(1,1),(0,1)]
    if flat:   # lying: spine to the front, long side along x
        X0,X1,Y0,Y1,Z0,Z1=x,x+h,yf,yf+d,z,z+w;rt=random.uniform(-.12,.12);cx,cy=(X0+X1)/2,(Y0+Y1)/2;ro=lambda p:(cx+(p[0]-cx)*math.cos(rt)-(p[1]-cy)*math.sin(rt),cy+(p[0]-cx)*math.sin(rt)+(p[1]-cy)*math.cos(rt),p[2])
        fc=[([(X0,Y0,Z0),(X1,Y0,Z0),(X1,Y0,Z1),(X0,Y0,Z1)],[U(1,0),U(1,1),U(0,1),U(0,0)]),([(X0,Y0,Z1),(X1,Y0,Z1),(X1,Y1,Z1),(X0,Y1,Z1)],[U(.1,.02),U(.1,.13),U(.9,.13),U(.9,.02)]),([(X1,Y0,Z0),(X1,Y1,Z0),(X1,Y1,Z1),(X1,Y0,Z1)],[PU(*p) for p in q]),([(X0,Y1,Z0),(X0,Y0,Z0),(X0,Y0,Z1),(X0,Y1,Z1)],[PU(*p) for p in q])]
        for p,u in fc:b.face([ro(a) for a in p],u,'books')
        return
    X0,X1=x,x+w;Y0,Y1=yf,yf+d;sh=math.tan(lean)*h
    p=[(X0,Y0,z),(X1,Y0,z),(X1+sh,Y0,z+h),(X0+sh,Y0,z+h)];k=[(a,Y1,c) for a,_,c in p]
    b.face(p,[U(*a) for a in q],'books');b.face([p[3],p[2],k[2],k[3]],[PU(*a) for a in q],'books')
    b.face([p[1],k[1],k[2],p[2]],[U(.4,0),U(.6,0),U(.6,.12),U(.4,.12)],'books');b.face([k[0],p[0],p[3],k[3]],[U(.4,0),U(.6,0),U(.6,.12),U(.4,.12)],'books')
def case(seed,W=BAY-PIER,H=TH-.12):
    random.seed(seed);b=MB();D=.5;th=.055
    for x in(-W/2+.05,-W/6,W/6,W/2-.05):b.box((x,0,H/2),(.10 if abs(x)>1.5 else .07,D+.03,H),'wood',.7)
    b.box((0,D/2-.015,H/2),(W,.03,H),'wood',.6);b.box((0,-.03,H-.09),(W+.04,D+.12,.18),'wood',.7);b.box((0,-.02,.06),(W+.02,D+.06,.12),'wood',.7);b.box((0,-.05,H-.20),(W+.02,D+.03,.05),'wood',.7)
    ns=6;z0=.12;gap=(H-.25-z0)/ns
    for r in range(ns):
        z=z0+r*gap
        if r:b.box((0,0,z),(W-.1,D-.02,th),'wood',.7)
        zb=z+(th/2 if r else 0);room=gap-th-.02
        for c in range(3):
            xa=-W/2+.11+c*(W/3)-.0*c;xb=xa+W/3-.13;x=xa+random.uniform(0,.05);mode=random.random();bw=random.choice([(.022,.05),(.03,.065),(.045,.085)])
            if mode<.045:continue
            while x<xb-.03:
                t=random.random()
                if t<.045:      # pile of lying books
                    h=random.uniform(.24,.33);zz=zb
                    if x+h>xb:break
                    for _ in range(random.randint(2,6)):
                        w=random.uniform(.03,.06)
                        if zz+w>zb+room:break
                        book(b,x+random.uniform(0,.03),zz,w,h,random.uniform(.18,.25),-D/2+random.uniform(.03,.10),flat=True);zz+=w+.001
                    x+=h+.06;continue
                if t<.075:x+=random.uniform(.05,.28);continue
                if t<.09:
                    w=random.uniform(.24,.36);h=min(room,random.uniform(.18,.28))
                    if x+w>xb:break
                    b.box((x+w/2,-D/2+.22,zb+h/2),(w,.34,h),'card');x+=w+.03;continue
                run=random.randint(4,16);hh=random.uniform(.62,.93)*room;cell=random.randrange(31) if random.random()<.45 else None;ln=0
                for i in range(run):
                    w=random.uniform(*bw)
                    if x+w>xb:break
                    h=hh if cell is not None else min(room,hh*random.uniform(.84,1.1));last=i==run-1 and random.random()<.35
                    lean=random.uniform(.10,.22) if last and x+w+.09<xb else 0
                    book(b,x+(.012 if last else 0),zb,w,h,random.uniform(.18,.26),-D/2+random.uniform(.02,.055),lean=-lean if 0 else lean,cell=cell);x+=w+.0015+(math.tan(lean)*h if lean else 0)
                else:continue
                break
    return b.obj(f'Bookcase_{seed}',None,link=False)
cases=[case(i) for i in range(1,8)]
print('case tris',[len(m.polygons)*2 for m in cases])
random.seed(5)
sd=lambda s,x:s*x
# floor + end walls
b=MB();L=NB*BAY
def grid(b,x0,x1,y0,y1,z,m,sc,n=1):b.face([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(x0*sc,y0*sc),(x1*sc,y0*sc),(x1*sc,y1*sc),(x0*sc,y1*sc)],m)
grid(b,-7,7,-BAY,L+1,0,'floor',.5);b.obj('Floor',cA)
b=MB();y=L+.3;b.box((0,y+.25,6),(14,.5,14),'stone',.5)
b.box((0,y-.02,1.6),(2.5,.1,3.2),'wood',.6);b.box((0,y-.05,3.3),(3.,.3,.3),'stone',.5)
for q in(-1,1):b.box((q*1.4,y-.05,1.6),(.3,.3,3.3),'stone',.5)
b.box((0,y-.08,1.6),(.03,.1,3.1),'dark');b.obj('End_Wall',cA)
# side walls (behind the shelves) with arched recess on the third tier of every second bay
def arch_wall(open_):
    b=MB();x=HX+.55;y0,y1=0,BAY;zt=ZS+.25
    if not open_:
        b.face([(x,y0,0),(x,y0,zt),(x,y1,zt),(x,y1,0)],[(0,0),(0,zt*.5),(BAY*.5,zt*.5),(BAY*.5,0)],'stone');return b
    c=BAY/2;r=1.55;zb=2*TH;zc=zt-.55-r
    b.face([(x,y0,0),(x,y0,zb),(x,y1,zb),(x,y1,0)],[(0,0),(0,zb*.5),(BAY*.5,zb*.5),(BAY*.5,0)],'stone')
    for ya,yb in((y0,c-r),(c+r,y1)):b.face([(x,ya,zb),(x,ya,zt),(x,yb,zt),(x,yb,zb)],[(ya*.5,zb*.5),(ya*.5,zt*.5),(yb*.5,zt*.5),(yb*.5,zb*.5)],'stone')
    n=20;A=[(c-r*math.cos(math.pi*i/n),zc+r*math.sin(math.pi*i/n)) for i in range(n+1)]
    for p,q in zip(A,A[1:]):b.face([(x,p[0],p[1]),(x,p[0],zt),(x,q[0],zt),(x,q[0],q[1])],[(p[0]*.5,p[1]*.5),(p[0]*.5,zt*.5),(q[0]*.5,zt*.5),(q[0]*.5,q[1]*.5)],'stone')
    P=[(c-r,zb)]+A+[(c+r,zb)];dp=1.3;l=0
    for p,q in zip(P,P[1:]):
        d=math.hypot(p[0]-q[0],p[1]-q[1]);b.face([(x,p[0],p[1]),(x,q[0],q[1]),(x+dp,q[0],q[1]),(x+dp,p[0],p[1])],[(0,l*.5),(0,(l+d)*.5),(.65,(l+d)*.5),(.65,l*.5)],'stone')
        # voussoir ring
        s1=1.13;pp=lambda a:(c+(a[0]-c)*s1,zc+(a[1]-zc)*s1 if a[1]>zc else a[1]);p2,q2=pp(p),pp(q);xf=x-.12
        b.face([(xf,p[0],p[1]),(xf,p2[0],p2[1]),(xf,q2[0],q2[1]),(xf,q[0],q[1])],[(0,l*.8),(.18,l*.8),(.18,(l+d)*.8),(0,(l+d)*.8)],'vault');b.face([(xf,p2[0],p2[1]),(x,p2[0],p2[1]),(x,q2[0],q2[1]),(xf,q2[0],q2[1])],[(0,l),(.1,l),(.1,l+d),(0,l+d)],'vault');b.face([(xf,q[0],q[1]),(x,q[0],q[1]),(x,p[0],p[1]),(xf,p[0],p[1])],[(0,l+d),(.1,l+d),(.1,l),(0,l)],'vault');l+=d
    b.face([(x+dp,c-r-.1,zb),(x+dp,c-r-.1,zt),(x+dp,c+r+.1,zt),(x+dp,c+r+.1,zb)],[(0,0),(0,1.6),(1.6,1.6),(1.6,0)],'dark');b.face([(x,c-r,zb),(x+dp,c-r,zb),(x+dp,c+r,zb),(x,c+r,zb)],[(0,0),(.6,0),(.6,1.5),(0,1.5)],'stone')
    return b
wO,wC=arch_wall(True).obj('Wall_Arch',None,link=False),arch_wall(False).obj('Wall_Plain',None,link=False)
# pier + capital + corbel
b=MB();px=HX+.12;b.box((px,0,ZS/2-.2),(.95,PIER,ZS-.4),'stone',.5,off=(0,0));b.box((px-.03,0,.25),(1.12,PIER+.14,.5),'stone',.5,off=(0,0))
for i,(e,h) in enumerate(((.10,.16),(.22,.14),(.34,.22))):b.box((px-e/2,0,ZS-.5+sum((.16,.14,.22)[:i])+h/2),(.95+e,PIER+e,h),'vault',.5,off=(0,0))
pier=b.obj('Pier',None,link=False)
def side(me,name,coll,y,s,z=0):  # mirror to the left side by rotation about the bay centre
    if s>0:return inst(me,name,coll,(0,y,z))
    return inst(me,name,coll,(0,y,z),math.pi)
open_bay=lambda i,s:(i+(0 if s>0 else 1))%2==1
for i in range(-1,NB):
    y=i*BAY
    for s in(1,-1):
        o=open_bay(i,s);side(wO if o else wC,'Wall',cA,y if s>0 else y+BAY,s)
        side(pier,'Pier',cA,y,s)
        for t in range(3):
            if t==2 and o:continue
            me=cases[random.randrange(7)];ob=bpy.data.objects.new('Bookcase',me);ob.location=(s*(HX+.26),y+BAY/2,t*TH+.0+(.06 if t else 0));ob.rotation_euler=(0,0,-math.pi/2 if s>0 else math.pi/2);cS.objects.link(ob)
for s in(1,-1):side(pier,'Pier',cA,L,s)
# vault bay with a skylight hole, ribs
hw=math.radians(23);na=28;b=MB();ang=[-math.pi/2+math.pi*k/na for k in range(na+1)];ang=sorted(set([round(a,5) for a in ang if abs(abs(a)-hw)>.06]+[-hw,hw]));ys=[0,.95,1.7,2.5,3.3,4.05,BAY]
for a,a2 in zip(ang,ang[1:]):
    for y,y2 in zip(ys,ys[1:]):
        if abs((a+a2)/2)<hw and .9<(y+y2)/2<4.1:continue
        P=lambda q,w:(RV*math.sin(q),w,ZS+RV*math.cos(q));b.face([P(a,y),P(a2,y),P(a2,y2),P(a,y2)],[(a*RV*.4,y*.4),(a2*RV*.4,y*.4),(a2*RV*.4,y2*.4),(a*RV*.4,y2*.4)],'vault')
vault=b.obj('Vault_Bay',None,smooth=True,link=False)
b=MB();rx=RV*math.sin(hw);rz=ZS+RV*math.cos(hw);zt=ZS+RV+.75;Y0,Y1=.95,4.05
for q in(-1,1):b.box((q*(rx+.09),2.5,(rz+zt)/2-.12),(.18,3.46,zt-rz+.25),'vault',.5)
for yy in(Y0-.09,Y1+.09):b.box((0,yy,(rz+zt)/2+.05),(2*rx+.36,.18,zt-rz-.1),'vault',.5)
zg=zt+.95
for q in(-1,1):
    b.face([(q*rx,Y0-.1,zt+.02),(q*rx,Y1+.1,zt+.02),(0,Y1+.1,zg+.02),(0,Y0-.1,zg+.02)],[(0,0),(1,0),(1,1),(0,1)],'sky')
    for k in range(9):yy=Y0+(Y1-Y0)*k/8;b.tube([(q*rx,yy,zt-.02),(0,yy,zg-.02)],.028 if k%4 else .05,'metal',4)
    for k in range(1,6):f=k/6;b.tube([(q*rx*(1-f),Y0,zt+(zg-zt)*f-.02),(q*rx*(1-f),Y1,zt+(zg-zt)*f-.02)],.02,'metal',4)
b.tube([(0,Y0,zg-.03),(0,Y1,zg-.03)],.06,'metal',4);b.box((0,Y0,zt),(2*rx+.2,.1,.12),'metal');b.box((0,Y1,zt),(2*rx+.2,.1,.12),'metal')
for yy in(Y0-.12,Y1+.12):b.face([(-rx,yy,zt),(rx,yy,zt),(0,yy,zg+.03)],[(0,0),(1,0),(.5,.5)],'sky')
sky=b.obj('Skylight',None,link=False)
b=MB();R1=RV-.34;w=.44;n=40
for k in range(n):
    a,a2=-math.pi/2+math.pi*k/n,-math.pi/2+math.pi*(k+1)/n;P=lambda q,r,y:(r*math.sin(q),y,ZS+r*math.cos(q));u,u2=a*RV*.5,a2*RV*.5
    b.face([P(a,R1,-w),P(a2,R1,-w),P(a2,R1,w),P(a,R1,w)],[(u,0),(u2,0),(u2,.44),(u,.44)],'stone')
    for q in(-1,1):p=[P(a,R1,q*w),P(a2,R1,q*w),P(a2,RV+.05,q*w),P(a,RV+.05,q*w)];b.face(p if q>0 else p[::-1],[(u,.5),(u2,.5),(u2,.7),(u,.7)] if q>0 else [(u,.7),(u2,.7),(u2,.5),(u,.5)],'stone')
rib=b.obj('Vault_Rib',None,link=False)
for i in range(-1,NB):inst(vault,'Vault',cA,(0,i*BAY,0));inst(sky,'Skylight',cA,(0,i*BAY,0));inst(rib,'Rib',cA,(0,i*BAY,0))
inst(rib,'Rib',cA,(0,L,0))
# walkway bay
b=MB();xi,xo=HX-1.2,HX+.05
b.face([(xi,0,0),(xo,0,0),(xo,BAY,0),(xi,BAY,0)],[(0,0),(2.5,0),(2.5,10),(0,10)],'grate')
b.box((xi,BAY/2,-.1),(.035,BAY,.24),'metal',.6);b.box((xi,BAY/2,.02),(.15,BAY,.025),'metal',.6);b.box((xi,BAY/2,-.215),(.15,BAY,.025),'metal',.6);b.box((xo-.1,BAY/2,-.06),(.06,BAY,.12),'metal',.6)
for y in(0.02,1.25,2.5,3.75):
    b.box(((xi+xo)/2,y,-.06),(xo-xi,.05,.1),'metal',.6);b.tube([(xi,y,0),(xi,y,1.05)],.022,'metal',6)
    b.tube([(xi,y,1.05),(xi,y,1.10)],.036,'metal',6)
    for k in range(3):b.tube([(xi+.06+k*0,y+.18+k*.35,-.21),(xi+.06,y+.18+k*.35,-.235)],.018,'metal',5)
for z in(.38,.72,1.05):b.tube([(xi,0,z),(xi,BAY,z)],.018 if z<1 else .026,'metal',6)
for y in(0.02,2.5):
    b.tube([(xo-.12,y,-1.15)]+[(xo-.12-(1.0)*(1-math.cos(t)),y,-1.15+.95*math.sin(t)) for t in [math.pi/2*k/8 for k in range(1,9)]],.032,'metal',5);b.box((xo-.14,y,-.6),(.05,.05,1.2),'metal')
    c=(xo-.38,y,-.42);b.tube([(c[0]+.17*math.cos(t),y,c[2]+.17*math.sin(t)) for t in [2*math.pi*k/14 for k in range(15)]],.016,'metal',5)
walk=b.obj('Walkway_Bay',None,link=False)
for i in range(-1,NB):
    for s in(1,-1):
        for t in(1,2):side(walk,'Walkway',cB,i*BAY if s>0 else (i+1)*BAY,s,t*TH)
# ladders
b=MB()
for q in(-.22,.22):b.tube([(0,q,0),(.55,q,3.5)],.024,'metal',6)
for k in range(11):f=(k+.7)/11.5;b.tube([(.55*f,-.22,3.5*f),(.55*f,.22,3.5*f)],.015,'metal',5)
lad=b.obj('Ladder',None,link=False)
for i,s in((0,-1),(1,1),(3,-1),(4,1),(6,-1),(7,1)):
    o=bpy.data.objects.new('Ladder',lad);o.location=(s*(HX-1.72),i*BAY+3.9,0);o.rotation_euler=(0,0,0 if s>0 else math.pi);cB.objects.link(o)
# ---- letters on cords
def letter(b,p,t,side_,cell,sz,rnd):
    # hang from p; t = cord tangent (horizontal)
    t=Vector((t[0],t[1],0)).normalized();n=Vector((-t.y,t.x,0));yaw=rnd.uniform(-.28,.28);roll=rnd.uniform(-.16,.16);pitch=rnd.uniform(-.14,.14)
    Rm=Matrix.Rotation(yaw,3,'Z')@Matrix((t,n,(0,0,1))).transposed()@Matrix.Rotation(roll,3,'Y')@Matrix.Rotation(pitch,3,'X');cu,cv=(cell%4)/4,1-(cell//4+1)/4;cur=rnd.uniform(-.05,.05);cur2=rnd.uniform(-.03,.05);n=5;G=[]
    for j in range(n+1):
        f=j/n;G.append([(p+Rm@Vector(((g-.5)*sz,(cur*((g-.5)*2)**2+cur2*f*f)*1.3,.02-f*sz)),(cu+g/4,cv+(1-f)/4)) for g in(0,.33,.67,1)])
    for a,c in zip(G,G[1:]):
        for k in range(3):q=[a[k],c[k],c[k+1],a[k+1]];b.face([x[0] for x in q],[x[1] for x in q],'letters')
    b.box(p+Vector((0,0,.0)),(.014,.02,.07),'wood')
rn=random.Random(21);b=MB();cr=MB();count=0
def cat(p,q,sag,n=30):p,q=Vector(p),Vector(q);return [p.lerp(q,i/n)-Vector((0,0,sag*4*(i/n)*(1-i/n))) for i in range(n+1)]
strings=[]
for i in range(NB):
    for k in range(3 if i<6 else 2):
        ya=i*BAY+rn.uniform(.4,4.6);yb=ya+rn.uniform(-3.2,3.2);za=rn.choice([2*TH+rn.uniform(.9,1.05),2*TH+rn.uniform(.9,1.05),ZS-rn.uniform(.2,.9),TH+1.05]);zb=za+rn.uniform(-.9,.9) if za>8 else rn.choice([2*TH+1.0,ZS-.5]) if za>5 else TH+1.05+rn.uniform(0,.0)
        xa=HX-1.2 if za<8.5 else HX-.4;xb=HX-1.2 if zb<8.5 else HX-.4
        if za<5 and i<1:za=zb=2*TH+1.0
        strings.append((( -xa,ya,za),(xb,yb,zb),rn.uniform(.8,1.7)))
for p,q,sg in strings:
    P=cat(p,q,sg);cr.tube(P,.007,'cord',4);Ln=(Vector(p)-Vector(q)).length;x=rn.uniform(.3,.9)/Ln
    while x<1-.4/Ln:
        f=x*30;i=int(f);pt=P[i].lerp(P[min(30,i+1)],f-i)
        if rn.random()<.93:letter(b,pt,P[min(30,i+1)]-P[i],1,rn.randrange(16),rn.uniform(.27,.38),rn);count+=1
        x+=rn.uniform(.25,.44)/Ln
b.obj('Letters',cL,smooth=True);cr.obj('Cords',cL)
r=MB()
for i in range(13):
    ya=rn.uniform(0,L*.8);s=rn.choice((-1,1));za=rn.choice([ZS+rn.uniform(0,2.5),2*TH+1.,TH+1.]);zb=rn.choice([TH+1.,2*TH+1.,ZS-.6]);xa=HX-1.2 if za<8.5 else math.sqrt(max(.1,(RV-.1)**2-(max(za,ZS)-ZS)**2)) if za>ZS else HX-.4
    r.tube(cat((-s*xa,ya,za),(s*(HX-1.2 if zb<8.5 else HX-.4),ya+rn.uniform(1,9),zb),rn.uniform(.3,1.9),40),.0105,'red',5)
r.obj('Red_Threads',cL,smooth=True);print('letters',count)
# ---- cobwebs
def web(k,sz):
    b=MB();n=6;f=lambda u,v:(((u-.5)*sz,-.10*sz*math.sin(math.pi*u)*math.sin(math.pi*v),(v-1)*sz))
    if k==1:f=lambda u,v:(u*sz,-.08*sz*u*(1-v)*1.4,(v-1)*sz)
    for i in range(n):
        for j in range(n):q=[(i/n,j/n),((i+1)/n,j/n),((i+1)/n,(j+1)/n),(i/n,(j+1)/n)];b.face([f(*a) for a in q],q,f'web{k}')
    return b.obj(f'Cobweb_{k}',None,smooth=True,link=False)
W=[web(k,1.) for k in range(3)]
def pw(k,loc,rz,sc,rx=0,mx=1):
    o=bpy.data.objects.new('Cobweb',W[k]);o.location=loc;o.rotation_euler=(rx,0,rz);o.scale=(sc*mx,sc,sc*rn.uniform(.85,1.3));cW.objects.link(o)
for i in range(NB):
    for s in(1,-1):
        for t in range(1,4):
            if rn.random()<.75:pw(1,(s*(HX-.42),i*BAY+rn.choice([.5]),t*TH-.2 if t<3 else ZS-.6),0 if s<0 else math.pi,rn.uniform(.8,1.5),mx=1)
            if rn.random()<.7:pw(2,(s*(HX-rn.uniform(.2,1.15)),i*BAY+rn.uniform(.6,4.4),t*TH-.22 if t<3 else ZS-.5),math.pi/2*s+rn.uniform(-.5,.5),rn.uniform(.8,1.9))
        if rn.random()<.75:pw(0,(s*(HX-1.22),i*BAY+rn.uniform(1,4),rn.choice([TH,2*TH])+1.1),math.pi/2+rn.uniform(-.2,.2),rn.uniform(.9,1.3))
    if rn.random()<.9:pw(2,(rn.uniform(-3.4,3.4),i*BAY+rn.uniform(-.3,.3),ZS+rn.uniform(3.4,4.6)),rn.uniform(-.4,.4),rn.uniform(1.6,3.))
    if rn.random()<.8:s=rn.choice((1,-1));pw(0,(s*rn.uniform(2.4,3.6),i*BAY+rn.uniform(0,2),ZS+rn.uniform(1.,2.6)),rn.uniform(-.5,.5),rn.uniform(1.8,2.8))
# ---- props: boxes, piles, reading tables, lamps
b=MB()
for i in range(NB):
    for s in(1,-1):
        for _ in range(rn.randint(2,5)):
            x=s*rn.uniform(2.1,4.3);y=i*BAY+rn.uniform(.3,4.8);w,d,h=rn.uniform(.35,.6),rn.uniform(.3,.45),rn.uniform(.22,.4);a=Matrix.Rotation(rn.uniform(-.5,.5),3,'Z')
            if rn.random()<.45:
                b.box((x,y,h/2),(w,d,h),'card',mt=a)
                if rn.random()<.4:b.box((x+.03,y,h*1.4),(w*.8,d*.85,h*.75),'card',mt=Matrix.Rotation(rn.uniform(-.5,.5),3,'Z'))
            else:
                z=0
                for _ in range(rn.randint(3,12)):
                    w=rn.uniform(.03,.06);book(b,x+rn.uniform(-.02,.02)-.15,z,w,rn.uniform(.26,.33),rn.uniform(.19,.25),y+rn.uniform(-.02,.02),flat=True,cell=rn.randrange(31));z+=w+.001
b.obj('Boxes_BookPiles',cP)
def table(x,y,rz):
    b=MB();b.box((0,0,.76),(1.9,.85,.06),'wood',.6)
    for q in(-.85,.85):
        for w in(-.34,.34):b.box((q,w,.37),(.08,.08,.74),'wood',.7)
    b.box((0,0,.68),(1.75,.7,.1),'wood',.6);z=.79
    for k in range(3):
        z=.79;bx=(-.8,-.1,.45)[k]
        for _ in range(rn.randint(2,7)):w=rn.uniform(.03,.06);book(b,bx,z,w,rn.uniform(.26,.33),.22,rn.uniform(-.3,-.05),flat=True,cell=rn.randrange(31));z+=w
    o=b.obj('Reading_Table',cP);o.location=(x,y,0);o.rotation_euler=(0,0,rz)
for x,y,rz in((-1.3,13,.1),(1.5,21,-.08),(-1.4,29,1.5),(1.2,37,.05)):table(x,y,rz)
# pendant lamp
b=MB();n=20
b.tube([(0,0,0),(0,0,4.2)],.012,'metal',5)
pr=[(.03,.02),(.06,-.02),(.10,-.05),(.26,-.15),(.30,-.19)]
for (r1,z1),(r2,z2) in zip(pr,pr[1:]):
    for k in range(n):
        a,a2=2*math.pi*k/n,2*math.pi*(k+1)/n;b.face([(r1*math.cos(a),r1*math.sin(a),z1),(r2*math.cos(a),r2*math.sin(a),z2),(r2*math.cos(a2),r2*math.sin(a2),z2),(r1*math.cos(a2),r1*math.sin(a2),z1)],[(0,0),(0,1),(1,1),(1,0)],'enamel')
for k in range(12):
    for j in range(6):
        f=lambda k,j:(.055*math.sin(math.pi*j/6)*math.cos(2*math.pi*k/12),.055*math.sin(math.pi*j/6)*math.sin(2*math.pi*k/12),-.15+.055*math.cos(math.pi*j/6));b.face([f(k,j),f(k,j+1),f(k+1,j+1),f(k+1,j)],[(0,0)]*4,'warm')
pend=b.obj('Pendant',None,link=False)
def light(tp,name,loc,e,col,**k):
    d=bpy.data.lights.new(name,tp);d.energy=e;d.color=col
    for a,v in k.items():setattr(d,a,v)
    o=bpy.data.objects.new(name,d);o.location=loc;cT.objects.link(o);return o
WARM=(1,.60,.28);COOL=(.70,.85,1.)
for i in(2,4,6,8):
    z=6.9;inst(pend,'Pendant',cP,(0,i*BAY,z)).scale=(1.15,1.15,(ZS+RV-.4-z)/4.2 if 0 else 2.0);light('POINT','Pendant_Light',(0,i*BAY,z-.42),130,WARM,shadow_soft_size=.08)
b=MB();b.box((0,0,0),(.05,.10,.26),'metal');b.tube([(0,0,-.05),(-.12,0,-.08),(-.15,0,.0)],.012,'metal',5)
for k in range(10):
    for j in range(6):
        f=lambda k,j:(-.15+.045*math.sin(math.pi*j/6)*math.cos(2*math.pi*k/10),.045*math.sin(math.pi*j/6)*math.sin(2*math.pi*k/10),.07+.075*math.cos(math.pi*j/6));b.face([f(k,j),f(k,j+1),f(k+1,j+1),f(k+1,j)],[(0,0)]*4,'warm')
sc=b.obj('Sconce',None,link=False)
for i in range(1,NB+1):
    for s in(1,-1):
        o=bpy.data.objects.new('Sconce',sc);o.location=(s*(HX-.42),i*BAY,2.15);o.rotation_euler=(0,0,0 if s>0 else math.pi);cP.objects.link(o);light('POINT','Sconce_Light',(s*(HX-.62),i*BAY,2.25),26,WARM,shadow_soft_size=.05)
for i in range(-1,NB):light('AREA','Skylight_Light',(0,i*BAY+2.5,ZS+RV+.55),820,COOL,shape='RECTANGLE',size=4.1,size_y=3.0)
w=bpy.data.worlds.new('World');S.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(.25,.36,.5,1);bg.inputs[1].default_value=.012
# fog
fm=bpy.data.materials.new('Dust_Fog');fm.use_nodes=True;nt=fm.node_tree;nt.nodes.clear();v=nt.nodes.new('ShaderNodeVolumePrincipled');o=nt.nodes.new('ShaderNodeOutputMaterial');v.inputs['Density'].default_value=.0075;v.inputs['Anisotropy'].default_value=.35;v.inputs['Color'].default_value=(.82,.9,1,1);nt.links.new(v.outputs[0],o.inputs['Volume']);M['fog']=fm
b=MB();b.box((0,L/2-2.5,8.2),(12.4,L+6.4,16.6),'fog');b.obj('Fog_Volume',cT)
def cam(n,loc,tgt,lens):
    d=bpy.data.cameras.new(n);d.lens=lens;d.clip_end=200;o=bpy.data.objects.new(n,d);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o);return o
c1=cam('Cam_Wide',(0,-3.2,4.75),(0,18,8.1),18);cam('Cam_Floor',(1.1,3.2,1.45),(-.5,20,4.6),24);cam('Cam_Walkway',(-4.35,5.4,2*TH+1.65),(2.2,18,6.4),24);cam('Cam_Letters',(-1.3,3.6,6.9),(1.6,11.5,7.7),42)
S.camera=c1;S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.use_denoising=True;S.cycles.max_bounces=6;S.cycles.diffuse_bounces=3;S.cycles.volume_bounces=0;S.cycles.transparent_max_bounces=24;S.cycles.sample_clamp_indirect=4;S.cycles.use_adaptive_sampling=True
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.55
S.render.resolution_x,S.render.resolution_y=2400,1030
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/lib3d/library.blend')
dg=bpy.context.evaluated_depsgraph_get();print('tris',sum(len(o.data.polygons)*2 for o in S.objects if o.type=='MESH'),'objs',len(S.objects))
