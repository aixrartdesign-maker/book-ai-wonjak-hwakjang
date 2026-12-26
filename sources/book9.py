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
    page(chapter('41','수업 영상 한 편 — 「불이 켜진다」','배운 것을 짧은 영상 한 편으로 묶습니다. 수업을 소개하는 51초 영상과 학생이 직접 찍는 3분 대본입니다. 완성본을 먼저 보고, 처음 콘티에서 무엇을 왜 고쳤는지 거꾸로 따라갑니다.')
         +fig('fl_cover','빈 편지 한 통이 모두의 손을 지나며 채워집니다',h=84,no='그림 41-1')
         +'<p>새벽의 학교 스튜디오. 처음 연출을 맡은 지우가 불을 켜다가 "다음 사람에게"라고 적힌 빈 편지를 줍습니다. 카메라를 준비하고 실을 걸고 분장을 하는 동안, 편지는 사람들의 손을 지나고 저마다 몰래 한 줄씩 적습니다.</p><p>지우의 "액션"은 작게 떨리지만 "컷!"은 크게 울립니다. 상영회가 끝나고 모두 떠난 뒤, 지우는 가득 찬 편지를 읽습니다. 그리고 새 편지 한 통을 바닥에 내려놓고 불을 끕니다.</p>'
         +table(['인물','맡은 일','한 줄'],[['지우','연출','처음이라 "액션"이 작다. 편지를 줍는 사람'],['민재','소품','편지 삼백 통을 손으로 만들었다'],['현우','촬영','긴장한 사람을 웃긴다'],['서연','분장','말수가 적고 손이 정확하다'],['하린, 도윤','배우','소금과 검은여우. 여우는 탈 때문에 얼굴이 안 보인다']],['20%','16%','64%']))
    F=[('제목','0–2초','어두운 무대 한가운데 Virtual Production. 연기처럼 흩어진다'),('벽이 켜진다','2–4.5초','탁. 빛이 왼쪽에서 오른쪽으로'),('한 팀이 들어온다','4.5–7.5초','"조명 다 챙겼지?" "응, 다 챙겼어. 가자!"'),('손에 드는 카메라','7.5–10초','딸깍'),('렌즈 속 친구','10–12.5초','"롤!" 웃음'),('빨간 실','12.5–15초','종이 스치는 소리'),('언리얼 작업','15–18초','만드는 공간이 뒤의 벽에도 뜬다'),('여우가 된다','18–20.5초','탈을 쓰자 소리가 낮아진다'),('은회색 눈','20.5–23초','붓 소리'),('슬레이트','23–26초','딱'),('LED 월 앞의 한 컷','26–28.5초','내레이션 "한 사람의 이야기가"'),('눈밭의 여우','28.5–31.5초','편지가 렌즈를 스친다'),('손을 모은다','31.5–34초','"하나, 둘, 셋, 화이팅!"'),('강의실 상영회','34–36.5초','내레이션 "모두의 장면이 된다"'),('축하','36.5–39.5초','서로 다른 박수'),('다 함께','39.5–42초','셔터'),('편지 벽','42–45초','손끝에서 빛이 번진다'),('감기는 눈','45–51초','검은 화면. 내레이션 "다음 불은, 네가 켠다"')]
    g=''.join(f'<div style="font-size:7.7pt;line-height:1.42"><img src="{IMG}fin{i:02d}.jpg" style="width:100%;height:24.2mm;object-fit:cover;display:block;margin-bottom:.8mm"><b style="font-size:8.8pt">{a}</b> <span style="color:var(--mute)">{t}</span><br><span style="color:var(--sub)">{d}</span></div>' for i,(a,t,d) in enumerate(F,1))
    page(h2('41-1','완성본 먼저 — 51초, 열일곱 컷')+f'<p>먼저 끝을 봅니다. 제목과 마지막 검은 화면을 빼면 열일곱 컷이고, 화면 글자는 제목과 마지막 한 줄뿐입니다.</p><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3mm 3.4mm;margin-top:2mm">{g}</div>')
    def ba(a,b,h,p,w): return f'<div style="display:grid;grid-template-columns:47mm 47mm 1fr;gap:3mm;margin-bottom:4.4mm;align-items:start"><figure style="margin:0"><img src="{IMG}{a}.jpg" style="height:27mm;object-fit:cover"><figcaption style="margin-top:.8mm"><b>처음</b></figcaption></figure><figure style="margin:0"><img src="{IMG}{b}.jpg" style="height:27mm;object-fit:cover"><figcaption style="margin-top:.8mm"><b>고친 뒤</b></figcaption></figure><div style="font-size:8.6pt;line-height:1.55"><b style="font-size:9.6pt;display:block">{h}</b>{p}<span style="display:block;color:var(--red);font-weight:700;margin-top:.6mm">{w}</span></div></div>'
    page(h2('41-2','무엇이 바뀌었나 — 스무 컷에서 열일곱 컷으로')+'<p>처음 콘티와 완성본 사이에서 가장 크게 바뀐 다섯 곳입니다. AI는 다섯 번 모두 그럴듯한 그림을 냈습니다. 이상하다고 말한 것은 사람이었습니다.</p>'
         +ba('fl_rail','fl_13','멋있지만 찍을 수 없다','레일과 이동차, 아주 큰 벽이 나왔다. 삼각대 한 대와 우리 벽 크기로 바꿨다.','의심한 것. 우리 학교에 있는가')
         +ba('fl_12','fin10','두 눈의 색이 컷마다 다르다','화면에서 볼 때 왼쪽은 은회색, 오른쪽은 갈색으로 정하고 눈동자만 다시 칠했다.','의심한 것. 앞 컷과 같은 사람인가')
         +ba('fl_08','fin07','같은 장비 자랑이 반복된다','붐 마이크, 안경, 색보정 컷을 빼고 공간을 만드는 언리얼 작업 컷을 넣었다.','의심한 것. 이 컷이 새로 알려 주는 것이 있는가')
         +ba('fl_19','fin15','박수와 웃음이 모두 똑같다','사람마다 빠르기와 크기를 다르게 했다. 멈춘 사람도 있다.','의심한 것. 진짜 사람들은 이렇게 하는가')
         +ba('fl_03','fin18','눈 컷의 자리가 아깝다','세 번째에 있던 눈을 맨 끝으로 옮겼다. 눈이 감기면서 영상이 끝난다.','의심한 것. 이 컷이 가장 힘을 쓰는 자리인가')
         +dec('다시 만들기 전에 <b>편집으로 풀리는지</b>부터 봅니다. 빼기, 옮기기, 덧칠하기로 풀리면 새로 만들지 않습니다.'))
    def pr(n,t,a,q,b): return f'<h3 style="margin:5mm 0 1.4mm"><span class="red">{n}</span> {t}</h3><div style="display:grid;grid-template-columns:1fr 1fr;gap:3.5mm">{prompt(a,"처음 문장")}{prompt(b,"고친 문장")}</div><p style="margin:-1.6mm 0 0;font-size:9.2pt"><b>그 사이에 사람이 한 일.</b> {q}</p>'
    page(h2('41-3','고친 문장 — 프롬프트는 한 번에 끝나지 않는다')+'<p>좋은 문장을 외우는 것보다 <b>나온 그림을 보고 문장을 고치는 힘</b>이 오래 갑니다. 처음 문장은 이해를 돕기 위해 짧게 줄였습니다.</p>'
         +pr('1','벽의 크기가 컷마다 달랐다','An actress stands in front of a large curved LED wall that shows an old archive.','그림을 한 줄로 늘어놓고 벽의 양 끝을 견주었다. "크다"는 말이 매번 다르게 읽힌 것을 알고, 말 대신 기준 그림을 붙였다.','Exactly the studio of image 1: keep the same LED wall, same size, same gentle curve, same ceiling and floor. The wall now displays an old archive.')
         +pr('2','움직일 것과 그대로 둘 것을 적지 않았다','She walks with a lantern in front of the LED wall.','무엇이 움직이고 무엇이 그대로인지 나누어 적었다. 움직이지 말아야 할 것을 적는 문장이 더 길어졌다.','She walks calmly from right to left, the lantern swinging softly. The LED wall, ceiling and room keep their exact shape and size. No text, no logo.')
         +pr('3','여우로 보이지 않았다','Point of view from inside the fox mask.','탈 안쪽에서 본 화면은 눈구멍 두 개로만 보여 가면인지 여우인지 알 수 없었다. 설명 없이 읽히는지를 기준으로 삼아 시점을 탈 밖으로 옮겼다.','He pulls the fox mask down over his face. The smiling mouth is the last thing to be covered. Low angle, 50mm.')
         +warn('문장으로 풀리지 않는 것도 있습니다. 복도를 걷는 학생들이 영어로 말한 컷은 그림은 그대로 두고 <b>목소리만 한국어로</b> 바꿨습니다. 다시 뽑으면 잘 나온 걸음까지 잃기 때문입니다.'))
    frm='<div style="display:grid;grid-template-columns:14mm 1fr 1fr 1fr;gap:1.6mm 2mm;margin-top:2mm">'+''.join(f'<span style="font-size:7.6pt;font-weight:700;color:var(--sub)">{t}</span>' for t in ('컷','AI가 낸 것','내가 의심한 것, 확인한 방법','내 결정과 이유'))+'<div style="background:#F4F3F1;height:11.5mm"></div>'*12+'</div>'
    page(h2('41-4','검증은 사람이 한다')+'<p>AI는 자신 있게 틀립니다. 틀렸다고 알려 주지도 않습니다. 그래서 만드는 사람이 <b>주인의 자리</b>에 있어야 합니다. 맡기되 믿지 않고, 매번 같은 다섯 가지를 묻습니다.</p>'
         +table(['묻는 것','AI가 자주 틀리는 곳','확인하는 방법'],[['이야기가 맞나','그림은 예쁜데 앞뒤가 이어지지 않는다','소리를 끄고 본다. 그림만으로 이야기가 이어지는지 말해 본다'],['같은 사람, 같은 곳인가','눈 색, 머리 길이, 벽의 크기','컷을 한 장에 늘어놓는다. 튀는 컷이 바로 보인다'],['진짜 같은가','똑같은 박수, 여섯 번째 손가락, 흐르는 글자','한 프레임씩 넘긴다. 눈을 감고 소리만 듣는다'],['우리가 할 수 있나','없는 장비, 너무 큰 무대, 많은 사람','스튜디오에 가서 잰다. 장비 목록과 하나씩 맞춘다'],['써도 되나','로고, 실제 인물을 닮은 얼굴, 남의 작품을 닮은 그림','이미지 검색으로 찾아본다. AI로 만들었다고 밝힌다']],['20%','35%','45%'])
         +steps(['만들기 전에 <b>기대하는 결과를 한 줄로 먼저 적는다.</b> 적어 두지 않으면 나온 그림에 마음이 끌려간다.','결과를 보고 마음에 드는 이유와 걸리는 이유를 하나씩 적는다. 걸리는 것이 없으면 옆 사람에게 묻는다.','하나만 바꿔서 다시 만든다. 여러 가지를 한꺼번에 바꾸면 무엇이 효과였는지 모른다.','세 번 고쳐도 안 되면 방법을 바꾼다. 자르기, 옮기기, 덧칠하기, 직접 찍기가 남아 있다.'])
         +h2('','실습 양식 — 내가 고친 것')+frm)
    page(h2('41-5','벽은 하나로 정한다')+'<p>AI로 콘티 그림을 만들면 컷마다 LED 벽의 크기와 모양이 달라집니다. 어떤 컷은 극장만 하고 어떤 컷은 텔레비전만 합니다. 그래서 <b>빈 스튜디오 그림 한 장</b>을 먼저 만들고, 벽이 나오는 모든 컷을 그 그림을 보고 다시 그리게 했습니다.</p>'
         +fig('fl_base','기준 그림. 폭 약 10m, 높이 약 3m. 사람 한 명을 세워 크기를 잰다',h=66,no='그림 41-2')
         +grid(3,[('fl_02','C02. 벽이 켜지는 순간'),('fl_14','C14. 기울인 구도'),('fl_20','C20. 단체 사진')],h=28)
         +steps(['우리 학교 스튜디오에 가서 벽의 폭과 높이, 휜 정도, 천장과 바닥을 사진으로 남긴다.','빈 공간 그림을 한 장 만들고 사람 한 명을 세운다. 사람 키가 자가 된다.','모든 컷에 이 그림을 첫 번째 참고 그림으로 넣고 "같은 벽, 같은 크기"라고 적는다.','그림을 한 줄로 늘어놓고 벽의 양 끝과 높이를 견준다. 다르면 그 컷만 다시 만든다.'])
         +prompt('Exactly the studio of image 1: keep the same LED wall, same size, same gentle curve, same ceiling and floor. The wall now displays ...','기준 그림을 지키는 문장'))
    page(h2('41-6','학교에서 찍을 수 있게 줄이기')+'<p>첫 콘티는 멋있었지만 학교에서 찍을 수 없었습니다. 레일과 이동차, 천장 촬영, 90명이 앉는 극장이 들어 있었습니다. 이야기는 그대로 두고 장비와 인원을 줄였습니다.</p>'
         +grid(2,[('fl_rail','<span class="tag bad">처음</span>레일 위 이동차, 아주 큰 곡면 벽'),('fl_13','<span class="tag good">고친 뒤</span>삼각대 한 대, 학교 크기의 벽')],h=52)
         +table(['처음 콘티','왜 어려운가','바꾼 방법'],[['레일과 이동차','설치에 반나절, 다룰 줄 아는 사람이 필요하다','삼각대에서 천천히 돌리기, 짐벌'],['천장에서 내려다보기','높은 곳 작업은 안전 교육과 장비가 필요하다','문 너머 무릎 높이에서 한 팀만'],['90명 극장','대관, 동의서, 통제 인원','강의실에 한 반, 편지는 옆에서 던진다'],['빛으로 만든 여우가 객석을 돈다','실제로는 보이지 않는다','빔프로젝터로 벽에 여우를 비춘다'],['탈 안쪽에서 본 시점','눈구멍이 가면처럼 보여 여우로 읽히지 않는다','탈을 내려 쓰는 순간을 밖에서']],['27%','36%','37%'])
         +dec('무엇을 남길지는 이야기가 정합니다. 편지가 손에서 손으로 가는 컷은 모두 남기고, 규모를 자랑하는 컷은 뺐습니다.'))
    TG=[('합침','C02와 한 컷으로'),('남김','첫 컷이 되었다'),('옮김','맨 끝으로'),('남김',''),('남김',''),('뺌','장비가 겹친다'),('옮김','렌즈 컷 뒤로'),('뺌','언리얼 작업 컷으로'),('남김',''),('고침','눈 색을 맞춤'),('고침','탈을 쓰는 순간으로'),('고침','두 눈의 색'),('고침','레일 대신 삼각대'),('남김',''),('고침','"하나, 둘, 셋, 화이팅!"'),('뺌','설명하는 컷'),('남김',''),('옮김','끝에서 두 번째로'),('고침','박수를 사람마다 다르게'),('고침','말을 지우고 셔터만')]
    col={'남김':'#58585c','고침':'#b3313a','옮김':'#8a5a12','뺌':'#1f1f21','합침':'#8a5a12'}
    h=''.join(f'<div style="font-size:7.5pt;line-height:1.42"><img src="{IMG}fl_{i:02d}.jpg" style="width:100%;height:23.5mm;object-fit:cover;display:block;margin-bottom:.9mm;{"opacity:.38;filter:grayscale(1)" if TG[i-1][0]=="뺌" else ""}"><b style="font-size:8.4pt"><span class="red">C{i:02d}</span> {C[i-1][0]}</b><br><span style="color:var(--sub)">{C[i-1][2]}</span><br><b style="color:{col[TG[i-1][0]]}">{TG[i-1][0]}</b> {TG[i-1][1]}</div>' for i in range(1,21))
    page(h2('41-7','처음 콘티 — 스무 컷이 겪은 일')+f'<p>처음 세운 1분 콘티입니다. 그림 아래에 이 컷이 어떻게 되었는지 적었습니다. 그대로 남은 컷은 여섯, 나머지 열넷은 고치거나 옮기거나 뺐습니다.</p><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:3.6mm 3.2mm;margin-top:2mm">{h}</div>'
         +'<p style="margin-top:3mm"><b>콘티는 약속이면서 초안입니다.</b> 고친 자국이 많을수록 여러 번 확인한 콘티입니다.</p>')
    page(h2('41-8','3분 대본 — 대사를 넣는다')+'<p>소개 영상에는 짧은 외침 몇 마디와 내레이션 세 줄만 있습니다. 학생이 직접 찍는 3분은 처음 콘티 스무 컷에 여섯 컷을 더해 스물여섯 컷이고, 짧은 대사를 넣습니다. 세 장면을 옮깁니다.</p>'
         +sc(1,'학교 스튜디오, 새벽','0:00–0:18')+act('완전한 어둠. 발소리가 다가와 멈춘다. 천장 조명 하나가 켜지고 바닥에 동그란 빛이 생긴다.')+act('지우가 편지를 줍는다. 받는 사람 칸에 "다음 사람에게"라고만 적혀 있다. 전원 버튼을 누른다. 딸깍. 벽이 왼쪽부터 칸칸이 켜진다.')+line('지우','빈 편지네.','혼잣말')
         +sc(4,'분장실, 낮','1:06–1:26')+act('서연이 하린의 눈꺼풀에 은빛을 얹는다. 하린이 눈을 뜬다. 표정이 사라진다. 이제 소금이다.')+line('하린','…몇 시간 남았죠?','소금의 목소리로')+line('서연','칠십이 시간. 아니, 십 분.','웃으며')+act('거울 틀에 꽂힌 편지에 세 사람이 차례로 한 줄씩 적는다.')
         +sc(9,'스튜디오, 밤','2:42–3:00')+act('사람들이 빠져나간다. 지우가 편지를 펼친다. 다섯 사람의 글씨가 있다. 지우가 마지막 한 줄을 적는다.')
         +'<div class="box" style="font-weight:700">실은 내가 묶었다 / 초점은 맞았다 / 눈은 내가 그렸다 / 기다려 줘서 고마워 / 탈 안에서 웃고 있었다 / 불은 내가 켰다</div>'+act('새 편지를 바닥에 내려놓고 전원 버튼을 누른다. 벽이 꺼진다.')
         +table(['날','장면','준비'],[['첫째 날, 21컷','1–6. 스튜디오, 분장실, 보관실, 설산','한 컷에 20분, 7시간쯤. 벽 화면은 전날 넣어 둔다'],['둘째 날, 5컷','7–9. 편집실, 강의실 상영회, 단체 사진','상영회 날에 맞춘다. 출연 동의서를 먼저 받는다']],['20%','40%','40%']))
    page(h2('41-9','그림을 움직이게 하기')+'<p>콘티 그림을 첫 화면으로 넣어 3–4초 영상을 만듭니다. 촬영 전에 리듬을 확인하는 미리보기로 씁니다. 남에게 보일 때는 AI로 만든 영상이라고 말이나 글로 먼저 밝힙니다.</p>'
         +'<div class="grid g2">'+''.join(f'<figure><img src="{IMG}flv_{i}.jpg" style="height:38mm"></figure>' for i in range(1,5))+'</div><p class="note">C01을 움직인 네 순간. 손가락과 벽의 모양은 그대로이고 빛만 왼쪽에서 오른쪽으로 번진다</p>'
         +table(['고를 때 보는 것','이번 작업의 판단'],[['모델','한 편은 한 모델로. 섞으면 선명도와 움직임이 달라 이어 붙인 자리가 보인다'],['해상도','1920×1080. 강의실 스크린에 띄울 크기'],['길이','한 컷 3초, 걷는 컷만 4초. 짧을수록 덜 어색하고 비용도 적다'],['비용','한 컷에 7.5크레딧, 4초는 10크레딧(2026년 12월 견적). 먼저 한 컷만 시험하고 나머지를 만든다'],['사람이 많은 컷','많은 얼굴은 쉽게 일그러지고 박수는 똑같이 맞춰진다. 움직임을 작게 적고, 얼굴과 손을 한 명씩 확인한다']],['24%','76%'])
         +steps(['가장 어려운 컷 하나를 먼저 만든다. 로고가 찍히는지, 걸음이 자연스러운지 본다.','문장에는 움직임만 적는다. 무엇이 움직이고, 무엇이 그대로인지 나누어 쓴다.','컷마다 네 장면을 뽑아 손가락, 얼굴, 벽의 모양을 확인한다.','소리는 빼고 이어 붙인 뒤, 음악과 효과음을 한 번에 입힌다.'])
         +prompt('She walks calmly from right to left, the lantern swinging softly. The LED wall, ceiling and room keep their exact shape and size. No text, no logo.','움직임을 적는 문장'))
    page(h2('41-10','한 학기에 넣는 법')+'<p>이 영상은 15주 계획을 바꾸지 않고 두 자리에 넣어 쓸 수 있습니다. 7주차에는 대본 하나를 반 전체가 나누어 찍고, 학기말에는 여섯 명이 자기 주제로 한 번 더 만듭니다.</p>'
         +cards(3,[('fl_cls','7주차 공동 제작','연기, 촬영, 분장, 소품, 연출을 나눠 맡아 한 편'),('fl_17','8주차 시사회','다른 역할이 본 의견을 듣고 고칠 점을 적는다'),('fl_04','학기말 팀 작품','여섯 명이 자기 주제로. 기말고사는 상영회')],36)
         +table(['준비','목록'],[['카메라','미러리스 한두 대, 짐벌, 삼각대'],['소리와 빛','붐 마이크, 녹음기, LED 조명 두 개, 반사판'],['벽 화면','보관실, 설산, 노을. 같은 벽에 화면만 바꾼다'],['소품','종이 편지, 빨간 실, 집게, 종이눈, 여우 탈, 작은 사다리'],['사람','한 팀 여섯 명, 배우 포함. 상영회는 한 반, 단체 사진은 세 반']],['20%','80%'])
         +warn('사다리는 한 명이 꼭 잡습니다. 종이눈은 미끄러우니 컷마다 치웁니다. 컬러 렌즈는 본인 것만 쓰고 나눠 끼지 않습니다. 얼굴이 나오는 사람에게는 출연 동의를 먼저 받습니다.')
         +h2('','실습 과제')+steps(['우리 학교 스튜디오의 기준 그림을 한 장 만든다. 벽의 폭과 높이를 재서 적는다.','스무 컷 가운데 우리 장비로 어려운 컷을 셋 찾아 바꾼다. 이야기는 바꾸지 않는다.','한 컷을 AI로 움직여 보고, 같은 컷을 직접 찍어 나란히 놓고 견준다.']))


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
