from lib import *
import lib
C=[('LED 전원','벽의 전원 버튼을 누른다. 벽이 왼쪽부터 켜진다','손끝 접사 50mm','딸깍'),('LED가 깨어난다','편지 뒤로 벽이 칸칸이 켜지고 빛이 바닥을 타고 온다','바닥에 붙인 저각 24mm','탁, 탁, 탁'),('눈동자 속 세계','눈에 보관실이 비친다. 한 번 깜빡인다','눈 초접사','숨소리, 음악 시작'),('한 팀이 들어온다','다섯 명이 장비와 편지 상자를 나눠 들고 들어온다','무릎 높이, 문 너머','웃음, 발소리'),('손에 드는 카메라','카메라를 짐벌에 물린다','손 접사 50mm','딸깍'),('빛과 소리','붐 마이크가 화면을 가로지르고 조명이 번진다','바닥에서 올려다봄','작은 소리가 크게'),('빨간 실','집게가 편지를 문다. 초점이 손에서 얼굴로','접사 85mm','종이 스치는 소리'),('안경 속 공간','오퍼레이터의 안경에 보관실이 돌아간다','옆얼굴, 반사','무전'),('렌즈 속 친구','렌즈 유리에 색 차트를 든 친구가 비친다','렌즈 초접사','참던 웃음'),('은회색 눈','붓이 눈꺼풀에 은빛을 얹는다. 소금이 된다','눈 초접사','붓 소리'),('여우가 된다','여우 탈을 내려 쓴다. 웃던 입이 마지막에 가려진다','가슴 위, 저각 50mm','숨소리만'),('슬레이트 틈','슬레이트 사이로 소금이 기다린다. 닫힌다','액자 구도','"액션." 딱'),('LED 월 앞의 한 컷','등불을 든 소금이 걷고 카메라가 천천히 따라 돈다','벽이 다 보이는 와이드','음악이 돌아온다'),('기울어진 눈밭','여우가 고개를 기울인다. 편지가 렌즈를 스친다','기울인 저각 28mm','바람, 낮은 북'),('컷!','손들이 한가운데서 만난다','눕힌 카메라, 올려다봄','"컷! 좋습니다!"'),('색을 입힌다','볼을 굴리자 빛이 회색에서 호박색으로','손 접사','한 겹씩 쌓이는 소리'),('강의실 상영회','친구들이 진짜 편지를 던진다','스크린 쪽에서 얼굴을','종이, 웃음'),('벽 위의 여우','빔프로젝터가 그린 여우의 코에 손끝을 댄다','손 너머 클로즈업','종소리 하나'),('축하','여러 교수의 박수와 꽃다발','어깨 너머','박수'),('다 함께','세 반의 단체 사진. 셔터와 함께 불이 꺼진다','조금 높은 와이드','셔터, 딸깍')]
def cutpage(a,b,title,no,intro):
    t=[3,3,4,3,3,3,3,3,3,3,2,2,4,3,3,3,4,3,2,3]
    h=''
    for i in range(a,b):
        s=sum(t[:i]); n,d,an,so=C[i]
        h+=f'<div style="display:grid;grid-template-columns:40mm 1fr;gap:3mm"><img src="{IMG}fl_{i+1:02d}.jpg" style="width:40mm;height:26mm;object-fit:cover;border-radius:1mm"><div style="font-size:7.9pt;line-height:1.5"><b style="font-size:9.2pt"><span class="red">C{i+1:02d}</span> {n}</b> <span style="color:var(--mute)">{s}–{s+t[i]}초</span><br>{d}<br><span style="color:var(--sub)">{an} / {so}</span></div></div>'
    page(h2(no,title)+f'<p>{intro}</p><div style="display:grid;grid-template-columns:1fr 1fr;gap:7.5mm 6mm;margin:4mm 0 5mm">{h}</div>'+(tip('컷마다 앵글과 소리를 함께 적습니다. 글로만 적은 콘티는 부서마다 다르게 읽습니다.') if a==0 else point('콘티는 약속이면서 초안입니다. 이 스무 컷도 편집하면서 열일곱 컷이 되었습니다. 무엇이 왜 바뀌었는지는 41-7에서 봅니다.')))
