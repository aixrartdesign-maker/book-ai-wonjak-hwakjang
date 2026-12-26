# 화면 다시 그림(언리얼 조명·시퀀서·블루프린트, 카메라 메뉴), 스코프, 사이트 화면
import base64,cv2,numpy as np
from playwright.sync_api import sync_playwright
I='/home/claude/textbook/img/'
b=lambda p:'data:image/jpeg;base64,'+base64.b64encode(open(I+p+'.jpg','rb').read()).decode()
CSS='''*{box-sizing:border-box;margin:0}body{background:#161618;color:#d3d3d8;font:19px "Noto Sans CJK KR"}
.p{background:#1f1f22;border-radius:6px;overflow:hidden}.h{height:44px;line-height:44px;padding:0 18px;background:#29292d;color:#f0f0f4;font-weight:700;font-size:18px}
.r{display:flex;justify-content:space-between;padding:9px 18px}.r span:last-child{color:#a2a2aa}.on{background:#5a2227;color:#fff}.on span:last-child{color:#f3c3c7!important}'''
row=lambda a,c='',o=0:f'<div class="r{" on" if o else ""}"><span>{a}</span><span>{c}</span></div>'
LIGHT=f'''<style>{CSS}</style><div style="display:grid;grid-template-columns:1fr 470px;gap:10px;padding:10px;height:800px"><div class=p style="position:relative"><img src="{b('vp_env')}" style="width:100%;height:100%;object-fit:cover;filter:brightness(1.2)">
<svg viewBox="0 0 1110 780" style="position:absolute;inset:0;width:100%;height:100%"><g fill="none" stroke="#fff" stroke-width="2.4" opacity=".85"><circle cx="230" cy="150" r="24"/><path d="M230 184L330 330M212 182L262 356M250 180L400 300" stroke-dasharray="7 6"/><rect x="800" y="250" width="120" height="70"/><path d="M800 320L720 500M920 320L980 500" stroke-dasharray="7 6"/></g><circle cx="560" cy="560" r="20" fill="#e8a24a"/><circle cx="560" cy="560" r="96" fill="none" stroke="#e8a24a" stroke-width="2.4" stroke-dasharray="7 6"/></svg>
<div style="position:absolute;left:62px;top:56px;background:#000b;padding:5px 14px;border-radius:4px;color:#fff">1 하늘빛</div><div style="position:absolute;right:178px;top:200px;background:#000b;padding:5px 14px;border-radius:4px;color:#fff">2 넓은 면광</div><div style="position:absolute;left:600px;top:560px;background:#000b;padding:5px 14px;border-radius:4px;color:#fff">3 CRT 점광</div></div>
<div class=p><div class=h>디테일 — 3 CRT 점광</div>{row('세기','320 cd',1)}{row('색온도','2,100K',1)}{row('퍼지는 거리','420 cm')}{row('광원 크기','18 cm')}{row('그림자','켬')}<div class=h style="margin-top:10px">포스트 프로세스 볼륨</div>{row('노출 방식','수동',1)}{row('노출 보정','−0.7')}{row('전역 조명','루멘')}{row('반사','루멘')}{row('색온도','6,500K')}{row('비네트','0.2')}{row('모션 블러','끔')}</div></div>'''
def trk(n,ks,hot=0): return f'<div style="display:grid;grid-template-columns:330px 1fr;height:58px;align-items:center;border-top:1px solid #2b2b30"><span style="padding-left:20px;color:{"#fff" if hot else "#c4c4ca"}">{n}</span><div style="position:relative;height:100%">'+''.join(f'<i style="position:absolute;left:{k}%;top:21px;width:16px;height:16px;transform:rotate(45deg);background:{"#d5525b" if hot else "#c9c9cf"}"></i>' for k in ks)+(f'<i style="position:absolute;left:{ks[0]+.7}%;width:{ks[-1]-ks[0]}%;top:28px;height:2px;background:{"#d5525b" if hot else "#66666d"}"></i>' if len(ks)>1 else '')+'</div></div>'
SEQ=f'''<style>{CSS}</style><div style="padding:10px"><div class=p><div class=h>시퀀서 — S1_C04 (24fps, 0–144프레임 = 6초)</div><div style="display:grid;grid-template-columns:330px 1fr;height:42px;align-items:center;color:#8d8d95;font-size:16px"><span></span><div style="display:flex;justify-content:space-between;padding-right:30px"><span>0</span><span>24</span><span>48</span><span>72</span><span>96</span><span>120</span><span>144</span></div></div>
<div style="position:relative">{trk('시네 카메라 A · 위치',[2,82],1)}{trk('시네 카메라 A · 초점 거리',[2,48,82])}{trk('시네 카메라 A · 화각(40mm)',[2])}{trk('CRT 점광 · 세기',[2,24,30,38,96],1)}{trk('편지 묶음 · 흔들림',[2,50,96])}{trk('안개 · 농도',[2,96])}<i style="position:absolute;left:calc(330px + 34%);top:-42px;bottom:0;width:2px;background:#fff"></i></div></div></div>'''
def node(x,y,w,t,rows,c='#5a2227'): return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;background:#232327;border-radius:9px;overflow:hidden;box-shadow:0 0 0 1px #3b3b41"><div style="background:{c};padding:9px 18px;font-weight:700;color:#fff">{t}</div>'+''.join(f'<div style="padding:8px 18px;color:#c4c4ca">{r}</div>' for r in rows)+'</div>'
BP=f'''<style>{CSS}</style><div style="position:relative;height:460px;background:#1a1a1d radial-gradient(#2c2c31 1.4px,transparent 1.6px) 0 0/28px 28px"><svg viewBox="0 0 1600 460" style="position:absolute;inset:0;width:100%;height:100%"><g fill="none" stroke="#fff" stroke-width="4"><path d="M330 92C400 92 380 92 440 92"/><path d="M770 92C850 92 830 92 900 92"/><path d="M1220 92C1270 92 1250 92 1290 92"/></g><g fill="none" stroke="#d5525b" stroke-width="3"><path d="M340 336C420 336 390 172 440 172"/><path d="M770 176C840 176 830 176 900 176"/></g></svg>
{node(50,70,280,'이벤트: 소금이 닿음',['누가 닿았나'])}{node(50,290,290,'변수: 읽은 편지 수',['숫자 1개'],'#3a3a40')}{node(440,70,330,'조건: 3통이 되었나',['예일 때만 다음으로','아니면 멈춤'],'#3a3a40')}{node(900,70,320,'등불 밝기 바꾸기',['세기 80 → 320','걸리는 시간 1.5초'])}{node(1290,70,260,'소리 재생',['CRT_켜짐'])}</div>'''
def cam(a,hot): return ''.join(f'<div style="padding:10px 22px;border-radius:6px;{"background:#b3313a;color:#fff" if i in hot else "background:#0009;color:#fff"}"><div style="font-size:15px;opacity:.85">{l}</div><div style="font-size:30px;font-weight:700;line-height:1.2">{v}</div></div>' for i,(l,v) in enumerate(a))
CAM=f'''<style>{CSS}</style><div style="position:relative;height:760px;background:#000"><img src="{b('vp_sb4')}" style="width:100%;height:100%;object-fit:cover;object-position:center 30%">
<div style="position:absolute;left:0;right:0;top:0;display:flex;justify-content:center;gap:12px;padding:24px">{cam([('프레임','23.976'),('셔터 각도','172.8°'),('조리개','T2.8'),('감도','EI 800'),('화이트밸런스','5600K'),('틴트','+0')],[1,4])}</div>
<div style="position:absolute;left:30px;bottom:26px;width:440px;background:#000b;border-radius:6px;padding:14px 18px"><div style="font-size:15px;margin-bottom:8px">히스토그램</div><svg viewBox="0 0 400 90" style="width:100%"><path d="M0 90L0 70C20 20 40 12 60 28C90 52 120 60 160 66C210 74 250 78 300 82C340 84 370 80 384 86L400 90Z" fill="#e8e8ec"/></svg></div>
<div style="position:absolute;right:30px;bottom:26px;display:flex;gap:12px">{cam([('기록','ProRes · 로그'),('젠락','잠김'),('타임코드','01:04:12:08')],[1])}</div><div style="position:absolute;left:37%;top:33%;width:11%;height:17%;border:3px solid #fff"></div></div>'''
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    for n,h,H in (('ui_light',LIGHT,800),('ui_seq',SEQ,470),('ui_bp',BP,460),('ui_cam',CAM,760)):
        g=br.new_page(viewport={'width':1600,'height':H},device_scale_factor=1.25); g.set_content('<meta charset=utf-8>'+h); g.wait_for_timeout(400); g.screenshot(path=I+n+'.jpg',type='jpeg',quality=92); g.close()
    g=br.new_page(viewport={'width':1600,'height':900}); g.goto('file:///home/claude/gh/book-bunbyeol-ui-sidae/index.html#ep3'); g.wait_for_timeout(2500); g.screenshot(path='/tmp/v3.jpg',type='jpeg'); 
    for k in range(6): g.mouse.move(800,500); g.mouse.wheel(0,900); g.wait_for_timeout(700)
    g.screenshot(path='/tmp/v4.jpg',type='jpeg'); br.close()
