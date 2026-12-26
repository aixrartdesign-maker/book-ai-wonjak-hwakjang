# 라인 다이어그램 — 먹선과 빨강 하나
K='#1f1f21'; R='#b3313a'; G='#8b8b90'; L='#cfcfd3'
def T(x,y,t,s=11,c=K,a='middle',w=400): return f'<text x="{x}" y="{y}" font-size="{s}" fill="{c}" text-anchor="{a}" font-weight="{w}">{t}</text>'
def P(d,c=K,w=1.6,f='none',e=''): return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {e}/>'
def C(x,y,r=4,f=R,s='none',w=1.4): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'
def svg(w,h,b): return f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">{b}</svg>'

def plots():
    b=''
    # 기승전결
    b+=T(110,20,'기승전결',14,K,w=800)
    b+=P('M20 150H205',L,1.2)+P('M22 142C50 138 62 118 86 104C104 94 118 92 130 60C138 36 150 36 160 70C168 104 184 126 204 132',K,2)
    for x,y,t in [(28,141,'기'),(82,106,'승'),(144,43,'전'),(196,130,'결')]: b+=C(x,y,4)+T(x,168,t,11.5,K,w=700)
    b+=T(110,188,'방향이 한 번 꺾인다',10,G)
    # 3막
    ox=235; b+=T(ox+95,20,'3막 구조',14,K,w=800)+P(f'M{ox} 150H{ox+190}',L,1.2)
    b+=P(f'M{ox+2} 140L{ox+46} 118L{ox+94} 92L{ox+142} 42L{ox+160} 34L{ox+188} 116',K,2)
    for x in (46,142): b+=P(f'M{ox+x} 30V150',L,1,e='stroke-dasharray="3 4"')
    for x,y in ((46,118),(94,92),(142,42)): b+=C(ox+x,y,4)
    b+=T(ox+23,168,'설정',11,K,w=700)+T(ox+94,168,'대립',11,K,w=700)+T(ox+166,168,'해결',11,K,w=700)+T(ox+94,82,'중간점',9.5,R)+T(ox+95,188,'전환점 두 곳과 중간점',10,G)
    # 영웅의 여정
    import math
    cx,cy,r=535,100,46; b+=T(cx,20,'영웅의 여정',14,K,w=800)+P(f'M{cx-92} {cy}H{cx+92}',L,1.2,e='stroke-dasharray="3 4"')
    b+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{K}" stroke-width="2"/>'
    for i,t in enumerate(['일상','부름','문턱','시련','보상','귀환']):
        an=math.radians(-90+60*i+0); x,y=cx+r*math.cos(an),cy+r*math.sin(an); b+=C(x,y,4)
        tx,ty=cx+(r+17)*math.cos(an),cy+(r+13)*math.sin(an)+4; b+=T(tx,ty,t,10.5,K,w=700,a='middle' if i in(0,3) else ('start' if i<3 else 'end')) if i not in(1,2,4,5) else T(cx+(r+8)*math.cos(an),cy+(r+8)*math.sin(an)+4,t,10.5,K,a='start' if i<3 else 'end',w=700)
    b+=T(cx,cy-8,'아는 세계',9,G)+T(cx,cy+17,'모르는 세계',9,G)+T(cx,188,'떠났다가 달라져 돌아온다',10,G)
    return svg(645,196,b)

def tension():
    """분별의 시대 20장 긴장 곡선"""
    v=[18,24,34,40,58,46,54,62,70,96,76,84,110,128,104,96,118,104,140,60]
    X=lambda i:30+i*31; Y=lambda k:178-k*.88
    b=''
    for a,z,t in [(0,4,'1부 편지함'),(5,9,'2부 사진과 휴지통'),(10,14,'3부 어둠'),(15,19,'4부 저울')]:
        b+=f'<rect x="{X(a)-13}" y="22" width="{X(z)-X(a)+26}" height="154" fill="{"#f4f4f5" if a%10==0 else "#fff"}"/>'+T((X(a)+X(z))/2,16,t,11.5,K,w=800)
    d='M'+' L'.join(f'{X(i)} {Y(k)}' for i,k in enumerate(v)); b+=P(d,K,2)
    for i,k in enumerate(v): b+=C(X(i),Y(k),2.6,K)+T(X(i),192,str(i+1),9,G)
    for i,t,dy in [(4,'빈칸 발견',-12),(9,'오빠의 이름',-12),(13,'정전 사흘',-12),(18,'판정 보류',-10)]: b+=C(X(i),Y(v[i]),5,R)+T(X(i),Y(v[i])+dy,t,10.5,R,w=700)
    return svg(650,200,b)

