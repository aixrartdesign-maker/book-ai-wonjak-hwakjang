import cv2,numpy as np
from scipy.ndimage import gaussian_filter1d as g1, gaussian_filter
from skimage.measure import marching_cubes
f=cv2.imread('m.png',0)>0; im=cv2.imread('/home/claude/short10/look3_salt.jpg')
F,S,B=(40,66,173,660),(416,66,138,660),(569,66,171,661); PX=1.65/660
def runs(row,mn=3):
    d=np.diff(np.r_[0,row.astype(int),0]); a=np.where(d==1)[0]; b=np.where(d==-1)[0]; return [(p,q) for p,q in zip(a,b) if q-p>=mn]
fm=f[F[1]:F[1]+660,F[0]:F[0]+F[2]]; sm=f[S[1]:S[1]+660,S[0]:S[0]+S[2]]
# axis: centre of the neck in each view
bm=f[B[1]:B[1]+660,B[0]:B[0]+B[2]]; q_=runs(bm[570]); cxF=90.; cxS=68.; cxB=(q_[0][0]+q_[-1][1])/2; print('axis',cxB)
for r in range(659,-1,-1):
    for M_ in(fm,sm):
        if not runs(M_[r],3): M_[r]=M_[r+1] if r<650 and runs(M_[r+1],3) else M_[r-1]
HEM=538   # first row where legs separate
for r in range(500,600,10): print(r,runs(fm[r]),runs(sm[r]))
n=8; dx=.0055
xs=np.arange(-.30,.301,dx); ys=np.arange(-.26,.261,dx); X,Y=np.meshgrid(xs,ys,indexing='ij')
fm[HEM-90:HEM+6]=np.where(np.arange(HEM-90,HEM+6)[:,None]<HEM+0,fm[HEM-90:HEM+6],fm[HEM-90:HEM+6])
def build(rows,part):
    vol=np.full((len(xs),len(ys),len(rows)+4),-.03,np.float32)
    side=[(min(a for a,b in runs(sm[r])),max(b for a,b in runs(sm[r]))) for r in range(660)]
    sa=g1(np.array([s[0] for s in side],float),2); sb=g1(np.array([s[1] for s in side],float),2)
    for k,r in enumerate(rows):
        r=int(r); rs=r; r=max(r,HEM+6) if part!='body' else r; rr=runs(fm[r])
        if part=='body': rr=[(min(a for a,b in rr),max(b for a,b in rr))]
        for i,(a,b) in enumerate(rr):
            if part=='L' and (a+b)/2>cxF: continue
            if part=='R' and (a+b)/2<cxF: continue
            ax=(b-a)/2*PX; cx=((a+b)/2-cxF)*PX; ay=(sb[r]-sa[r])/2*PX; cy=((sa[r]+sb[r])/2-cxS)*PX
            if part!='body' and r<626: ay=min(ay,ax*1.25)
            p=2.3 if part=='body' else 2.
            q=(np.abs((X-cx)/ax)**p+np.abs((Y-cy)/ay)**p)**(1/p); vol[:,:,k+2]=np.maximum(vol[:,:,k+2],(1-q)*min(ax,ay))
    vol=gaussian_filter(vol,(.8,.8,.9)); v,t,_,_=marching_cubes(vol,0,spacing=(dx,dx,1)); 
    z=1.65-(np.interp(v[:,2],np.arange(len(rows))+2,rows))*PX; v=np.c_[v[:,0]+xs[0],v[:,1]+ys[0],z]; return v,t[:,::-1]
out={}
out['body']=build(np.arange(0,HEM+4,2),'body'); out['L']=build(np.arange(HEM-60,660,2),'L'); out['R']=build(np.arange(HEM-60,660,2),'R')
W,H=im.shape[1],im.shape[0]
for k,(v,t) in out.items():
    n=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    if (n*(v[t].mean(1)-v.mean(0))).sum()<0: t=t[:,::-1]; n=-n
    vn=np.zeros_like(v); [np.add.at(vn,t[:,j],n) for j in range(3)]; vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9
    N=vn[t].mean(1); V=v[t]; row=(1.65-V[...,2])/PX
    uf=F[0]+cxF+V[...,0]/PX; us=S[0]+cxS+V[...,1]/PX; ub=B[0]+cxB-V[...,0]/PX
    hd=(V[...,2].mean(1)>1.40); sel=np.where(np.abs(N[:,0])>np.where(hd,.74,.86),1,np.where(N[:,1]<0,0,2))
    sel[(sel==1)&hd&(V[...,1].mean(1)/PX+cxS<64)]=0
    u=np.where(sel[:,None]==0,uf,np.where(sel[:,None]==1,us,ub)); 
    # keep inside silhouette
    for r0 in range(1): pass
    vv=np.clip(row,1,658)+66
    fi=u.astype(int).clip(0,W-1); ri=vv.astype(int)
    box=[F,S,B]
    er=cv2.erode(f.astype(np.uint8),np.ones((5,5)))
    for s_ in range(3):
        x0,_,w_,_=box[s_]
        for r in range(66,726):
            q=np.where(er[r,x0:x0+w_])[0]
            continue
            mk=(sel[:,None]==s_)&(ri==r); u[mk]=np.clip(u[mk],x0+q[0],x0+q[-1])
    np.savez(k+'.npz',v=v,t=t,uv=np.stack([u/745,1-(vv-60)/672],-1)); print(k,len(v),len(t))
# texture: fill background with nearest figure colour, upscale
m=(f*255).astype(np.uint8); m=cv2.erode(m,np.ones((7,7))); inp=im.copy()
_,lab=cv2.distanceTransformWithLabels(255-m,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); idx=np.zeros((lab.max()+1,2),int); yy,xx=np.where(m>0); idx[lab[yy,xx]]=np.c_[yy,xx]; q=idx[lab]; inp=im[q[...,0],q[...,1]]
cv2.imwrite('salt_tex.png',cv2.resize(inp[60:732,:745],None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4)) 