# 파형(웨이브폼)과 벡터스코프
def wave(f,o):
    a=cv2.resize(cv2.imread(I+f+'.jpg'),(480,270),interpolation=cv2.INTER_AREA); out=np.zeros((300,1500,3),np.float32)+18
    for c,(ch,col) in enumerate([(2,(90,90,235)),(1,(150,215,150)),(0,(235,170,90))]):
        H=np.zeros((300,480),np.float32)
        for x in range(480):
            h=np.bincount((289-a[:,x,ch].astype(int)*280//255),minlength=300)[:300]; H[:,x]=h
        H=np.clip(cv2.GaussianBlur(H,(0,0),.7)*.45,0,1); out[:,10+c*495:10+c*495+480]+=H[...,None]*np.array(col)
    for y in (9,79,149,219,289): out[y]=np.maximum(out[y],60)
    cv2.imwrite(I+o+'.jpg',np.clip(out,0,255).astype('uint8'),[1,92])
wave('qc_ok','wf_ok'); wave('qc_color','wf_bad')
def vec(f,o):
    a=cv2.resize(cv2.imread(I+f+'.jpg'),(480,270),interpolation=cv2.INTER_AREA); y=cv2.cvtColor(a,cv2.COLOR_BGR2YCrCb).astype(int); H=np.zeros((512,512),np.float32)
    np.add.at(H,(511-y[...,1].ravel()*2,y[...,2].ravel()*2),1); H=np.clip(cv2.GaussianBlur(H,(0,0),1.6)*.5,0,1)[...,None]
    out=np.full((512,512,3),18,np.float32)+H*np.array([225,225,230]); out=np.ascontiguousarray(np.clip(out,0,255).astype('uint8')); cv2.circle(out,(256,256),240,(90,90,90),1,16); cv2.line(out,(256,16),(256,496),(60,60,60),1); cv2.line(out,(16,256),(496,256),(60,60,60),1)
    cv2.line(out,(256,256),(178,60),(80,110,200),2,16); cv2.imwrite(I+o+'.jpg',out,[1,92])
vec('qc_ok','vs_ok'); vec('qc_color','vs_bad')