def line(w,t,a=''): return f'<div style="display:grid;grid-template-columns:20mm 1fr;margin:1mm 0 1mm 8mm;font-size:9.4pt"><b>{w}</b><span>{f"<span style=color:var(--mute)>({a})</span> " if a else ""}{t}</span></div>'
def act(t): return f'<p style="margin:1.4mm 0">{t}</p>'
def sc(n,t,tm): return f'<h3 style="margin-top:5mm">장면 {n}. {t} <span style="color:var(--red);font-size:8.6pt;margin-left:2mm">{tm}</span></h3>'
def film():
    # 완성본만 싣는다. 처음 콘티와 고친 과정은 bak/1226b/book9.py 에 보관.
    page(chapter('41','미리 보는 수업 — 「불이 켜진다」','한 학기를 51초로 줄인 영상입니다. 첫 시간에 함께 보고, 열다섯 주 동안 무엇을 하게 되는지 미리 그려 봅니다.')
         +fig('fl_cover','빈 편지 한 통이 모두의 손을 지나며 채워집니다',h=88,no='그림 41-1')
         +'<p>꺼진 벽에 불이 켜지고, 한 팀이 장비를 나눠 들고 들어옵니다. 실을 걸고, 분장을 하고, 벽 앞에서 한 컷을 찍습니다. 강의실에서 함께 본 다음 단체 사진을 남깁니다. 마지막에 눈이 감기며 내레이션이 말합니다. "다음 불은, 네가 켠다."</p>'
         +h2('','보면서 찾을 것')+steps(['<b>내가 하고 싶은 일</b>을 하는 사람을 한 명 고른다. 연출, 촬영, 분장, 소품, 배우, 언리얼 가운데 하나다.','<b>처음 보는 장비</b>를 하나 적는다. 이름은 몰라도 된다. 다음 쪽부터 언제 배우는지 나온다.','편지가 <b>누구의 손을 지나는지</b> 세어 본다. 한 편은 여러 사람이 만든다는 뜻이다.'])
         +tip('이 영상은 AI로 만든 수업 소개 영상입니다. 7주차에는 같은 이야기를 우리 손으로 직접 찍습니다.'))
    F=[('제목','0–2초','어두운 무대에 제목이 뜨고 연기처럼 흩어진다',''),('벽이 켜진다','2–4.5초','빛이 왼쪽에서 오른쪽으로 번진다','1주차 볼륨 견학과 안전'),('한 팀이 들어온다','4.5–7.5초','"조명 다 챙겼지?" "응, 다 챙겼어. 가자!"','1주차 역할 지원과 오디션'),('손에 드는 카메라','7.5–10초','카메라를 짐벌에 물린다','5주차 콘티와 카메라 동선'),('렌즈 속 친구','10–12.5초','색 차트를 든 친구가 렌즈에 비친다','6주차 색 맞추기, 기술 리허설'),('빨간 실','12.5–15초','집게가 편지를 문다','3주차 소품'),
       ('언리얼 작업','15–18초','만드는 공간이 뒤의 벽에도 뜬다','4주차 언리얼과 MCP'),('여우가 된다','18–20.5초','탈을 쓰자 소리가 낮아진다','3주차 룩과 의상'),('은회색 눈','20.5–23초','붓이 눈꺼풀에 은빛을 얹는다','3주차 분장과 렌즈'),('슬레이트','23–26초','딱. 촬영이 시작된다','7주차 공동작 촬영'),('LED 월 앞의 한 컷','26–28.5초','내레이션 "한 사람의 이야기가"','7주차 공동작 촬영'),('눈밭의 여우','28.5–31.5초','같은 벽에 화면만 바꾸면 설산이 된다','7주차 공동작 촬영'),
       ('손을 모은다','31.5–34초','"하나, 둘, 셋, 화이팅!"','9주차 여섯 명이 한 팀'),('강의실 상영회','34–36.5초','내레이션 "모두의 장면이 된다"','8주차 공동작 시사회'),('축하','36.5–39.5초','박수와 꽃다발','15주차 기말 상영회'),('다 함께','39.5–42초','단체 사진. 셔터','15주차 기말 상영회'),('편지 벽','42–45초','손끝에서 빛이 번진다','9주차부터 내 이야기'),('감기는 눈','45–51초','내레이션 "다음 불은, 네가 켠다"','')]
    def cut(a,b,no,t,intro):
        g=''.join(f'<div style="font-size:8.8pt;line-height:1.5"><img src="{IMG}fin{i:02d}.jpg" style="width:100%;height:45mm;object-fit:cover;display:block;margin-bottom:1.6mm;border-radius:1mm"><b style="font-size:10.6pt">{n}</b> <span style="color:var(--mute);font-size:8pt">{tm}</span><br><span style="color:var(--sub)">{d}</span>'+(f'<br><b class="red">{w}</b>' if w else '')+'</div>' for i,(n,tm,d,w) in list(enumerate(F,1))[a:b])
        page(h2(no,t)+f'<p>{intro}</p><div style="display:grid;grid-template-columns:1fr 1fr;gap:7mm 6mm;margin-top:3mm">{g}</div>')
    cut(0,6,'41-1','모인다 — 0초에서 15초','불을 켜고, 사람을 모으고, 도구를 손에 익힙니다. 빨간 글씨는 그 장면을 몇 주차에 배우는지이며, 229쪽 전공 실습의 15주 계획을 따릅니다.')
    cut(6,12,'41-2','만든다 — 15초에서 31.5초','공간을 짓고, 다른 사람이 되고, 벽 앞에서 찍습니다. 이 수업의 한가운데입니다.')
    cut(12,18,'41-3','보여 준다 — 31.5초에서 51초','함께 보고, 박수를 받고, 다음 이야기를 고릅니다. 마지막 장면은 여러분의 차례입니다.')
    page(h2('41-4','영상 속 한 학기')+'<p>영상의 순서와 배우는 순서는 조금 다릅니다. 아래 표는 배우는 순서입니다. 앞의 여덟 주는 반 전체가 한 편을, 뒤의 일곱 주는 여섯 명이 자기 이야기를 만듭니다.</p>'
         +fig('fl_cls','7주차. 연기, 촬영, 분장, 소품, 연출을 나눠 맡아 한 편을 찍는다',h=66,no='그림 41-2')
         +table(['주','영상에서 본 장면','내 손에 남는 것'],[['1–2','벽이 켜진다, 한 팀이 들어온다','내 역할, 씬 목록'],['3','빨간 실, 여우, 은회색 눈','분장과 소품 사진'],['4','언리얼 작업','보관실 레벨'],['5–6','손에 드는 카메라, 렌즈 속 친구','콘티, 촬영 준비서'],['7','슬레이트, LED 월, 눈밭','함께 찍은 한 편'],['8','강의실 상영회','다른 역할이 준 의견'],['9–14','손을 모은다, 편지 벽','내 이야기 3분'],['15','축하, 다 함께','상영회, 포트폴리오']],['14%','46%','40%'])
         +table(['준비','목록'],[['카메라','미러리스 한두 대, 짐벌, 삼각대'],['소리와 빛','붐 마이크, 녹음기, LED 조명 두 개, 반사판'],['소품','종이 편지, 빨간 실, 집게, 종이눈, 여우 탈']],['20%','80%']))
    page(h2('41-5','직접 찍는 3분 — 대본')+'<p>7주차에 반 전체가 나누어 찍는 대본입니다. 아홉 장면, 스물여섯 컷 가운데 세 장면을 옮깁니다.</p>'
         +table(['인물','맡은 일','한 줄'],[['지우','연출','처음이라 "액션"이 작다. 편지를 줍는 사람'],['민재, 현우','소품, 촬영','편지 삼백 통을 만든 친구, 긴장한 사람을 웃기는 친구'],['서연','분장','말수가 적고 손이 정확하다'],['하린, 도윤','배우','소금과 검은여우']],['20%','18%','62%'])
         +sc(1,'학교 스튜디오, 새벽','0:00–0:18')+act('완전한 어둠. 발소리가 다가와 멈춘다. 천장 조명 하나가 켜진다. 지우가 바닥에서 편지를 줍는다. 받는 사람 칸에 "다음 사람에게"라고만 적혀 있다. 전원 버튼을 누른다. 벽이 왼쪽부터 칸칸이 켜진다.')+line('지우','빈 편지네.','혼잣말')
         +sc(4,'분장실, 낮','1:06–1:26')+act('서연이 하린의 눈꺼풀에 은빛을 얹는다. 하린이 눈을 뜬다. 표정이 사라진다. 이제 소금이다.')+line('하린','…몇 시간 남았죠?','소금의 목소리로')+line('서연','칠십이 시간. 아니, 십 분.','웃으며')+act('거울 틀에 꽂힌 편지에 세 사람이 차례로 한 줄씩 적는다.')
         +sc(9,'스튜디오, 밤','2:42–3:00')+act('사람들이 빠져나간다. 지우가 편지를 펼친다. 다섯 사람의 글씨가 있다. 지우가 마지막 한 줄을 적는다.')
         +'<div class="box" style="font-weight:700">실은 내가 묶었다 / 초점은 맞았다 / 눈은 내가 그렸다 / 기다려 줘서 고마워 / 탈 안에서 웃고 있었다 / 불은 내가 켰다</div>'+act('새 편지를 바닥에 내려놓고 전원 버튼을 누른다. 벽이 꺼진다.')
         +table(['날','장면','준비'],[['첫째 날, 21컷','1–6. 스튜디오, 분장실, 보관실, 설산','벽 화면은 전날 넣어 둔다. 한 컷에 20분'],['둘째 날, 5컷','7–9. 편집실, 상영회, 단체 사진','출연 동의서를 먼저 받는다']],['20%','40%','40%']))
    page(h2('41-6','만들 때 지킬 두 가지')+'<p><b>벽은 하나로 정하고, 확인은 사람이 합니다.</b> 콘티를 AI로 그릴 때는 우리 스튜디오를 닮은 빈 그림 한 장을 먼저 만들고, 벽이 나오는 모든 컷에 그 그림을 붙입니다.</p>'
         +fig('fl_base','기준 그림. 폭 약 10m, 높이 약 3m. 사람 한 명을 세워 크기를 잰다',h=66,no='그림 41-3')
         +prompt('Exactly the studio of image 1: keep the same LED wall, same size, same gentle curve, same ceiling and floor. The wall now displays ...','기준 그림을 지키는 문장')
         +table(['매번 묻는 것','확인하는 방법'],[['이야기가 맞나','소리를 끄고 본다. 그림만으로 이야기가 이어지는지 말해 본다'],['같은 사람, 같은 곳인가','컷을 한 장에 늘어놓는다. 튀는 컷이 바로 보인다'],['진짜 같은가','한 프레임씩 넘긴다. 눈을 감고 소리만 듣는다'],['우리가 할 수 있나','스튜디오에 가서 잰다. 장비 목록과 하나씩 맞춘다'],['써도 되나','이미지 검색으로 찾아본다. AI로 만들었다고 밝힌다']],['30%','70%'])
         +warn('사다리는 한 명이 꼭 잡습니다. 종이눈은 미끄러우니 컷마다 치웁니다. 컬러 렌즈는 본인 것만 쓰고 나눠 끼지 않습니다. 얼굴이 나오는 사람에게는 출연 동의를 먼저 받습니다.')
         +h2('','실습 과제')+steps(['영상을 보고 하고 싶은 역할과 까닭을 세 줄로 적는다.','우리 스튜디오 벽의 폭과 높이를 재서 기준 그림을 한 장 만든다.']))


