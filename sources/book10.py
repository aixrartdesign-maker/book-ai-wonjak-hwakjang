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
        g+=f'<div style="display:grid;grid-template-columns:43mm 1fr;gap:3mm"><img src="{IMG}pm_{img}.jpg" style="width:43mm;height:24.2mm;object-fit:cover"><div style="font-size:7.8pt;line-height:1.5"><b style="font-size:9pt"><span class="red">{no}</span></b> <span style="color:var(--mute)">{sec}초</span><br><span style="color:var(--sub)">{sp}</span><br><b>{act}</b>'+(f'<br>{dl}' if dl else '')+(f'<br><span style="color:var(--sub)">{light}</span>' if light else '')+'</div></div>'
    return f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:6mm 5mm;margin:4mm 0 5mm">{g}</div>'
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
    page(chapter('42','촬영 준비서 한 권 — 10분 단편 두 편','콘티, 대본, 포토카드, 평면도, 일정표가 따로 있으면 현장에서 서로 다른 말을 합니다. 9분 40초짜리 단편 드라마 한 편을 바로 찍을 수 있게 한 권으로 묶은 예를 봅니다. 같은 원작으로 만든 애니메이션도 함께 싣습니다.')
         +im('vp_hero',64,'한 권의 첫 장. 이 그림 한 장이 색, 빛, 인물의 기준이 된다','center 30%')
         +h2('42-1','한 권에 들어가는 순서')
         +table(['순서','담는 것','누가 먼저 펴나'],[['작품 한 장','길이, 이야기 한 줄, 찍는 방식, 날짜','모두'],['톤과 빛','여섯 색의 비율, 네 가지 빛','조명, 색보정'],['포토카드와 크기','실사와 애니메이션을 나란히, 키와 소품의 크기','분장, 의상, 미술'],['공간과 벽 화면','평면도, 카메라 자리, 벽에 띄울 화면 목록','버추얼 아트, 촬영'],['장면마다 대본과 콘티','대본 한 쪽 다음에 그 장면의 컷','연출, 배우'],['장비, 소품, 일정','수량과 준비 방법, 하루의 시간표','제작'],['안전과 확인','동의서, 렌즈 시간, 전날 질문 여섯 개','제작, 조감독']],['26%','48%','26%'])
         +point('대본을 앞에, 콘티를 뒤에 몰아 두지 않습니다. <b>장면 하나의 대본 바로 다음에 그 장면의 콘티</b>가 있어야 한 번만 넘기고 찍을 수 있습니다.'))
    page(h2('42-2','같은 원작, 다른 10분')+'<p>한 원작에서 두 편을 만들 때 가장 쉬운 실수는 같은 이야기를 두 번 하는 것입니다. 무엇이 쉬운가에 따라 이야기를 나누었습니다. 드라마는 두 사람의 얼굴에, 애니메이션은 세계 전체에 10분을 씁니다. 여기의 애니메이션은 13장의 72컷을 혼자 만들 수 있게 64컷으로 줄인 판입니다.</p>'
         +'<div class="grid g2">'+im('g519',46,'드라마 6-3. 말하지 못하는 얼굴을 오래 본다')+im('an_n4',46,'애니메이션 10. 사람 키보다 높은 편지의 파도')+'</div>'
         +table(['','단편 드라마','단편 애니메이션'],[['길이','9분 40초, 9장면 57컷','9분 40초, 10장면 64컷'],['다루는 범위','소금과 물푸레 두 사람','원작 전체'],['질문','알고도 묻지 않은 것은 죄인가','읽지 않고 누른 "예"는 누구의 것인가'],['공간','보관실, 승강장 두 곳','도시, 보관실, 종이의 도시, 둥근 방'],['만드는 사람','서른 명, 사흘 촬영','한 사람'],['잘하는 것','눈빛, 침묵, 실제 종이의 무게','크기가 바뀌는 세계, 군중, 상징'],['피하는 것','군중, 무너지는 도시','긴 대화, 미세한 표정 변화']],['18%','41%','41%'])
         +h2('','줄이는 순서')+steps(['이야기를 한 문장으로 쓴다. 문장에 없는 인물은 뺀다. 드라마에서 엄마와 검은여우는 각각 대사 한 줄과 봉인으로만 남았다.','장면마다 초를 정한다. 합이 9분 30초를 넘으면 장면을 지운다. 대사를 빨리 하지 않는다.','가장 오래 볼 컷을 먼저 고른다. 드라마는 22초 동안 음악 없이 이마를 대는 컷이다.','크레딧 10초를 남긴다. 단편은 10분 아래로 맞추면 낼 수 있는 곳이 늘어난다.'])
         +tip('영화제마다 길이, 첫 공개 조건, AI 사용 표시가 다릅니다. 완성본을 인터넷에 올리기 전에 낼 곳의 규정을 먼저 읽습니다.'))
    cards_=''
    for n,a,b,c,l in [('소금','vp_pc_sogeum','e3_12','기록보관인. 20대 초, 165cm','턱선 길이의 흰 단발, 눈썹을 덮는 앞머리. 오른쪽 눈은 은회색, 왼쪽 눈은 짙은 갈색. 아이보리 코트, 검정 터틀넥'),('물푸레','vp_pc_bro','c_bro_a','소금의 오빠. 30대 초. 실사 178cm, 애니메이션 182cm','실사는 헝클어진 머리와 회색 작업복. 애니메이션은 위가 평평한 머리, 네모 안경, 격자무늬 코트'),('엄마','vp_pc_mom','c_mom_a','두 사람의 어머니. 60대','실사는 묶은 머리와 베이지 니트. 애니메이션은 흰 가닥이 섞인 단발, 앞치마, 가슴에 건 안경'),('검은여우','vp_pc_fox','e4_10','편지의 주인. 185cm','여우 탈, 호박색 눈, 검정 정장과 장갑. 천천히 움직인다')]:
        cards_+=f'<div><div style="display:grid;grid-template-columns:1fr 1fr;gap:1.5mm"><img src="{IMG}pm_{a}.jpg" style="width:100%;height:54mm;object-fit:cover"><img src="{IMG}pm_{b}.jpg" style="width:100%;height:54mm;object-fit:cover"></div><b style="display:block;font-size:12pt;margin:2mm 0 .5mm">{n}</b><span class="red" style="font-size:8.6pt">{c}</span><p style="font-size:8.6pt;margin:.8mm 0 0">{l}</p></div>'
    page(h2('42-3','실사와 애니메이션을 나란히')+'<p>왼쪽은 실사, 오른쪽은 애니메이션입니다. 두 매체의 얼굴이 닮을 필요는 없습니다. 대신 <b>한 매체 안에서는 끝까지 같은 모습</b>이어야 합니다. 애니메이션은 14장에서 정한 인물 시트를 그대로 따릅니다.</p>'
         +f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:6mm 7mm;margin:4mm 0 5mm">{cards_}</div>'
         +dec('드라마 배우를 뽑을 때도 얼굴보다 키 차이와 목소리를 먼저 보기로 했습니다. 머리와 옷은 맞출 수 있지만 키 차이는 화면 구도를 바꿉니다.'))
    page(h2('42-4','키와 크기의 기준')+'<p>그림마다 로봇이 커졌다 작아졌다 하면 보는 사람은 이유를 모른 채 불편해집니다. 사람과 물건을 한 줄에 세우고 눈금을 그립니다. 모든 부서가 이 숫자를 씁니다.</p>'
         +fig('pm_g_scale','실사 기준. 소금 165cm, 물푸레 178cm, 삽은 등불까지 80cm, 데겔은 72cm 책상 위 40cm',cls='contain',h=78,no='그림 42-1')
         +fig('pm_g_scale_a','애니메이션 기준. 가족의 비율은 인물 시트를 따른다',cls='contain',h=62,no='그림 42-2')
         +table(['크기가 정하는 것','결과'],[['소금이 서 있을 때','삽의 등불이 허리 아래에 온다. 빛이 얼굴을 아래에서 비춘다'],['소금이 무릎을 꿇고 몸을 숙일 때','삽과 눈높이가 같아진다. 이마를 댈 수 있다'],['데겔이 책상 위에 있을 때','앉은 소금과 화면의 높이가 같다. 마주 보고 이야기한다']],['34%','66%'])
         +tip('종이를 사람 키만큼 잘라 벽에 붙이고 소품 상자를 옆에 놓아 보면, 그림에서 놓친 크기를 바로 알 수 있습니다.'))
    ba=''.join(f'<div class="grid g2" style="margin-bottom:2mm">{im(a+"_old",41,"<span class=\"tag bad\">처음</span>"+x)}{im(a,41,"<span class=\"tag good\">고친 뒤</span>"+y)}</div>' for a,x,y in [('g112','머리에 노란 기, 두 눈이 모두 갈색','머리는 백금색, 오른쪽 눈만 은회색'),('g103','머리가 어깨를 넘고 얼굴이 가려졌다','턱선 단발. 얼굴과 봉인이 함께 보인다')])
    page(h2('42-5','컷마다 달라지는 주인공 붙잡기')+'<p>AI로 콘티를 그리면 같은 문장을 넣어도 컷마다 다른 사람이 나옵니다. 콘티는 구도와 앵글을 약속하는 그림이라 얼굴이 조금 달라도 쓸 수 있습니다. 하지만 이야기의 열쇠인 <b>짝눈과 머리 모양</b>이 흔들리면 안 됩니다. 스무 컷 남짓을 한 장에 늘어놓고 튀는 컷만 골라 고쳤습니다.</p>'
         +ba
         +table(['무엇이 다른가','고치는 방법','다시 그리나'],[['머리색, 피부의 색기','머리만 골라 채도를 낮춘다. 얼굴은 건드리지 않는다','아니오'],['눈동자 색','눈동자만 다시 칠한다. 빛나는 점은 남긴다','아니오'],['머리 길이, 옷의 모양','문장에 끝나는 자리를 적는다. "턱에서 끝나고 어깨에 닿지 않는다"','예'],['그림체가 다른 얼굴','얼굴 대신 손을 찍는 컷으로 바꾼다','예'],['얼굴 생김새','그대로 둔다. 배우가 정해지면 포토카드가 기준이 된다','아니오']],['26%','54%','20%'])
         +prompt('neat smooth cool platinum-white hair cut in a short jaw-length blunt bob with straight full bangs, hair ends exactly at the jaw and never touches the shoulders','머리 모양을 지키는 문장'))
    hd,rw=rows('렌즈와 벽의 너비, 카메라에서 벽까지 6m')
    page(h2('42-6','평면도 — 카메라 자리를 먼저 정한다')+'<p>위에서 내려다본 그림에 벽, 배우, 카메라를 놓습니다. 카메라 자리를 A, B, C 셋으로 묶으면 조명을 옮기는 횟수가 줄어듭니다. 같은 자리의 컷은 장면이 달라도 이어서 찍습니다.</p>'
         +''.join(f'<figure style="margin:2mm 0 3mm"><img src="{IMG}pm_{k}.jpg" style="width:100%;height:{hh}mm;object-fit:cover"><figcaption>{c}</figcaption></figure>' for k,hh,c in [('pl_a',99,'보관실. 배우에서 벽까지 3m 이상 띄운다. 부채꼴은 카메라가 보는 범위'),('pl_b',95,'승강장. 두 사람 사이 2m. 바닥은 같고 벽 화면과 소품만 바꾼다')]))
    page(''
         +h2('42-7','렌즈가 벽의 너비를 정한다')+'<p>카메라에서 벽까지 6m일 때, 화면을 다 채우는 데 필요한 벽의 너비입니다. 우리 학교 벽보다 넓은 줄이 있으면 렌즈를 바꾸거나 카메라를 벽 쪽으로 옮깁니다.</p>'
         +dia(lens_svg(),'색이 진할수록 좁게 본다. 6m 거리에서 화면 하나를 채우는 벽의 너비',no='그림 42-3')
         +small(table(hd,rw,['18%','15%','15%','52%']))
         +point('필요한 너비는 <b>36mm ÷ 렌즈 mm × 거리</b>입니다. 풀프레임 기준이고, 센서가 작으면 필요한 벽도 좁아집니다. 높이는 카메라를 1.5m에 두었을 때의 값입니다. 카메라를 뒤로 물리면 벽은 더 넓어야 합니다.'))
    hd,rw=rows('벽에 띄울 화면 목록'); h3,r3=rows('장면별 의상과 분장')
    page(h2('42-8','벽 화면과 의상 — 장면 번호로 묶는다')+'<p>벽에 띄울 화면은 여덟 가지지만 새로 만드는 공간은 넷입니다. 일정표 벽은 평면 영상이고, 나머지 셋은 같은 공간에서 불을 끄거나 켠 것입니다. 만들 것이 줄어드는 만큼 시험할 시간이 늘어납니다.</p>'
         +small(table(hd,rw,['9%','25%','23%','21%','22%']))
         +'<div class="grid g4">'+im('vp_hall',18,'L1. 평소')+im('g508',18,'L2. 정전')+im('g108',18,'L4. 종이의 도시')+im('g303',18,'L8. 형광등')+'</div>'
         +h2('','장면별 의상과 분장')+small(table(h3,r3,['10%','34%','22%','34%']))
         +warn('컬러 렌즈는 이어서 네 시간을 넘기지 않습니다. 벽을 바꾸는 시간에 빼고, 눈이 아프다고 하면 바로 멈춥니다.'))
    def sc(s):
        o=f'<div style="display:grid;grid-template-columns:44mm 1fr;gap:7mm;margin-top:4mm"><div>'+''.join(f'<b class="red" style="font-size:8.4pt;display:block">{a}</b><p style="margin:0 0 4mm">{b}</p>' for a,b in (('나오는 이',s['who']),('LED',s['led']),('실물',s['real']),('시간','1분 50초')))+'</div><div>'
        for b in s['b']:
            if b[0]=='d': o+=f'<div style="display:grid;grid-template-columns:16mm 1fr;margin:2.2mm 0;{"color:#9A6410" if b[1]=="데겔" else ""}"><b>{b[1]}</b><span>{b[2]}</span></div>'
            else: o+=f'<p style="margin:2.2mm 0;color:var(--sub)">{b[1]}</p>'
        return o+'</div></div>'
    page(h2('42-9','대본 — 데겔이 말을 건다')+'<p>세 번째 장면입니다. 배우 한 명과 목소리 하나, 책상 하나로 1분 50초를 채웁니다. 왼쪽에 나오는 이와 벽 화면, 실물을 적어 두면 부서마다 자기 줄만 봐도 준비할 수 있습니다.</p>'
         +sc(D['scene3'])
         +h2('','대본에서 콘티로 옮길 때')+table(['대본의 말','콘티에서 정하는 것'],[['"읽지도 않고 예를 누른다"','얼굴이 아니라 손을 찍는다. 습관은 손에 있다'],['"안녕하세요, 소금"','글자를 화면 가득. 관객도 소금과 함께 읽는다'],['"소금이 말을 잃는다"','85mm로 천천히 다가간다. 소리는 공기 순환 장치만'],['"그럼 뭘 달 건데요?"','가장 넓은 컷. 거대한 서가 앞에 작은 사람'],['"커서가 오래 깜빡인다"','아무도 없는 컷 13초. 기다리게 한다']],['36%','64%'])
         +im('g510',30,'3-9. 묻는 사람이 가장 작게 보이는 컷','center 78%'))
    page(h2('42-10','콘티 — 같은 장면을 열 컷으로')+'<p>컷마다 여섯 가지를 적습니다. 크기, 앵글, 렌즈, 움직임, 하는 일, 빛과 소리입니다. 앞의 대본과 나란히 펴 놓고 어느 문장이 어느 컷이 되었는지 찾아보십시오.</p>'
         +dram(D['shots3'])
         )
    hd,rw=rows('만들 것과 살 것'); h3,r3=rows('촬영 전부터 완성까지')
    page(h2('42-11','소품과 일정 — 수량까지 적는다')+'<p>"편지 많이"는 준비할 수 없습니다. 300통이라고 적고, 다시 찍을 여분도 넣습니다.</p>'
         +small(table(hd,rw,['21%','11%','18%','50%']))
         +h2('','촬영 30일 전부터 완성까지')+small(table(h3,r3,['11%','44%','20%','25%'])))
    hd,rw=rows('보관실, 밤과 정전. 15컷')
    page(h2('42-12','콜시트 — 하루를 시간으로 나눈다')+'<p>콜시트는 그날 모이는 사람 모두가 받는 한 장입니다. 사흘 가운데 첫째 날입니다. 장면 번호 순서가 아니라 <b>벽의 밝기 순서</b>로 찍습니다. 벽을 어둡게 바꾸고 노출을 다시 맞추는 일은 하루에 한 번이면 충분합니다.</p>'
         +small(table(hd,rw,['12%','24%','36%','28%']))
         +'<div class="grid g3">'+im('g501',22,'1-2. 오후 3시 30분')+im('g523',22,'7-3. 같은 자리, 5시')+im('g107',22,'3-5. 아침 9시 30분')+'</div>'
         +h2('','시간표를 짜는 순서')+steps(['컷을 벽 화면별로 묶는다. 같은 화면은 붙여 찍는다.','한 컷에 15–25분을 준다. 달리나 편지처럼 다시 놓아야 하는 컷은 두 배로 잡는다.','바꾸는 시간 20분을 따로 적는다. 배우는 이때 렌즈를 빼고 쉰다.','점심 전에 대사가 많은 컷을, 저녁에 말 없는 컷을 둔다.','마지막 30분은 비워 백업한다. 두 벌이 끝나기 전에는 카드를 지우지 않는다.'])
         +point('1-2와 7-3은 처음과 끝에서 만나는 짝입니다. 같은 자리, 같은 렌즈로 이어서 찍고 <b>눈이 가는 곳만</b> 바꿉니다.'))
    page(h2('42-13','애니메이션 — 혼자 만드는 10분')+'<p>혼자 만들 때는 컷마다 새로 정하지 않도록 규칙을 먼저 묶습니다. 이야기 표에서 각 줄은 장면이 하는 일 하나만 적습니다.</p>'
         +small(table(['장면','제목','하는 일','컷','시간'],D['ani'],['9%','20%','43%','9%','19%']))
         +h2('','혼자 만들 때 지키는 규칙')+steps(['기준 그림은 인물마다 한 장. 모든 컷이 그 그림을 본다.','색은 회색에 빨강과 호박색만. 연두는 마지막 장면에서 한 번 쓴다.','첫 화면과 끝 화면, "예"와 "아니오"는 같은 구도로 짝을 만든다.','그림만 이어 붙여 10분을 먼저 본다. 지루한 곳을 자른 다음에 움직임을 만든다.'])
         +'<div class="grid g2">'+im('nw_p10a',47,'3번 장면. 읽지도 않고 "예"를 누른다')+im('nw_p10o',47,'9번 장면. 같은 구도에서 끝까지 읽고 "아니오"를 누른다')+'</div>')
    cell_=lambda q:f'<div style="position:relative"><img src="{IMG}pm_{q[1]}.jpg" style="width:100%;height:55mm;object-fit:cover;display:block"><div style="font-size:8.6pt;line-height:1.45;color:#d9d9dd;margin-top:1.2mm"><b style="color:#e0636b">{q[0]}</b> <span style="color:#8b8b90">{q[2]}초</span> {q[3]}</div></div>'
    page('<div style="position:absolute;inset:0;background:#0d0e10"></div><div style="position:absolute;left:8mm;right:8mm;top:9mm"><b style="color:#fff;font-size:12pt">애니메이션 콘티, 첫 여덟 컷</b> <span style="color:#8b8b90;font-size:8.6pt;margin-left:2mm">처음 1분. 회색 도시에서 지하 보관실로</span></div><div style="position:absolute;left:8mm;right:8mm;top:19mm;display:grid;grid-template-columns:1fr 1fr;gap:4mm 4mm">'+''.join(cell_(q) for q in D['ani12'][:8])+'</div>'+f'<div style="position:absolute;right:8mm;bottom:5mm;font-size:7.2pt;color:#8b8b90">{len(lib.PAGES)+1}</div>',cls='dark bleed',head=False)
    F='<div style="background:#F4F3F1;height:{h}mm"></div>'
    cell=lambda t,h=9:f'<div><span style="font-size:7.6pt;font-weight:700;color:var(--sub);display:block;margin-bottom:1mm">{t}</span><div style="background:#F4F3F1;height:{h}mm"></div></div>'
    blk='<div style="display:grid;grid-template-columns:58mm 1fr;gap:4mm;margin-bottom:4mm"><div style="background:#F4F3F1;height:30mm"></div><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:2mm">'+''.join(cell(t) for t in ('컷, 초','크기, 앵글','렌즈, 움직임','LED, 실물'))+f'<div style="grid-column:span 2">{cell("하는 일",10)}</div><div style="grid-column:span 2">{cell("대사, 빛, 소리",10)}</div></div></div>'
    page(h2('42-14','실습 양식 — 장면 하나를 네 컷으로')+'<p>자기 이야기에서 장면 하나를 골라 대본을 먼저 쓰고, 네 컷으로 나눕니다. 그림은 사람 머리와 몸의 위치만 알아볼 수 있으면 됩니다.</p>'
         +'<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:3mm;margin:3mm 0 5mm">'+cell('장면 번호, 장소, 때')+cell('나오는 이')+cell('벽 화면, 실물')+'</div>'+blk*4
         +h2('','다 쓴 뒤 확인')+checks(['네 컷의 초를 더하면 대본을 소리 내어 읽은 시간과 맞는다','크기가 같은 컷이 이어지지 않는다','렌즈마다 필요한 벽의 너비가 우리 벽보다 좁다','인물의 머리, 옷, 눈 색이 포토카드와 같다']))
