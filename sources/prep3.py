# 새 그림 정리(2차 개정)
import cv2,numpy as np,colorsys
S='v2src/';O='img/'
rd=lambda n:cv2.imread(S+n+'.jpg'); wr=lambda n,a,q=90:cv2.imwrite(O+n+'.jpg',a,[1,q])
def white(a,lo=225):   # 옅은 종이색을 흰색으로
    f=a.astype(np.float32); return np.clip(f*255/lo,0,255).astype('uint8')
# 소금 판화
a=rd('sg'); g=cv2.cvtColor(a,6); ys,xs=np.where(g<200); a=a[ys.min()-10:ys.max()+10,xs.min()-10:xs.max()+10]; wr('ill_sogeum',cv2.cvtColor(cv2.cvtColor(a,6),8))
# 콘티 여섯 칸
a=rd('sk6'); X=[(46,566),(588,1108),(1130,1652)]; Y=[(74,452),(504,884)]
k=1
for y in Y:
    for x in X: wr(f'sk_{k}',white(a[y[0]:y[1],x[0]:x[1]],238)); k+=1
a=rd('skv'); wr('sk_v',white(a[40:1740,0:1000],240)); a=rd('s921'); wr('sk_921',white(a[40:1740,55:945],232))
wr('sk_219',white(rd('s219'),236)); a=rd('s360'); wr('sk_360',white(a[44:744],236))
for n in 'trb d25 gs mini fant foxm loc2 sapr cos kim ori'.split(): wr('vq_'+n,rd(n))
a=rd('jew'); wr('vq_jew',a[100:825,130:1097])
wr('vq_flat',rd('flat2')); wr('vp_fan',rd('fant'))
a=rd('asset'); a=white(a,248); wr('vq_asset',a[250:770])
# AR: 실제 무대에 비친 탑 지우기
a=rd('xrar'); m=np.zeros(a.shape[:2],'uint8'); cv2.fillPoly(m,[np.array([[118,470],[118,395],[140,335],[176,335],[208,410],[208,470]])],255)
b=cv2.inpaint(a,m,9,cv2.INPAINT_TELEA); bl=cv2.GaussianBlur(b,(0,0),7); mm=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),3)[...,None]; b=(b*(1-mm)+bl*mm).astype('uint8'); wr('vq_xrar',b)
# 표정 여섯
a=rd('act'); X=[(22,562),(581,1119),(1139,1679)]; Y=[(22,557),(576,1112)]; k=1
for y in Y:
    for x in X: wr(f'ac_{k}',a[y[0]:y[1],x[0]:x[1]]); k+=1
a=rd('cams'); wr('cam_all',a[230:640])
a=rd('dof'); wr('dof_deep',a[182:640,300:832]); wr('dof_shal',a[182:640,1146:1678])
# 제작진 누끼
a=white(rd('crew'),250); H,W=a.shape[:2]
for i in range(8):
    r,c=divmod(i,4); t=a[r*H//2:(r+1)*H//2, c*W//4:(c+1)*W//4]; g=cv2.cvtColor(t,6); ys,xs=np.where(g<215); wr(f'crew_{i+1}',t[max(0,ys.min()-6):ys.max()+6,max(0,xs.min()-6):xs.max()+6],94)
# 짝눈: 화면 오른쪽 눈을 짙은 갈색으로
def eye(f,cx,cy,r,src=None):
    a=cv2.imread(O+f+'.jpg').astype(np.float32); y,x=np.mgrid[0:a.shape[0],0:a.shape[1]]; d=np.hypot(x-cx,y-cy)
    m=np.clip((r-d)/(r*.18)+.5,0,1); g=a.mean(2); lum=g/max(1,np.percentile(g[d<r],80)); m*=np.clip((g-28)/20,0,1)
    br=np.stack([lum*13,lum*22,lum*38],2)*(0.8+.3*np.clip(d/r,0,1))[...,None]
    hi=((np.hypot(x-(cx-r*.3),y-(cy-r*.35))<r*.16)*1.0)[...,None]; br=br*(1-hi)+hi*150
    cv2.imwrite(O+f+'.jpg',np.clip(a*(1-m[...,None])+br*m[...,None],0,255).astype('uint8'),[1,93])
for f in ('qc_ok','qc_color','qc_tear','qc_moire','qc_scan','qc_seam'): eye(f,447.4,183,7.2)
eye('vp_sb4',745.5,307,11.8)
# 화이트밸런스 세 장
a=cv2.imread(O+'dof_shal.jpg').astype(np.float32)
for n,(b,g,r) in {'wb_32':(1.34,1.0,.72),'wb_56':(1,1,1),'wb_75':(.74,.98,1.22)}.items(): wr(n,np.clip(a*np.array([b,g,r]),0,255).astype('uint8'))
# 노출 세 장
for n,k in {'ex_lo':.38,'ex_ok':1,'ex_hi':2.1}.items(): wr(n,np.clip(255*np.power(np.clip(a/255*k,0,1),1),0,255).astype('uint8'))