def conflict():
    b=''
    for r,c,w in ((92,K,1.6),(62,K,1.6),(32,R,2.2)): b+=f'<circle cx="150" cy="100" r="{r}" fill="{"#fbf3f3" if r==32 else "none"}" stroke="{c}" stroke-width="{w}"/>'
    b+=T(150,104,'소금',13,R,w=800)+T(150,54,'가족',10.5,K,w=700)+T(150,24,'도시',10.5,K,w=700)
    for y0,x0,t,u,c in [(22,232,'바깥 갈등 — 소금 ↔ 검은여우의 기록','숨기려는 세력. 정점은 정전 사흘',K),(82,210,'관계 갈등 — 소금 ↔ 오빠 물푸레','"나는 알고 싶지 않았어. 그게 죄야?"',K),(142,180,'안의 갈등 — 소금 ↔ "다들 그렇게 산다"','갱신 창에 처음 "아니오"를 누르는 순간',R)]:
        yy={22:38,82:82,142:112}[y0]; b+=P(f'M{x0-(8 if y0!=142 else 0)} {yy}L290 {y0+12}',c,1.1)+C(290,y0+12,2.6,c)+T(302,y0+12,t,12.5,c,'start',800)+T(302,y0+31,u,11,G,'start')
    return svg(645,200,b)

def trim():
    b=''
    b+=f'<rect x="30" y="16" width="146" height="200" fill="#f4f4f5" stroke="{G}" stroke-width="1" stroke-dasharray="4 4"/>'
    b+=f'<rect x="38" y="24" width="130" height="184" fill="#fff" stroke="{R}" stroke-width="1.8"/><rect x="54" y="44" width="98" height="140" fill="none" stroke="{L}" stroke-width="1"/>'
    for i in range(11): b+=P(f'M60 {56+i*11}H{146 if i%4!=3 else 112}',L,2)
    for y,t,u,c in [(22,'재단 여백 3mm','그림은 여기까지 이어진다',G),(70,'재단선 — 완성 크기 152×225mm','이 선에서 자른다',R),(118,'본문 영역','글자는 이 안에만',K)]:
        x={22:176,70:168,118:152}[y]; b+=P(f'M{x} {y+8}H206',c,1.1)+C(206,y+8,2.4,c)+T(214,y+8,t,11.5,c,'start',800)+T(214,y+25,u,10.5,G,'start')
    # 8쪽 접지
    ox=430; b+=T(ox+95,26,'종이 한 장 = 8쪽',12.5,K,w=800)
    for r in range(2):
        for c in range(2):
            x,y=ox+20+c*76,46+r*66; b+=f'<rect x="{x}" y="{y}" width="76" height="66" fill="none" stroke="{K}" stroke-width="1.4"/>'+T(x+38,y+38,[['5','4'],['8','1']][r][c],15,K if (r,c)!=(1,1) else R,w=700)
    b+=P(f'M{ox+96} 40V184',R,1.4,e='stroke-dasharray="5 4"')+P(f'M{ox+14} 112H{ox+178}',R,1.4,e='stroke-dasharray="5 4"')
    b+=T(ox+95,200,'앞면 4쪽(뒷면에 나머지 4쪽), 두 번 접는다',10,G)
    return svg(645,226,b)

def frustum():
    b=''
    # 얕게 휜 벽(반지름을 크게)
    b+=P('M40 84Q230 26 420 84',K,9)+P('M150 59.500Q230 49 310 59.500',R,9)
    b+=P('M230 206L148 62M230 206L312 62',R,1.4,e='stroke-dasharray="5 4"')+'<path d="M230 206L150 64Q230 54 310 64Z" fill="#b3313a" fill-opacity=".07"/>'
    b+=P('M218 206h24v16h-24zM224 206l-4-9h20l-4 9',K,1.8,'#fff')+C(230,132,8,'#fff',K,1.8)+P('M196 154h68v13h-68z',K,1.6,'#fff')
    b+=T(230,240,'카메라 + 트래커',10.5,K,w=700)+T(248,136,'배우',10.5,K,'start',700)+T(272,165,'실물 세트',10.5,K,'start',700)+T(60,112,'LED 월',10.5,K,w=700)
    for y,t,u,v,c,x1,y1 in [(26,'이너 프러스텀','렌즈가 보는 사각형','카메라 위치의 원근으로 정확히 그린다',R,306,50),(92,'아우터 프러스텀','나머지 화면','배우를 비추는 빛과 반사가 된다',K,398,86),(158,'이음매','실물 세트와 LED가 만나는 경계','소품으로 이음매를 가린다',K,332,161)]:
        b+=P(f'M{x1} {y1}L434 {y}',c,1.1)+C(434,y,2.6,c)+T(444,y+4,t,12.5,c,'start',800)+T(444,y+22,u,10,G,'start')+T(444,y+37,v,10,G,'start')
    return svg(645,246,b)