def pipemap():
    R='#b3313a'; cell=lambda t,bg='#f2f2f4',c='var(--ink)',b=500: f'<div style="background:{bg};color:{c};font-weight:{b};min-height:9.4mm;display:flex;align-items:center;justify-content:center;text-align:center;padding:.6mm 1mm;line-height:1.28">{t}</div>'
    H=[('개발','1–2주'),('프리프로덕션','3–6주'),('프로덕션','7주'),('포스트','8주'),('공개 · 확장','9주부터')]
    h='<div style="display:grid;grid-template-columns:21mm repeat(5,1fr);gap:1.1mm;font-size:7.7pt;margin:3mm 0 1.6mm"><div></div>'
    for i,(a,b) in enumerate(H): h+=f'<div style="background:{R if i==1 else "#2e2e33"};color:#fff;font-weight:800;font-size:8.6pt;padding:1.6mm 2.6mm 1.6mm 1mm;text-align:center;line-height:1.25;{"" if i==4 else "clip-path:polygon(0 0,91% 0,100% 50%,91% 100%,0 100%);"}">{a}<br><span style="font-weight:500;font-size:7.2pt">{b}</span></div>'
    for j,(t,cs) in enumerate([('연출 · 원작',['원작 분석<br>씬 목록','콘티<br>프리비즈','컷마다 확인','편집','상영, 출품']),('버추얼 아트',['무드보드<br>룩 시안','3D 에셋 →<br>언리얼 레벨','현장에서<br>빛 · 위치 수정','셋 익스텐션','같은 공간으로<br>전시']),('촬영 · 브레인 바',['LED인지<br>초록인지','테크비즈<br>색 · 젠락 점검','LED 촬영<br>트래킹 기록','색보정','장비 값 정리']),('미술 · 의상 · 배우',['인물 해석<br>색 규칙','소품 제작<br>리허설','연기<br>실물 세트','보충 촬영','소품 보관']),('음향 · 홍보',['소리 목록','가이드 녹음<br>일정표','동시녹음<br>현장 기록','사운드, 자막<br>9:16','배포, 의뢰'])]):
        h+=f'<div style="font-weight:700;display:flex;align-items:center;line-height:1.3">{t}</div>'
        for i,c in enumerate(cs): h+=cell(c,R,'#fff',800) if (j,i) in ((1,1),(2,2)) else cell(c,'#fbedee' if i==1 else '#f2f2f4')
    h+=f'<div style="font-weight:800;color:{R};display:flex;align-items:center">결정 잠금</div>'+''.join(f'<div style="display:flex;align-items:center;justify-content:flex-end;gap:1.2mm;font-weight:700;text-align:right;line-height:1.25;min-height:8mm">{t}<i style="flex:none;width:2.6mm;height:2.6mm;background:{R};transform:rotate(45deg)"></i></div>' for t in ['원작과<br>색 규칙','콘티, 레벨<br>일정(PPM)','촬영본','시사 의견'])+'<div></div>'
    h+='<div style="font-weight:800">남는 것</div>'+''.join(f'<div style="text-align:center;color:var(--sub);line-height:1.3">{t}</div>' for t in ['세계관 바이블','PPM 북<br>언리얼 레벨','원본<br>카메라 기록','완성본','크레딧<br>에셋 묶음'])
    return h+f'<div></div><div style="grid-column:3/6;background:#f6d9db;color:{R};font-weight:800;text-align:center;padding:1.4mm;clip-path:polygon(0 50%,4% 0,100% 0,100% 100%,4% 100%)">시사 의견은 같은 언리얼 공간으로 돌아가 고친다</div><div></div></div><p class="note"><b class="red">그림 {state["chno"]}-1</b> 가로는 시간, 세로는 부서입니다. 빨간 칸이 가장 무거운 두 곳이고, 마름모는 결정을 잠그는 날입니다.</p>'

