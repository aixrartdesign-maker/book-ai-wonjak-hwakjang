import numpy as np,random,math
from PIL import Image,ImageDraw,ImageFilter
R=np.random.default_rng(7);random.seed(7)
def nz(h,w,beta=2.,ax=1.,ay=1.,seed=0):
    r=np.random.default_rng(seed);f=np.fft.fft2(r.standard_normal((h,w)));fy=np.fft.fftfreq(h)[:,None]*h*ay;fx=np.fft.fftfreq(w)[None]*w*ax
    k=np.sqrt(fx*fx+fy*fy);k[0,0]=1;a=np.real(np.fft.ifft2(f/k**(beta/2)));a=(a-a.mean())/a.std();return a
def sv(n,a): Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8)).save(f"tex/{n}",quality=92)
def nrm(n,h,s):
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*s;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*s
    v=np.stack([-dx,dy,np.ones_like(h)],2);v/=np.linalg.norm(v,axis=2,keepdims=True);sv(n,v*.5+.5)
L=lambda c:np.array(c,float)/255
sg=lambda x:1/(1+np.exp(-x))
N=1024
# wood (grain along U)
g=nz(N,N,1.6,ax=9,ay=1,seed=1);g2=nz(N,N,1.2,ax=22,ay=.6,seed=2);d=nz(N,N,2.4,seed=3)
t=sg(g*1.1+g2*.5)[...,None];c=L([44,30,22])*(1-t)+L([98,70,50])*t;c*= (1+.16*d)[...,None];sc=(nz(N,N,1.,ax=16,ay=1,seed=4)>2.1)[...,None];c=np.where(sc,c*1.5+.05,c)
sv("wood_c.jpg",c);nrm("wood_n.png",g*.5+g2*.5,.55)
# stone blocks 4 rows x 2 cols per 2m tile
yy,xx=np.mgrid[0:N,0:N]/N;row=np.floor(yy*4).astype(int);xo=(xx*2+(row%2)*.5)%2;u=xo%1;v=(yy*4)%1;col=np.floor(xo).astype(int)
wob=nz(N,N,2.2,seed=5)*.006
e=np.minimum(np.minimum(u,1-u)*.5*2,np.minimum(v,1-v)*.5)+wob;m=np.clip((e-.012)/.03,0,1);m=m*m*(3-2*m)
tone=R.uniform(.82,1.12,(4,2))[row,col];n1=nz(N,N,1.9,seed=6);n2=nz(N,N,.9,seed=8);st=np.clip(nz(N,N,2.6,ax=2.2,ay=.5,seed=9),-2,2)
b=(tone*(1+.10*n1+.07*n2+.10*st))[...,None];c=L([128,126,122])*b;c=c*(.42+.58*m[...,None])
sv("stone_c.jpg",c);nrm("stone_n.png",m*2.2+n1*.35+n2*.16,1.6)
# plaster vault
n1=nz(N,N,2.1,seed=11);n2=nz(N,N,1.,seed=12);cr=np.abs(nz(N,N,2.3,seed=13));cr=np.clip(1-cr*26,0,1)*(nz(N,N,2.4,seed=14)>.5)
c=L([112,112,110])*(1+.15*n1+.05*n2)[...,None]*(1-.45*cr[...,None]);sv("vault_c.jpg",c);nrm("vault_n.png",n1*.6+n2*.12-cr,1.2)
# metal
n1=nz(N,N,1.9,seed=15);r=sg((nz(N,N,1.7,seed=16)-.7)*5)[...,None];c=L([56,58,60])*(1+.14*n1)[...,None]*(1-r)+L([98,58,40])*(1+.2*n1)[...,None]*r;sv("metal_c.jpg",c);nrm("metal_n.png",n1*.25+r[...,0]*.6,.9)
# floor slabs
u=(xx*2)%1;v=(yy*2)%1;e=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v))+nz(N,N,2.2,seed=17)*.004;m=np.clip((e-.006)/.012,0,1)
n1=nz(N,N,2.2,seed=18);n2=nz(N,N,1.,seed=19);tn=R.uniform(.85,1.1,(2,2))[(yy*2).astype(int),(xx*2).astype(int)]
c=L([98,94,88])*(tn*(1+.14*n1+.06*n2))[...,None]*(.45+.55*m[...,None]);sv("floor_c.jpg",c);nrm("floor_n.png",m*1.2+n1*.3+n2*.1,1.)
rr=np.clip(.55+.16*n1,.25,.95);sv("floor_r.png",np.stack([rr]*3,2))
# grating (alpha)
G=256;im=np.zeros((G,G,4),np.uint8);im[...,:3]=(54,52,50)
for i in range(8): im[:,i*32:i*32+7,3]=255
for i in range(2): im[i*128:i*128+9,:,3]=255
Image.fromarray(im).save("tex/grate.png")
# book spines 8x4
S=2048;cw,ch=256,512;P=[(92,48,38),(70,58,46),(112,88,62),(52,58,60),(128,108,82),(64,38,32),(84,76,62),(48,52,44),(146,128,100),(78,44,40),(60,48,40),(104,74,50),(56,62,68),(118,98,70),(72,66,56),(90,60,44)]
A=Image.new("RGB",(S,S))
for i in range(32):
    col=P[i%16];k=random.uniform(.75,1.15);cell=Image.new("RGB",(cw,ch),tuple(int(min(255,x*k)) for x in col));D=ImageDraw.Draw(cell)
    if i==31:
        cell=Image.new("RGB",(cw,ch),(176,158,126));D=ImageDraw.Draw(cell)
        for x in range(0,cw,3):D.line([(x,0),(x,ch)],fill=(random.randint(120,190),)*1+(random.randint(110,165),)+(random.randint(85,125),))
    else:
        for y in random.sample([40,60,110,150,360,400,440,470],random.randint(2,5)):
            D.rectangle([0,y,cw,y+random.choice([4,6,12])],fill=tuple(int(x*random.choice([.55,.65,1.5])) if x*1.5<255 else 230 for x in col))
        if random.random()<.75:
            y=random.choice([90,170,250]);h=random.choice([80,110,150]);lab=random.choice([(188,172,138),(160,142,108),(44,30,26),(172,160,132)])
            D.rectangle([26,y,cw-26,y+h],fill=lab);ink=(60,48,38) if sum(lab)>200 else (168,140,84)
            for q in range(3):
                w=random.randint(50,95);D.rectangle([cw//2-w,y+18+q*24,cw//2+w,y+24+q*24],fill=ink)
    a=np.asarray(cell,float)/255;j=i*7
    a*=(1+.13*nz(ch,cw,1.8,seed=100+i)+.07*nz(ch,cw,.8,seed=200+i))[...,None]
    X=np.abs(np.linspace(-1,1,cw))[None,:,None];a=a*(1-.35*X**4)+.10*(X>.9)*(nz(ch,cw,1.4,seed=300+i)>.3)[...,None]
    Y=np.linspace(0,1,ch)[:,None,None];a=a*(1-.25*(Y>.94))+.08*(Y<.03)
    A.paste(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)),((i%8)*cw,(i//8)*ch))
A.save("tex/books_c.jpg",quality=92)
# letters 4x4
C=512;A=Image.new("RGBA",(2048,2048),(0,0,0,0))
for i in range(16):
    env=i in(3,6,9,14);w,h=(480,320) if env else (random.randint(340,392),480)
    m=Image.new("L",(w,h),255);D=ImageDraw.Draw(m)
    if not env:
        for _ in range(26):
            s=random.randint(0,3);p=random.randint(0,max(w,h));r=random.randint(3,12);x,y=[(p,0),(p,h),(0,p),(w,p)][s];D.ellipse([x-r,y-r,x+r,y+r],fill=0)
    b=random.choice([(214,196,158),(202,182,142),(222,208,176),(190,168,128)])
    n=nz(h,w,2.5,seed=400+i);n2=nz(h,w,1.,seed=430+i);a=np.array(b)/255*(1+.09*n+.03*n2)[...,None]
    yy2,xx2=np.mgrid[0:h,0:w];ed=np.minimum(np.minimum(xx2,w-xx2),np.minimum(yy2,h-yy2))/60.;ed=np.clip(1-ed+.25*n,0,1)[...,None]**2;a=a*(1-ed*.5*np.array([.6,.8,1.]))
    sx,sy,sr=random.randint(60,w-60),random.randint(60,h-60),random.randint(30,70);q=np.abs(np.hypot(xx2-sx,yy2-sy)-sr);a=a*(1-.22*np.exp(-(q/5)**2))[...,None]
    im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8));D=ImageDraw.Draw(im)
    if env:
        D.line([(0,0),(w/2,h*.58),(w,0)],fill=(120,98,66),width=4);D.line([(0,h),(w*.4,h*.47)],fill=(150,128,92),width=2);D.line([(w,h),(w*.6,h*.47)],fill=(150,128,92),width=2)
        if i%2:D.ellipse([w/2-26,h*.58-26,w/2+26,h*.58+26],fill=(132,28,30));D.ellipse([w/2-16,h*.58-16,w/2+16,h*.58+16],outline=(92,14,18),width=3)
    else:
        ink=random.choice([(58,44,34),(44,42,52),(74,54,38)]);y=60
        while y<h-60:
            x=44;xe=w-44-random.randint(0,60)-(120 if random.random()<.15 else 0)
            while x<xe:
                l=random.randint(16,52);pts=[(x+k*3,y+random.uniform(-6,5)*(1.6 if random.random()<.15 else 1)) for k in range(l//3)]
                if len(pts)>1:D.line(pts,fill=ink,width=2)
                x+=l+10
            y+=random.choice([20,20,22,34])
        if i%5==0:D.ellipse([w-120,h-110,w-60,h-50],fill=(128,34,34))
    im.putalpha(m);A.alpha_composite(im,((i%4)*C+(C-w)//2,(i//4)*C+(0 if not env else 0)+8))
# bleed colour under alpha
bg=Image.new("RGBA",A.size,(190,170,132,255));rgb=Image.alpha_composite(bg,A).convert("RGB");rgb.putalpha(A.split()[3]);rgb.save("tex/letters.png")
# webs
import cairocffi as cairo
for k in range(3):
    W=1024;s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,W);c=cairo.Context(s);random.seed(50+k);c.set_line_cap(cairo.LINE_CAP_ROUND)
    if k<2:
        ox,oy=(W*.5,W*.42) if k==0 else (10,10);n=19 if k==0 else 9
        an=sorted([(i+random.uniform(-.3,.3))/n*(2*math.pi if k==0 else math.pi/2) for i in range(n)]) if k==0 else [i/(n-1)*math.pi/2 for i in range(n)]
        ln=[random.uniform(.34,.5)*W if k==0 else random.uniform(.7,.97)*W for _ in an]
        c.set_source_rgba(1,1,1,.8)
        for a,l in zip(an,ln):c.set_line_width(random.uniform(1.2,2.2));c.move_to(ox,oy);c.line_to(ox+l*math.cos(a),oy+l*math.sin(a));c.stroke()
        for q in range(26):
            f=(q+1.5)/28;pr=list(zip(an,ln));
            for (a,l),(a2,l2) in zip(pr,pr[1:]+([(pr[0][0]+2*math.pi,pr[0][1])] if k==0 else [])):
                if random.random()<.13+.3*(f>.8):continue
                p=(ox+l*f*math.cos(a),oy+l*f*math.sin(a));p2=(ox+l2*f*math.cos(a2),oy+l2*f*math.sin(a2));mx,my=(p[0]+p2[0])/2,(p[1]+p2[1])/2;sag=.86 if k==0 else .94
                c.set_source_rgba(1,1,1,random.uniform(.25,.65));c.set_line_width(random.uniform(.8,1.6));c.move_to(*p);qx,qy=ox+(mx-ox)*sag,oy+(my-oy)*sag;c.curve_to(qx,qy,qx,qy,*p2);c.stroke()
    else:
        for _ in range(230):
            x=random.uniform(0,W);x2=W/2+(x-W/2)*random.uniform(.0,.55)+random.uniform(-60,60);y2=random.uniform(.35,1)*W
            c.set_source_rgba(1,1,1,random.uniform(.12,.5));c.set_line_width(random.uniform(.7,1.7));c.move_to(x,0);c.curve_to(x,y2*.4,x2,y2*.6,x2,y2);c.stroke()
        for _ in range(170):
            x,y=random.gauss(W/2,W*.17),random.uniform(20,W*.7);c.set_source_rgba(1,1,1,random.uniform(.1,.35));c.set_line_width(1);c.move_to(x,y);c.curve_to(x+30,y+22,x+60,y+22,x+random.uniform(60,140),y+random.uniform(-20,30));c.stroke()
    al=np.ndarray((W,W,4),np.uint8,np.frombuffer(s.get_data(),np.uint8))[...,3] if 0 else np.frombuffer(bytes(s.get_data()),np.uint8).reshape(W,W,4)[...,3]
    o=np.full((W,W,4),205,np.uint8);o[...,3]=al;Image.fromarray(o).save(f"tex/web{k}.png")
