from lib import *
import lib, json, os, sys
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ppm_case.json')))
def rows(t): return D['tables'][t][0], D['tables'][t][1:]
def im(k,h,c='',pos=''): return f'<figure><img src="{IMG}pm_{k}.jpg" style="width:100%;height:{h}mm;object-fit:cover{";object-position:"+pos if pos else ""}">' + (f'<figcaption>{c}</figcaption>' if c else '') + '</figure>'
def small(t): return '<div style="font-size:8.6pt">'+t+'</div>'
def dram(cs):
    g=''
    for no,sec,size,ang,mm,mv,act,dl,light,img in cs:
        sp=', '.join(x for x in (size,ang,(mm+'mm') if mm else '',mv) if x)
        g+=f'<div style="font-size:7.9pt;line-height:1.48"><img src="{IMG}pm_{img}.jpg" style="width:100%;height:26mm;object-fit:cover;display:block;margin-bottom:1.2mm"><b style="font-size:9.4pt"><span class="red">{no}</span></b> <span style="color:var(--mute)">{sec}초 &nbsp;{sp}</span><br><b>{act}</b>'+(f'<br>{dl}' if dl else '')+(f'<br><span style="color:var(--sub)">{light}</span>' if light else '')+'</div>'
    g+='<div style="grid-column:span 2;align-self:center;padding-left:4mm;font-size:9.4pt;line-height:1.7"><b class="red">왼쪽 대본과 함께 읽기</b><br>사람은 넓게 시작해 점점 가까워집니다. 데겔의 말은 얼굴 대신 글자로 보입니다. 마지막 두 컷은 가장 넓은 화면과 아무도 없는 화면입니다.</div>'
    return f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3.4mm 4.4mm;margin:2mm 0 0">{g}</div>'
def lens_svg():
    W=160; cx=80; ty=14; by=74; k=11.2; o=''
    L=[(24,9.0),(35,6.2),(50,4.3),(85,2.5)]; C=['#f3dcdd','#e9bcbf','#d98a8f','#b3313a']
    for (mm,w),c in zip(L,C): o+=f'<path d="M{cx} {by}L{cx-w*k/2} {ty+3}H{cx+w*k/2}Z" fill="{c}"/>'
    o+=f'<rect x="{cx-6*k}" y="{ty}" width="{12*k}" height="3" rx=".6" fill="#222224"/><text x="{cx}" y="{ty-7.6}" font-size="3.7" font-weight="700" text-anchor="middle" fill="#1f1f21">LED 벽, 너비 12m</text>'
    for (mm,w),y in zip(L,(30,38,46,54)):
        hx=w*k/2*(by-y)/(by-ty-3)
        o+=f'<text x="{cx+hx+3}" y="{y+1.2}" font-size="3.6" font-weight="700" fill="#1f1f21">{mm}mm <tspan fill="#b3313a">{w}m</tspan></text>'
    o+=f'<text x="{cx-6*k}" y="50" font-size="3.4" fill="#58585c">벽까지 6m</text><text x="{cx-6*k}" y="55" font-size="3.4" fill="#58585c">렌즈 숫자가 작을수록 넓게 본다</text>'
    o+=f'<g transform="translate({cx} {by+3.5})"><rect x="-5" y="-2" width="10" height="7" rx="1" fill="#222224"/><rect x="-2.6" y="-4.6" width="5.2" height="3.2" rx=".6" fill="#3c3c40"/></g>'
    return f'<svg viewBox="0 0 {W} 84" xmlns="http://www.w3.org/2000/svg">{o}</svg>'