def _light(x,y,t,rot=0): return f'<g transform="translate({x} {y}) rotate({rot})">'+P('M-9 -7h18l5 14h-28z',K,1.5,'#fff')+'</g>'+T(x,y+22,t,8.6,K,w=700)

def grid_bg(x,y,w,h,st=26):
    b=''
    for i in range(int(w/st)+1):
        for j in range(int(h/st)+1): b+=f'<circle cx="{x+i*st}" cy="{y+j*st}" r=".9" fill="#c4c4c9"/>'
    return b

def plan(cam=None,lab=None):
    """평면도: 1칸 = 1m"""
    u=26; b=grid_bg(20,16,598,312,u)
    b+=P('M72 78Q319 6 566 78',K,8)+P('M206 45Q319 28 432 45',R,8)
    b+=P('M85 92Q319 22 553 92',L,1.2,e='stroke-dasharray="4 4"')+T(500,104,'안전선 0.5m',8.6,G)
    b+='<path d="M319 276L204 48Q319 31 434 48Z" fill="#b3313a" fill-opacity=".06"/>'+P('M319 276L204 48M319 276L434 48',R,1.1,e='stroke-dasharray="5 4"')
    b+=T(152,30,'LED 월 19m × 5m · P2.6',10,K,w=800)+T(319,20,'이너 프러스텀',9.6,R,w=800)
    # 세트
    b+=P('M280 150h78v26h-78z',K,1.6,'#fff')+P('M330 153h22v18h-22z',K,1.4,'#e9e9eb')+T(386,164,'책상 1.6m',9,K,'start',700)+T(386,176,'CRT(실물)',9,G,'start')
    for x,y in ((236,146),(250,158),(232,166),(410,196),(424,186)): b+=f'<rect x="{x}" y="{y}" width="11" height="9" fill="#fff" stroke="{K}" stroke-width="1.2"/>'
    b+=T(224,190,'편지 상자',9,K,'end',700)
    b+=C(306,128,8,R)+P('M306 120v-9',R,2)+T(318,120,'소금 A',10,R,'start',800)
    b+=P('M196 118C226 108 262 112 292 122',R,1.5,e='stroke-dasharray="3 4"')+C(192,119,5,'#fff',R,1.6)+T(184,122,'등장',9,R,'end',700)
    # 카메라와 레일
    b+=P('M309 292v-74M329 292v-74',G,1.4)+''.join(P(f'M306 {y}h26',G,1.2) for y in range(222,292,12))
    b+=P('M307 276h24v17h-24zM313 276l-5-9h22l-5 9',K,1.8,'#fff')+P('M345 288V240M340 247l5-8 5 8',R,2)+T(354,262,'달리 인 0.8m',10,R,'start',800)+T(354,275,'6초, 40mm',9,G,'start')+T(296,290,'카메라 A',10,K,'end',800)
    # 조명·흑천·운용석
    b+=_light(150,190,'소프트 5600K',-30)+P('M168 184L286 136',G,1,e='stroke-dasharray="2 4"')+_light(470,150,'CRT 보조 2100K',40)+P('M456 146L326 131',G,1,e='stroke-dasharray="2 4"')
    b+=P('M112 236v64',K,4)+T(106,270,'검은 천',9,K,'end',700)+P('M508 262h84v30h-84z',K,1.5,'#f4f4f5')+T(550,281,'브레인 바',9.6,K,w=800)
    # 치수
    b+=P('M60 134V150M60 142H300M300 134V150' if 0 else 'M600 128V276M595 128h10M595 276h10',G,1)+T(607,206,'5.7m',9.4,K,'start',800)+P('M600 52V128M595 52h10',G,1)+T(607,94,'2.9m',9.4,K,'start',800)
    b+=P('M36 316h52M36 311v10M62 313v6M88 311v10',K,1.4)+T(62,306,'2m',9.4,K,w=700)
    return svg(638,330,b)

