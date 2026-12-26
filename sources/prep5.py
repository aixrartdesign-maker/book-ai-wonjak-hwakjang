# 장비 사진 배경을 흰색으로: 배경 밝기 면을 추정해 나눈다(그림자는 옅게 남는다)
import cv2,numpy as np,os
B=os.path.dirname(os.path.abspath(__file__))+'/'
def white(n):
    a=cv2.imread(B+'bak/r3/'+n+'.jpg').astype(np.float32); h,w=a.shape[:2]
    g=a.min(2); sat=a.max(2)-g
    m=((g>196)&(sat<10)).astype(np.uint8); m=cv2.erode(m,np.ones((5,5)))
    k,l=cv2.connectedComponents(m); edge=set(np.unique(np.r_[l[0],l[-1],l[:,0],l[:,-1]]))-{0}
    bg=np.isin(l,list(edge)); y,x=np.mgrid[0:h,0:w]; x=x/w-.5; y=y/h-.5
    F=lambda x,y:np.stack([np.ones_like(x),x,y,x*x,y*y,x*y,x**3,y**3,x*x*y,x*y*y],-1)
    A=F(x[bg],y[bg])[::7]; v=a.mean(2)[bg][::7]; ok=np.ones(len(v),bool)
    for _ in range(4): c=np.linalg.lstsq(A[ok],v[ok],rcond=None)[0]; r=v-A@c; ok=r>-3
    s=(F(x,y)@c)[...,None]; o=a/(s-5)*255
    o=np.where(o>236,236+(o-236)*1.25,o)
    cv2.imwrite(B+'img/'+n+'.jpg',np.clip(o,0,255).astype(np.uint8),[1,93])
for n in ['cam_all']+['eq%d'%i for i in range(1,10)]: white(n)
# '슬픔' 컷: 배우의 오른쪽 눈(사진 왼쪽)을 은회색으로
def eye():
    a=cv2.imread(B+'bak/r3/ac_4.jpg').astype(np.float32); h,w=a.shape[:2]; cx,cy,R=185.,246.5,12.6
    S=4; y0,y1,x0,x1=225,268,160,210; c=cv2.resize(a[y0:y1,x0:x1],None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); H,W=c.shape[:2]
    y,x=np.mgrid[0:H,0:W]; x=(x+.5)/S-.5+x0; y=(y+.5)/S-.5+y0; d=np.hypot(x-cx,y-cy)/R
    top=239.6+((x-cx)/15)**2*4.0; bot=255.0-((x-cx)/15)**2*5.0
    sm=lambda v,a,b:np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1))
    m=(1-sm(d,.80,1.08))*sm(y,top,top+2.2)*(1-sm(y,bot-1.2,bot+.6))
    ang=np.arctan2(y-cy,x-cx); tex=1+.07*np.sin(ang*23)+.05*np.sin(ang*41+1)
    base=np.array([104,99,92],np.float32)*(tex*(1-.42*sm(d,.72,1.0))*(.25+.75*sm(y,top,top+10)))[...,None]
    pup=sm(d,.30,.44)[...,None]; iris=base*pup+np.array([20,18,18],np.float32)*(1-pup)
    g=np.exp(-(((x-cx-1.8)/1.3)**2+((y-243.6)/1.0)**2))[...,None]; iris=iris*(1-g*.85)+170*g*.85
    lum=c.mean(2,keepdims=True); k=np.clip((lum-95)/60,0,1); iris=iris*(1-k)+np.maximum(c,iris)*k
    o=c*(1-m[...,None])+iris*m[...,None]
    a[y0:y1,x0:x1]=cv2.resize(o,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA); cv2.imwrite(B+'img/ac_4.jpg',np.clip(a,0,255).astype(np.uint8),[1,96])
eye()
