from PIL import Image, ImageOps, ImageFilter, ImageChops, ImageDraw
import numpy as np, os, qrcode
I='img/'; D='/home/claude/deck/gen/'
def op(p): return Image.open(p).convert('RGB')
def sv(im,n,q=90): im.save(I+n+'.jpg',quality=q)
# 책 펼침면 → 좌우 쪽
for n in ['title','open','web','part','toc','chars','plate']:
    im=op(I+f'bk_sp_{n}.jpg'); sv(im.crop((41,41,725,1041)),f'bk_sp_{n}_L'); sv(im.crop((766,41,1450,1041)),f'bk_sp_{n}_R')
# 종이색 시트 → 흰 바탕
def white(n,out,pad=0,lo=0,hi=None):
    a=np.asarray(op(I+n+'.jpg')).astype(np.float32)
    g=a.mean(2); bg=np.percentile(g,85) if hi is None else hi
    corner=np.median(np.concatenate([a[:12].reshape(-1,3),a[-12:].reshape(-1,3)]),0)
    b=np.clip(a/np.maximum(corner,1)*262,0,255)
    im=Image.fromarray(b.astype('uint8'))
    if pad: im=ImageOps.expand(im,pad,'white')
    sv(im,out); return im
def trim(n,out,thr=245,m=6,box=None):
    im=op(I+n+'.jpg')
    if box: im=im.crop(box)
    a=np.asarray(im.convert('L'))<thr; ys=np.where(a.any(1))[0]; xs=np.where(a.any(0))[0]
    im=im.crop((max(0,xs[0]-m),max(0,ys[0]-m),xs[-1]+m,ys[-1]+m)); sv(im,out); print(out,im.size)
for n in ['sb1','sb2','sb3','kf','sbA1']: trim('an_'+n,'an_'+n+'_t')
for n in ['an_look2','an_look3','an_look4','an_look2b','an_look4b','an_sapdegel','an_mother','an_mother_t']: white(n,n+'_w')
# 표지 전후 분리
a=op(I+'cover_hist.jpg'); print('ch',a.size); b=op(I+'title_cmp.jpg'); print('tc',b.size)
# 포스터 1,2판
p=op(I+'poster_hist.jpg'); w=p.width/5
for k in (0,1): sv(p.crop((int(k*w)+5,6,int((k+1)*w)-5,p.height-6)),f'poster_v{k+1}')
# QR
for n,u in [('qr_novel','https://aixrartdesign-maker.github.io/book-bunbyeol-ui-sidae/'),('qr_repo','https://github.com/aixrartdesign-maker/book-ai-wonjak-hwakjang'),('qr_nrepo','https://github.com/aixrartdesign-maker/book-bunbyeol-ui-sidae'),('qr_book','https://aixrartdesign-maker.github.io/book-ai-wonjak-hwakjang/')]:
    q=qrcode.QRCode(border=2,box_size=12); q.add_data(u); q.make(); q.make_image().save(I+n+'.png')
# 교안 이미지
for f in ['bts','ck','cls','env','eye','flat','hero','led','look','pc_bro','pc_fox','pc_mom','pc_sogeum','props','sb1','sb3','sb4','sb5','sb6','xr']: sv(op(D+f+'.jpg'),'vp_'+f)
sv(op('/home/claude/deck/img/vp_train.jpg'),'vp_train')
# 간지 바탕
def fade(src,out):
    im=ImageOps.fit(op(src),(1400,1000),centering=(.5,.4)); a=np.asarray(im).astype(np.float32); h=1000
    t=np.clip((np.arange(h)-650)/350,0,1)[:,None,None]; sv(Image.fromarray((a*(1-t)+np.array([27,27,29])*t).astype('uint8')),out)