def ppm():
    page(chapter('42','10분 드라마, 촬영 준비서 한 권','영상 한 편을 찍기 전에는 책 한 권을 먼저 만듭니다. 9분 40초짜리 단편 드라마를 바로 찍을 수 있게 묶은 완성본을, 현장에서 펴는 순서대로 봅니다.')
         +im('vp_hero',74,'한 권의 첫 장. 이 그림 한 장이 색, 빛, 인물의 기준이 된다','center 30%')
         +h2('42-1','한 권에 들어가는 순서')
         +table(['순서','담는 것','누가 먼저 펴나'],[['인물과 크기','포토카드, 키와 소품의 크기','분장, 의상, 미술'],['공간','평면도, 카메라 자리','촬영, 조명'],['벽 화면과 의상','벽에 띄울 화면, 장면별 옷과 분장','버추얼 아트, 의상'],['대본과 콘티','장면 하나의 대본 바로 다음에 그 장면의 컷','연출, 배우'],['소품과 일정','수량, 준비 방법, 한 달 계획','제작'],['콜시트','하루의 시간표','모두']],['26%','48%','26%'])
         +'<p><b>이야기 한 줄.</b> 알고도 묻지 않은 것은 죄인가. 기록보관인 소금과 오빠 물푸레, 두 사람의 이야기입니다. 아홉 장면, 쉰일곱 컷을 서른 명이 사흘 동안 찍습니다.</p>')
    cards_=''.join(f'<div><img src="{IMG}pm_{a}.jpg" style="width:100%;height:52mm;object-fit:cover;object-position:center 20%"><b style="display:block;font-size:11.4pt;margin:1.6mm 0 .4mm">{n}</b><span class="red" style="font-size:8.2pt">{c}</span><p style="font-size:8.4pt;line-height:1.5;margin:.8mm 0 0">{l}</p></div>' for n,a,c,l in [('소금','vp_pc_sogeum','기록보관인. 165cm','턱선 길이의 흰 단발. 오른쪽 눈은 은회색, 왼쪽 눈은 짙은 갈색. 아이보리 코트'),('물푸레','vp_pc_bro','소금의 오빠. 178cm','헝클어진 머리와 회색 작업복'),('엄마','vp_pc_mom','두 사람의 어머니','묶은 머리와 베이지 니트'),('검은여우','vp_pc_fox','편지의 주인. 185cm','여우 탈, 검정 정장과 장갑. 천천히 움직인다')])
    page(h2('42-2','인물과 크기')+f'<p>모든 부서가 같은 얼굴, 같은 숫자를 봅니다. 얼굴 생김새보다 <b>머리, 눈 색, 옷, 키 차이</b>를 먼저 맞춥니다.</p><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:4mm;margin:3mm 0 5mm">{cards_}</div>'
         +fig('pm_g_scale','소금 165cm, 물푸레 178cm, 삽은 등불까지 80cm, 데겔은 72cm 책상 위 40cm',cls='contain',h=78,no='그림 42-1')
         +table(['크기가 정하는 것','결과'],[['소금이 서 있을 때','삽의 등불이 허리 아래에 온다. 빛이 얼굴을 아래에서 비춘다'],['소금이 무릎을 꿇고 몸을 숙일 때','삽과 눈높이가 같아진다. 이마를 댈 수 있다'],['데겔이 책상 위에 있을 때','앉은 소금과 화면의 높이가 같다. 마주 보고 이야기한다']],['34%','66%']))
    hd,rw=rows('렌즈와 벽의 너비, 카메라에서 벽까지 6m')
    page(h2('42-3','평면도 — 카메라 자리를 먼저 정한다')+'<p>위에서 내려다본 그림에 벽, 배우, 카메라를 놓습니다. 카메라 자리를 A, B, C 셋으로 묶으면 조명을 옮기는 횟수가 줄어듭니다. 같은 자리의 컷은 장면이 달라도 이어서 찍습니다.</p>'
         +''.join(f'<figure style="margin:2mm 0 3mm"><img src="{IMG}pm_{k}.jpg" style="width:100%;height:{hh}mm;object-fit:cover"><figcaption>{c}</figcaption></figure>' for k,hh,c in [('pl_a',90,'보관실. 배우에서 벽까지 3m 이상 띄운다. 부채꼴은 카메라가 보는 범위'),('pl_b',90,'승강장. 벽과 카메라 자리는 위와 같고, 벽 화면과 소품만 바꾼다')]))
    hd,rw=rows('벽에 띄울 화면 목록'); h3,r3=rows('장면별 의상과 분장')
    page(h2('42-4','벽 화면과 의상 — 장면 번호로 묶는다')+'<p>벽에 띄울 화면은 여덟 가지지만 새로 만드는 공간은 넷입니다. 일정표 벽은 평면 영상이고, 나머지 셋은 같은 공간에서 불을 끄거나 켠 것입니다. 만들 것이 줄어드는 만큼 시험할 시간이 늘어납니다.</p>'
         +small(table(hd,rw,['8%','21%','22%','28%','21%']))
         +'<div class="grid g4">'+im('vp_hall',21,'L1. 평소')+im('g508',21,'L2. 정전')+im('g108',21,'L4. 종이의 도시')+im('g303',21,'L8. 형광등')+'</div>'
         +h2('','장면별 의상과 분장')+small(table(h3,r3,['10%','34%','22%','34%']))
         +warn('컬러 렌즈는 이어서 네 시간을 넘기지 않습니다. 벽을 바꾸는 시간에 빼고, 눈이 아프다고 하면 바로 멈춥니다.'))
    def sc(s):
        o=f'<div style="display:grid;grid-template-columns:44mm 1fr;gap:7mm;margin-top:4mm"><div>'+''.join(f'<b class="red" style="font-size:8.4pt;display:block">{a}</b><p style="margin:0 0 4mm">{b}</p>' for a,b in (('나오는 이',s['who']),('LED',s['led']),('실물',s['real']),('시간','1분 50초')))+'</div><div>'
        for b in s['b']:
            if b[0]=='d': o+=f'<div style="display:grid;grid-template-columns:16mm 1fr;margin:2.2mm 0;{"color:#9A6410" if b[1]=="데겔" else ""}"><b>{b[1]}</b><span>{b[2]}</span></div>'
            else: o+=f'<p style="margin:2.2mm 0;color:var(--sub)">{b[1]}</p>'
        return o+'</div></div>'
    page(h2('42-5','대본 — 데겔이 말을 건다')+'<p>세 번째 장면입니다. 배우 한 명과 목소리 하나, 책상 하나로 1분 50초를 채웁니다. 왼쪽에 나오는 이와 벽 화면, 실물을 적어 두면 부서마다 자기 줄만 봐도 준비할 수 있습니다.</p>'
         +sc(D['scene3'])
         +h2('','대본에서 콘티로 옮길 때')+table(['대본의 말','콘티에서 정하는 것'],[['"읽지도 않고 예를 누른다"','얼굴이 아니라 손을 찍는다. 습관은 손에 있다'],['"안녕하세요, 소금"','글자를 화면 가득. 관객도 소금과 함께 읽는다'],['"소금이 말을 잃는다"','85mm로 천천히 다가간다. 소리는 공기 순환 장치만'],['"그럼 뭘 달 건데요?"','가장 넓은 컷. 거대한 서가 앞에 작은 사람'],['"커서가 오래 깜빡인다"','아무도 없는 컷 13초. 기다리게 한다']],['36%','64%'])
         +im('g510',30,'3-9. 묻는 사람이 가장 작게 보이는 컷','center 78%'))
    page(h2('42-6','콘티 — 같은 장면을 열 컷으로')+'<p>컷마다 여섯 가지를 적습니다. 크기, 앵글, 렌즈, 움직임, 하는 일, 빛과 소리입니다. 앞의 대본과 나란히 펴 놓고 어느 문장이 어느 컷이 되었는지 찾아보십시오.</p>'
         +dram(D['shots3'])
         )
    hd,rw=rows('만들 것과 살 것'); h3,r3=rows('촬영 전부터 완성까지')
    page(h2('42-7','소품과 일정 — 수량까지 적는다')+'<p>"편지 많이"는 준비할 수 없습니다. 300통이라고 적고, 다시 찍을 여분도 넣습니다.</p>'
         +small(table(hd,rw,['21%','11%','18%','50%']))
         +h2('','촬영 30일 전부터 완성까지')+small(table(h3,r3,['11%','44%','20%','25%'])))
    hd,rw=rows('보관실, 밤과 정전. 15컷')
    page(h2('42-8','콜시트 — 하루를 시간으로 나눈다')+'<p>콜시트는 그날 모이는 사람 모두가 받는 한 장입니다. 사흘 가운데 첫째 날입니다. 장면 번호 순서가 아니라 <b>벽의 밝기 순서</b>로 찍습니다. 벽을 어둡게 바꾸고 노출을 다시 맞추는 일은 하루에 한 번이면 충분합니다.</p>'
         +small(table(hd,rw,['10%','22%','41%','27%']))
         +'<div class="grid g3">'+im('g501',27,'1-2. 오후 3시 30분','center 20%')+im('g523',27,'7-3. 같은 자리, 5시','center 20%')+im('g107',27,'3-5. 아침 9시 30분','center 20%')+'</div>'
         +h2('','시간표를 짜는 순서')+steps(['컷을 벽 화면별로 묶는다. 같은 화면은 붙여 찍는다.','한 컷에 15–25분을 준다. 달리나 편지처럼 다시 놓아야 하는 컷은 두 배로 잡는다.','바꾸는 시간 20분을 따로 적는다. 배우는 이때 렌즈를 빼고 쉰다.','점심 전에 대사가 많은 컷을, 저녁에 말 없는 컷을 둔다.','마지막 30분은 비워 백업한다. 두 벌이 끝나기 전에는 카드를 지우지 않는다.'])
         +point('1-2와 7-3은 처음과 끝에서 만나는 짝입니다. 같은 자리, 같은 렌즈로 이어서 찍고 <b>눈이 가는 곳만</b> 바꿉니다.'))
    page(h2('42-9','같은 원작, 애니메이션으로 10분')+'<p>드라마가 두 사람의 얼굴에 10분을 쓴다면, 애니메이션은 세계 전체에 10분을 씁니다. 같은 이야기를 두 번 하지 않으려고 잘하는 것을 나누었습니다. 다음 쪽이 그 첫 1분입니다.</p>'
         +'<div class="grid g2">'+im('g519',46,'드라마. 말하지 못하는 얼굴을 오래 본다')+im('an_n4',46,'애니메이션. 사람 키보다 높은 편지의 파도')+'</div>'
         +table(['','단편 드라마','단편 애니메이션'],[['길이','9분 40초, 9장면 57컷','9분 40초, 10장면 64컷'],['질문','알고도 묻지 않은 것은 죄인가','읽지 않고 누른 "예"는 누구의 것인가'],['만드는 사람','서른 명, 사흘 촬영','한 사람'],['잘하는 것','눈빛, 침묵, 실제 종이의 무게','크기가 바뀌는 세계, 군중, 상징']],['18%','41%','41%'])
         +h2('','애니메이션 열 장면')+small(table(['장면','제목','하는 일','컷','시간'],D['ani'],['9%','20%','43%','9%','19%'])))
    cell_=lambda q:f'<div><img src="{IMG}pm_{q[1]}.jpg" style="width:100%;height:46.4mm;object-fit:cover;display:block"><div style="font-size:8.4pt;line-height:1.45;color:#d9d9dd;margin-top:1.3mm"><b style="color:#e0636b">{q[0]}</b> <span style="color:#8b8b90">{q[2]}초</span> {q[3]}</div></div>'
    page('<div style="position:absolute;inset:0;background:#0d0e10"></div><div style="position:absolute;left:19mm;right:19mm;top:25mm;display:grid;grid-template-columns:1fr 1fr;gap:6mm 5mm">'+''.join(cell_(q) for q in D['ani12'][:8])+'</div>'+f'<div style="position:absolute;left:19mm;right:25mm;bottom:15mm;display:flex;justify-content:space-between;align-items:baseline;font-size:8pt;color:#d9d9dd"><span><b>애니메이션 콘티, 첫 여덟 컷</b> <span style="color:#8b8b90;margin-left:2mm">처음 1분. 회색 도시에서 지하 보관실로</span></span><span style="font-size:7.2pt;color:#8b8b90">{len(lib.PAGES)+1}</span></div>',cls='dark bleed',head=False)
    F='<div style="background:#F4F3F1;height:{h}mm"></div>'
    cell=lambda t,h=9:f'<div><span style="font-size:7.6pt;font-weight:700;color:var(--sub);display:block;margin-bottom:1mm">{t}</span><div style="background:#F4F3F1;height:{h}mm"></div></div>'
    blk='<div style="display:grid;grid-template-columns:58mm 1fr;gap:4mm;margin-bottom:4mm"><div style="background:#F4F3F1;height:30mm"></div><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:2mm">'+''.join(cell(t) for t in ('컷, 초','크기, 앵글','렌즈, 움직임','LED, 실물'))+f'<div style="grid-column:span 2">{cell("하는 일",10)}</div><div style="grid-column:span 2">{cell("대사, 빛, 소리",10)}</div></div></div>'
    page(h2('42-10','실습 양식 — 장면 하나를 네 컷으로')+'<p>자기 이야기에서 장면 하나를 골라 대본을 먼저 쓰고, 네 컷으로 나눕니다. 그림은 사람 머리와 몸의 위치만 알아볼 수 있으면 됩니다.</p>'
         +'<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:3mm;margin:3mm 0 5mm">'+cell('장면 번호, 장소, 때')+cell('나오는 이')+cell('벽 화면, 실물')+'</div>'+blk*4
         +h2('','다 쓴 뒤 확인')+checks(['네 컷의 초를 더하면 대본을 소리 내어 읽은 시간과 맞는다','크기가 같은 컷이 이어지지 않는다','렌즈마다 필요한 벽의 너비가 우리 벽보다 좁다','인물의 머리, 옷, 눈 색이 포토카드와 같다']))