def sigmap():
    B=[('카메라 + 트래커','위치, 회전, 초점'),('라이브 링크','엔진이 값을 받는다'),('렌더 노드','벽을 나눠 그린다'),('LED 프로세서','색과 밝기'),('LED 월','안은 정밀<br>밖은 빛')]
    h='<div style="display:flex;align-items:stretch;gap:1mm;margin:2mm 0 1.4mm">'
    for i,(a,b) in enumerate(B): h+=(f'<div style="flex:none;align-self:center;color:var(--red);font-weight:800;font-size:11pt">→</div>' if i else '')+f'<div style="flex:1;background:{"var(--red)" if i==2 else "#2a2a2f"};color:#fff;text-align:center;padding:2.4mm 1mm;line-height:1.4"><b style="font-size:8.8pt">{a}</b><br><span style="font-size:7.6pt">{b}</span></div>'
    return h+f'</div><div style="background:#f6d9db;color:var(--red);font-weight:800;text-align:center;font-size:8.4pt;padding:1.3mm;clip-path:polygon(0 50%,3% 0,100% 0,100% 100%,3% 100%)">카메라가 벽을 찍고, 움직이면 처음부터 다시</div><p class="note" style="margin-top:1.4mm"><b class="red">그림 {state["chno"]}-1</b> 언리얼의 공간이 벽에 뜨는 길. 문제가 생기면 왼쪽부터 따라가며 어디에서 늦거나 틀어졌는지 찾습니다.</p>'