fade(D+'bts.jpg','vp_bts_pb'); fade(I+'an_A.jpg','an_A_pb')
for f in ['pl_066','pl_096','nw_e302','nw_e318']: pass
# 촬영 결함 비교(실제 원리대로 합성)
s=ImageOps.fit(op(D+'sb4.jpg'),(960,540)); A=np.asarray(s).astype(np.float32); y,x=np.mgrid[0:540,0:960]
bgm=np.clip((np.asarray(Image.new('L',(960,540),0)).astype(np.float32)),0,1)
mask=Image.new('L',(960,540),255); d=ImageDraw.Draw(mask); d.polygon([(0,130),(170,115),(395,190),(360,150),(360,60),(480,5),(600,60),(645,215),(810,340),(900,540),(0,540)],fill=0); mask=np.asarray(mask.filter(ImageFilter.GaussianBlur(5))).astype(np.float32)[...,None]/255
def out(arr,n): sv(Image.fromarray(np.clip(arr,0,255).astype('uint8')),n)
out(A,'qc_ok')
mo=(np.sin(x*0.42+0.0009*(y-270)**2)+np.sin(y*0.40+0.0007*(x-500)**2*0.6))*26; out(A+mask*(mo[...,None]*np.array([1.,.75,1.2])),'qc_moire')
band=np.where(((y+20)//54)%2==0,1.0,0.62); out(A*(1-mask)+A*mask*band[...,None]*1.12,'qc_scan')
B=A.copy(); B[260:]=np.roll(A[260:],96,axis=1); B=A*(1-mask)+B*mask; out(B,'qc_tear')
out(A*(1-mask)+(A*np.array([.72,.95,1.55])+np.array([4,14,40]))*mask,'qc_color')
g=A.mean(2,keepdims=True); out(A*(1-mask)+(g*.55+78)*mask,'qc_black')
sm=A*(1+0*mask); 
for cx in (96,288,480,672,864): sm[:,cx-1:cx+1]=sm[:,cx-1:cx+1]*(1-mask[:,cx-1:cx+1])+(sm[:,cx-1:cx+1]*.4)*mask[:,cx-1:cx+1]
for i,cx in enumerate((96,288,480,672,864)): sm[:,cx:cx+192]*= (1-mask[:,cx:cx+192]*(0.18 if i%2 else -0.12))
out(sm,'qc_seam')
# 컬러 → 흑백+남길 색
import cv2
im=np.asarray(op(D+'sb5.jpg')); hs=cv2.cvtColor(im,cv2.COLOR_RGB2HSV); h,sa,v=hs[...,0],hs[...,1],hs[...,2]
keep=(((h<=7)|(h>=172))&(sa>95)&(v>40))|((h>=8)&(h<=24)&(sa>120)&(v>150)); k=cv2.GaussianBlur(keep.astype(np.float32),(0,0),2)[...,None]
gr=im.mean(2,keepdims=True); sv(Image.fromarray((im*k+gr*(1-k)).astype('uint8')),'qc_keep'); sv(Image.fromarray(np.repeat(gr,3,2).astype('uint8')),'qc_bw')
# 픽셀 피치
def pitch(px,n):
    W=600; im=ImageOps.fit(op(D+'eye.jpg'),(W//px,W//px)); c=Image.new('RGB',(W,W),(12,12,14)); d=ImageDraw.Draw(c); q=im.load(); r=px*.40
    for j in range(W//px):
        for i in range(W//px): X=i*px+px/2;Y=j*px+px/2; d.ellipse([X-r,Y-r,X+r,Y+r],fill=tuple(min(255,int(t*1.25)) for t in q[i,j]))
    sv(c,n,93)
pitch(6,'pt_15'); pitch(10,'pt_26'); pitch(15,'pt_39')
a=op(I+'cover_hist.jpg'); sv(a.crop((25,25,636,921)),'cover_v1'); sv(a.crop((663,25,1278,921)),'cover_v2')
b=op(I+'title_cmp.jpg'); sv(b.crop((0,0,495,728)),'title_v1'); sv(b.crop((521,0,1016,728)),'title_v2')
for k,(cx,cy) in {'A':(620,480),'B':(700,480),'C':(590,480)}.items():
    im=op(I+f'an_{k}.jpg'); sv(im.crop((cx-190,cy-190,cx+190,cy+150)).resize((1140,1020),Image.LANCZOS),f'an_{k}_d')