def stage_blank():
    b=grid_bg(8,14,624,390,26)+P('M46 84Q320 8 594 84',L,9)+T(86,58,'LED',11,G,w=700)
    b+=P('M34 398h52M34 393v10M60 395v6M86 393v10',G,1.4)+T(60,388,'2m',10,G,w=700)
    return svg(640,410,b)

def led_sizes():
    """벽 크기와 카메라 뒤 거리 — 렌즈가 담는 폭"""
    b=''
    for ox,w,t,l,n in ((112,70,'소형 6m','85mm','한 사람의 얼굴과 어깨'),(322,118,'중형 12m','50mm','두세 사람이 걷는다'),(538,196,'대형 20m','24mm','군중과 차량, 걷는 긴 컷')):
        h=w*.12; b+=P(f'M{ox-w/2} {46+h}Q{ox} {46-h} {ox+w/2} {46+h}',K,7)
        half={'85mm':18,'50mm':36,'24mm':74}[l]; b+=f'<path d="M{ox} 168L{ox-half} 50H{ox+half}Z" fill="#b3313a" fill-opacity=".09"/>'+P(f'M{ox} 168L{ox-half} 50M{ox} 168L{ox+half} 50',R,1.3,e='stroke-dasharray="4 4"')
        b+=P(f'M{ox-9} 168h18v12h-18z',K,1.6,'#fff')+C(ox,104,5,R)
        b+=T(ox,24,t,13,K,w=800)+T(ox,200,l+' 렌즈',11,R,w=800)+T(ox,217,n,10,G)
    return svg(645,222,b)

def parallax():
    """카메라가 옆으로 가면 가까운 것이 더 많이 움직인다"""
    b=''
    for ox,cx,t in ((160,120,'카메라가 왼쪽에 있을 때'),(485,525,'오른쪽으로 옮기면')):
        b+=P(f'M{ox-120} 40H{ox+120}',K,6)+T(ox-112,28,'LED 벽',10,K,'start',700)
        far=(ox,8); near=(ox,22)
        for (px,py),c,n in (((ox-34,-60),G,'먼 산'),((ox+20,4),R,'가까운 기둥')):
            # 가상 점(벽 뒤)과 카메라를 잇는 선이 벽과 만나는 곳
            k=(150-40)/(150-py); wx=cx+(px-cx)*k; b+=P(f'M{cx} 150L{wx} 40',c,1.4,e='stroke-dasharray="4 4"')+C(wx,40,6,c)
        b+=P(f'M{cx-10} 150h20v14h-20z',K,1.8,'#fff')+T(ox,188,t,11.5,K,w=800)
    b+=P('M298 104H346M337 97l9 7-9 7',K,2.2)+C(250,214,4,G)+T(260,218,'먼 산 — 벽 위에서 조금만 옮겨 그린다',10.2,G,'start') if 0 else P('M298 104H346M337 97l9 7-9 7',K,2.2)
    b+=C(92,212,5,G)+T(102,216,'먼 산이 그려지는 자리(더 많이 움직인다)',10.4,G,'start')+C(372,212,5,R)+T(382,216,'가까운 기둥이 그려지는 자리(조금 움직인다)',10.4,R,'start')
    return svg(645,224,b)

def shutter():
    import math
    b=''
    for i,(ang,t,u) in enumerate(((90,'90°','또렷하고 딱딱하다. 액션, 불안')
        ,(180,'180°','눈에 자연스럽다. 드라마의 기본'),(330,'330°','흐르듯 번진다. 꿈, 취한 느낌'))):
        x=108+i*214; r=44; a=math.radians(ang); b+=f'<circle cx="{x}" cy="56" r="{r}" fill="#2a2a2d"/>'
        x2,y2=x+r*math.sin(a),56-r*math.cos(a); b+=f'<path d="M{x} 56V{56-r}A{r} {r} 0 {1 if ang>180 else 0} 1 {x2:.1f} {y2:.1f}Z" fill="#fff" stroke="{R}" stroke-width="2"/>'+C(x,56,3,R)
        b+=T(x,122,t,15,K,w=800)+T(x,140,u,10.2,G)
    return svg(645,148,b)

