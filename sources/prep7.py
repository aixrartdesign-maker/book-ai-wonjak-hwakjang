# 12-26 소금 얼굴 맞춘 새 컷, 같은 벽 두 평면도, 데겔 책상
import cv2,numpy as np,glob,base64
from playwright.sync_api import sync_playwright
T='/tmp/claude-tool-results/e52a7ba7-324b-54a1-b2dc-1b56cd9b705e/mcp-Higgsfield-blob-'; I='/home/claude/textbook/img/'
g=lambda k:cv2.imread(glob.glob(T+f'*{k}*')[0])
def eye(a,x,y,r=20):
    m=np.zeros(a.shape[:2],np.float32); cv2.circle(m,(x,y),r,1,-1); m=cv2.GaussianBlur(m,(0,0),r/4)[...,None]; y_=cv2.cvtColor(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR)
    return (a*(1-m*.7)+y_*m*.7).astype('uint8')
S={'507':('9jlnny',(795,309,15)),'508':('gifpe7',(767,313,9)),'108':('c51e1v',(730,416,9)),'519':('xete17',(503,300,22)),'501':('66skrq',(772,322,16)),'523':('wb8c0d',(825,298,18)),'107':('o9dxt2',(742,347,18)),'510':('x6fgpn',None),'6':('pk7x3w',None),'4':('8f8a1m',None)}
for k,(b,e) in S.items():
    a=g(b); a=eye(a,*e) if e else a; cv2.imwrite(I+f'pm_g{k}.jpg',a,[1,92])
# 키와 크기 표
C=cv2.imread('/home/claude/cons/g_scale_src.jpg'); d=g('985fi2'); print(C.shape,d.shape)
f=np.full((d.shape[0]+2,d.shape[1]+2),0,np.uint8); dd=d.copy(); w=(d.min(2)>228).astype('uint8'); n,l=cv2.connectedComponents(w); bg=np.isin(l,[l[5,5],l[1500,800]])
al=cv2.GaussianBlur((~bg).astype('float32'),(0,0),1.2); al=np.clip((al-.5)*2,0,1); ys=slice(505,1866); xs=slice(175,1425); d,al=d[ys,xs],al[ys,xs]; hs=cv2.cvtColor(d,cv2.COLOR_BGR2HSV); sh=(hs[...,1]<70)&(hs[...,2]>95); sh[:al.shape[0]-600]=False; al[cv2.dilate(sh.astype('uint8'),np.ones((5,5)))>0]=0
np.save('/tmp/k/al.npy',al); s=114*4.4/d.shape[0]; d=cv2.resize(d,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); al=cv2.resize(al,(d.shape[1],d.shape[0]),interpolation=cv2.INTER_AREA)[...,None]
cols=np.where((C[300:640].min(2)<170).any(0))[0]; gaps=np.where(np.diff(cols)>60)[0]; x0=int(cols[gaps[-1]+1])-60; print('crt from',x0)
W=x0+70+d.shape[1]+60; N=np.full((C.shape[0],W,3),255,np.uint8); N[:,:x0]=C[:,:x0]
from PIL import Image,ImageDraw,ImageFont
from rembg import remove,new_session
def bro():
    p=Image.fromarray(g('1tum9h')[...,::-1]); o=remove(p,session=new_session('isnet-general-use')); m=np.array(o); al=m[...,3]; ys,xs=np.where(al>60); return m[ys.min():ys.max()+1,xs.min():xs.max()+1]
for cm in range(0,201,20): y=900-cm*4.4; cv2.rectangle(N,(x0-2,int(y-(1 if cm else 0))),(W-10,int(y+1)),(234,236,236),-1)
y1=900; h,w_=d.shape[:2]; r=N[y1-h:y1,x0+70:x0+70+w_].astype('f'); N[y1-h:y1,x0+70:x0+70+w_]=(r*(1-al)+d*al).astype('uint8')
B=bro(); hh=int(178*4.4); ww=int(B.shape[1]*hh/B.shape[0]); B=cv2.resize(B,(ww,hh),interpolation=cv2.INTER_AREA); X=(N[100:905].min(2)<150).any(0); cx=1300; N[:905,1130:1450]=255
for cm in range(0,201,20): y=900-cm*4.4; cv2.rectangle(N,(1129,int(y-(1 if cm else 0))),(1451,int(y+1)),(234,236,236),-1)
al2=B[...,3:4].astype('f')/255; x1=cx-ww//2; N[900-hh:900,x1:x1+ww]=(N[900-hh:900,x1:x1+ww]*(1-al2)+B[...,2::-1]*al2).astype('uint8')
P=Image.fromarray(N[...,::-1]); q=ImageDraw.Draw(P); q.text((x0+70+w_/2,924),'데겔 40cm, 책상 72cm',font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',30,index=1),fill=(23,23,26),anchor='ma'); P.save(I+'pm_g_scale.jpg',quality=93); print(P.size)
# 평면도
def plan(b,out,cones,labels):
    a=g(b); H,W=a.shape[:2]; bl=cv2.medianBlur(cv2.resize(a,(W//8,H//8)),41); bl=cv2.resize(bl,(W,H)); fl=np.abs(a.astype(int)-bl).max(2)<34; hs=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); fl=((hs[...,2]>150)&(hs[...,1]<45)); fl=cv2.morphologyEx(fl.astype('uint8'),cv2.MORPH_OPEN,np.ones((5,5))); n,l,st,_=cv2.connectedComponentsWithStats(fl); fl=(l==1+np.argmax(st[1:,4])).astype('f')
    fl=cv2.GaussianBlur(fl.astype(np.float32),(0,0),1.5); o=a.astype('f')
    for p,al_ in cones:
        m=np.zeros((H,W),np.float32); cv2.fillPoly(m,[np.array(p,np.int32)],1,cv2.LINE_AA); m=(m*fl*al_)[...,None]; o=o*(1-m)+np.array([58,49,179])*m
    u='data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',o.astype('uint8'),[1,93])[1]).decode()
    s=''
    for x,y,t,sub,an,bd in labels:
        dx=0
        if bd: s+=f'<circle cx="{x}" cy="{y-12}" r="29" fill="#b3313a"/><text x="{x}" y="{y+2}" font-size="36" font-weight="800" fill="#fff" text-anchor="middle">{bd}</text>'; dx=46
        s+=f'<text x="{x+dx}" y="{y}" font-size="37" font-weight="700" fill="#17171a" text-anchor="{an}">{t}</text>'+(f'<text x="{x+dx}" y="{y+41}" font-size="29" fill="#4a4a50" text-anchor="{an}">{sub}</text>' if sub else '')
    with sync_playwright() as p:
        br=p.chromium.launch(); q=br.new_page(viewport=dict(width=W,height=H)); q.set_content(f'<body style="margin:0"><svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Noto Sans CJK KR"><image href="{u}" width="{W}" height="{H}"/>{s}</svg>'); q.wait_for_timeout(300); q.screenshot(path=I+out,type='jpeg',quality=93); br.close()
A=[(1100,1090),(700,640),(1500,640)]; CL=[(690,1020),(1000,690),(1190,820)]; CR=[(1512,1020),(1190,690),(1010,820)]
plan('hmyyf4','pm_pl_a.jpg',[(A,.2),(CL,.26),(CR,.26)],[(1100,110,'LED 벽','폭 10m, 높이 3m','middle',''),(935,680,'책상, 데겔','','end',''),(1040,800,'소금','','end',''),(1365,725,'삽','80cm','start',''),(225,640,'실물 서가','','end',''),(1975,640,'실물 서가','','start',''),(1790,900,'편지 300통','','middle',''),(1230,1130,'와이드 24, 35mm','벽까지 6m','start','A'),(1650,960,'얼굴, 주로 85mm','눈높이','start','B'),(215,960,'옆모습 40, 50mm','달리로 옆을 따라간다','start','C')])
plan('ktmqfu','pm_pl_b.jpg',[(A,.2),([(690,1020),(1080,690),(1290,830)],.26),([(1512,1020),(1130,690),(920,830)],.26)],[(1100,110,'LED 벽','폭 10m, 높이 3m. 위와 같은 벽','middle',''),(960,800,'소금','','end',''),(1245,800,'물푸레','','start',''),(235,620,'실물 기둥','','end',''),(1955,620,'실물 기둥','','start',''),(340,840,'벤치','','end',''),(1245,698,'안전선. 바닥 테이프','','start',''),(1230,1130,'두 사람 함께','24, 35, 40mm. 벽까지 6m','start','A'),(215,960,'물푸레 얼굴','50, 85mm. 소금 뒤에서','start','B'),(1650,960,'소금 얼굴','65, 85mm. 물푸레 뒤에서','start','C')])