def signal():
    b=''
    def bx(x,y,w,t,u,h=50,hot=False): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{"#222224" if hot else "#f4f4f5"}"/>'+T(x+w/2,y+21,t,12,'#fff' if hot else K,w=800)+T(x+w/2,y+38,u,9.8,'#d0d0d4' if hot else G)
    def ar(d,c=R): return P(d,c,1.8,e='marker-end="url(#a)"')
    b+=f'<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L8 5L1 9" fill="none" stroke="{R}" stroke-width="1.8"/></marker></defs>'
    xs=[0,172,344,516]
    for x,(t,u) in zip(xs,[('Unreal 레벨','가상 공간'),('렌더 노드','nDisplay로 나눠 그림'),('LED 프로세서','색·밝기·매핑'),('LED 볼륨','월·천장')]): b+=bx(x,8,128,t,u,hot=(x==516))
    for x in xs[:3]: b+=ar(f'M{x+132} 33H{x+167}')
    b+=bx(0,108,128,'카메라 트래킹','위치·렌즈 값')+bx(172,108,300,'싱크 제너레이터(젠락)','카메라·렌더 노드·프로세서의 프레임을 한 박자로')+bx(516,108,128,'DMX 조명','배경 빛과 함께')
    b+=ar('M64 106V64')+ar('M236 106V64')+ar('M408 106V64')+ar('M580 64V104')
    return svg(645,166,b)


def twospace():
    b=f'<rect x="4" y="16" width="250" height="120" rx="5" fill="#f4f4f5"/><rect x="391" y="16" width="250" height="120" rx="5" fill="#f4f4f5"/>'
    b+=T(129,44,'Higgsfield 작업 공간',13,K,w=800)+T(516,44,'Claude 작업 공간',13,K,w=800)
    for i,t in enumerate(['그림이 만들어지는 곳','800px로 줄이고','번호와 주소를 적어 둔다']): b+=T(129,72+i*21,t,11,G)
    for i,t in enumerate(['색 규칙을 걸고','글자를 얹고','책과 웹툰으로 짠다']): b+=T(516,72+i*21,t,11,G)
    b+=P('M270 62H374M364 53l11 9-11 9',R,2.4)+T(322,50,'줄인 그림',10.5,R,w=700)+P('M375 102H271M281 93l-11 9 11 9',K,2.4)+T(322,124,'지시문, 참고 이미지',10.5,K,w=700)
    return svg(645,144,b)


def stage_mini():
    b=grid_bg(14,12,192,96,16)+P('M26 34Q110 12 194 34',L,5)+T(30,24,'LED',8,G,w=700)
    return svg(220,118,b)


def pipeline():
    b=''
    bx=lambda x,y,w,h,t,u='',f='#f4f4f5',c=K: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{f}"/>'+T(x+w/2,y+(h/2+4 if not u else h/2-2),t,11,c,w=800)+(T(x+w/2,y+h/2+13,u,8.8,G if c==K else '#d8d8dc') if u else '')
    ar=lambda x1,y1,x2,y2,c=K: P(f'M{x1} {y1}C{(x1+x2)/2} {y1} {(x1+x2)/2} {y2} {x2-3} {y2}',c,1.5)+P(f'M{x2-9} {y2-4}L{x2-3} {y2}L{x2-9} {y2+4}',c,1.5)
    for y,t,u in ((14,'원작','인물, 색 규칙'),(76,'AI 시안과 콘티','빠르게 여러 장'),(138,'에셋','블렌더, 팹, 스캔')):
        b+=bx(4,y,132,46,t,u)+ar(138,y+23,214,99)
    b+=bx(214,56,150,86,'언리얼 공간 하나','같은 크기, 같은 이름, 같은 빛',R,'#fff')
    for y,t,u in ((2,'미리보기','배우 없이 먼저 걸어 본다'),(42,'LED 촬영','얼굴, 손, 관계'),(82,'초록으로 남긴 컷','어렵거나 바뀔 컷'),(122,'애니메이션','삽, 여우, 군중'),(162,'전시와 공연','안경, 무대')):
        b+=ar(366,99,440,y+17)+bx(440,y,200,34,'','')+T(452,y+21,t,11,R if 'LED' in t else K,'start',800)+T(632,y+21,u,9.2,G,'end')
    return svg(645,200,b)
