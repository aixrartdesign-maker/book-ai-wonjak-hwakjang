# 양식과 GitHub 안내
from lib import *
F = 'border:.25mm solid #8b8b90;border-radius:.6mm'


def ln(n, h=6.4): return ''.join(f'<i style="display:block;height:{h}mm;border-bottom:.15mm solid #d4d4d7"></i>' for _ in range(n))


def lab(t): return f'<span style="font-size:7.4pt;font-weight:700;color:var(--sub);display:block">{t}</span>'


def story_form():
    row = lambda i: (f'<div style="display:grid;grid-template-columns:78mm 1fr;gap:7mm;margin-bottom:7mm"><div style="{F};height:44mm;padding:1.5mm 2mm;font-size:7.6pt;color:var(--mute)">C#{i:02d}</div>'
                     f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:0 5mm;align-content:space-between">'
                     + ''.join(f'<div>{lab(t)}{ln(2, 7)}</div>' for t in ('샷 · 렌즈 · 길이', '카메라 움직임', '인물 · 동작', '소리 · 대사')) + '</div></div>')
    page(h2('', '실습 양식 — 스토리보드(16:9)') + '<p class="note" style="margin-bottom:5mm">그림 칸은 16:9입니다. 막대 인물로 그려도 됩니다. 크기, 시선, 빛의 방향만 보이면 충분합니다.</p>' + ''.join(row(i) for i in range(1, 5)))


def webtoon_form():
    st = lambda hs, x: ('<div>' + ''.join(f'<div style="{F};height:{h}mm;margin:0 {r}mm {g}mm {l}mm"></div>' for h, l, r, g in hs) + lab(x) + ln(4, 6.6) + '</div>')
    page(h2('', '실습 양식 — 웹툰 세로 콘티') + '<p class="note" style="margin-bottom:5mm">위에서 아래로 읽습니다. 칸 너비와 칸 사이 간격을 일부러 다르게 두었습니다. 간격이 넓을수록 시간이 길게 느껴집니다.</p>'
         + '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:9mm">'
         + st([(34, 0, 0, 5), (26, 0, 14, 12), (26, 14, 0, 5), (52, 0, 0, 6)], '대사 · 효과음') + st([(66, 0, 0, 14), (22, 10, 10, 6), (46, 0, 0, 6)], '대사 · 효과음') + st([(24, 0, 0, 4), (24, 0, 0, 4), (24, 0, 0, 22), (56, 0, 0, 6)], '엔딩 컷 · 다음 화') + '</div>')


def decision_form():
    page(h2('', '실습 양식 — 결정 기록') + '<p class="note">AI가 만든 것보다 사람이 고른 것을 적습니다. 발표와 출품 때 창작 기여를 설명하는 자료가 됩니다.</p>'
         + table(['날짜', '문제라고 느낀 것', '넣은 지시문', '바뀐 것', '고른 기준'], [[''] * 5 for _ in range(7)], ['12%', '24%', '26%', '20%', '18%']).replace('<table>', '<table class="form tall">')
         + h2('', '한 화 회차 구성표')
         + table(['컷', '샷 · 구도', '장면', '대사 · 효과음', '제작'], [[str(i), '', '', '', ''] for i in range(1, 8)], ['8%', '20%', '30%', '28%', '14%']).replace('<table>', '<table class="form">'))


# ── GitHub ──
def win(title, body, h=None):
    return (f'<div style="border:.2mm solid #c4c4c9;border-radius:1.6mm;overflow:hidden;font-size:8pt;line-height:1.5;background:#fff">'
            f'<div style="background:#ededef;padding:1.6mm 3mm;color:#6a6a70;font-size:7.2pt">{title}</div><div style="padding:4mm 4.5mm{f";height:{h}mm" if h else ""}">{body}</div></div>')


def fld(l, v, hot=False):
    return f'<div style="margin-bottom:2.4mm"><span style="font-size:7pt;color:var(--sub);font-weight:700">{l}</span><div style="border:{".5mm solid var(--red)" if hot else ".2mm solid #c4c4c9"};border-radius:1mm;padding:1mm 2.4mm;margin-top:.6mm">{v}</div></div>'


def btn(t, hot=True): return f'<span style="display:inline-block;background:{"var(--red)" if hot else "#ededef"};color:{"#fff" if hot else "#333"};border-radius:1mm;padding:1mm 3.4mm;font-weight:700;font-size:7.6pt">{t}</span>'


def shot(n): return f'<img src="{IMG}{n}.jpg" style="width:100%;display:block;border:.2mm solid #d1d9e0;border-radius:1.4mm">'


def two(n, t, d, w):
    return (f'<div style="display:grid;grid-template-columns:54mm 1fr;gap:7mm;align-items:center;margin:0 0 9mm"><div><div style="font-size:20pt;font-weight:800;color:var(--red);line-height:1">{n}</div>'
            f'<b style="font-size:11.6pt;display:block;margin:2mm 0 1.6mm">{t}</b><span style="font-size:9.2pt;line-height:1.65;color:var(--sub);display:block">{d}</span></div>{w}</div>')


def github_guide(ch):
    K, R, G = '#1f1f21', '#b3313a', '#8b8b90'
    t = lambda x, y, s, z=11, c=K, w=400, a='middle': f'<text x="{x}" y="{y}" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="{w}">{s}</text>'
    ar = lambda x1, x2: f'<path d="M{x1} 62H{x2}M{x2-8} 54l9 8-9 8" fill="none" stroke="{K}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
    svg = ('<svg viewBox="0 0 645 138" xmlns="http://www.w3.org/2000/svg">'
           + '<path d="M22 28h96v64H22zM8 100h124" fill="none" stroke="#1f1f21" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>' + t(70, 65, '내 파일', 12, K, 700) + t(70, 124, '내 컴퓨터', 11.5, K, 700)
           + ar(150, 212) + t(181, 46, '올리기', 10.5, G)
           + f'<path d="M238 24h56l10 12h66v64H238z" fill="#fbf3f3" stroke="{R}" stroke-width="2.4" stroke-linejoin="round"/>' + t(304, 74, 'book-내책', 12.5, R, 800) + t(304, 124, '저장소(Repository)', 11.5, K, 700)
           + ar(390, 452) + t(421, 46, 'Pages 켜기', 10.5, G)
           + '<rect x="478" y="20" width="142" height="80" rx="5" fill="none" stroke="#1f1f21" stroke-width="2.4"/><path d="M478 38H620" stroke="#1f1f21" stroke-width="1.6"/><circle cx="488" cy="29" r="2.4"/><circle cx="497" cy="29" r="2.4"/>' + t(549, 74, '누구나 보는 웹사이트', 11.5, K, 700) + t(549, 124, '내아이디.github.io/book-내책', 10.5, K, 700) + '</svg>')
    page(ch + h2('19-1', 'GitHub가 무엇인가') +
         '<p>GitHub는 <b>파일을 올려 두는 인터넷 작업실</b>입니다. 폴더 하나를 <b>저장소</b>라 부르고, 고칠 때마다 언제 무엇을 바꿨는지 기록이 남습니다. 원래는 프로그래머가 코드를 함께 고치려고 만든 곳이지만, 책 원고·그림·웹툰을 두기에도 좋습니다. 여기에 <b>Pages</b>를 켜면 그 폴더가 그대로 웹사이트가 됩니다.</p>'
         + dia(svg, '내 컴퓨터의 파일이 저장소를 거쳐 웹사이트가 되는 길', '그림 19-1')
         + table(['낱말', '쉬운 뜻'], [['저장소(Repository)', '작품 하나를 담는 폴더. 책마다 하나씩 만들고 이름 앞에 book-을 붙인다'], ['커밋(Commit)', '"여기까지 저장" 도장. 한 줄 메모를 함께 남긴다'], ['README', '저장소 첫 화면에 보이는 소개글'], ['Pages', '저장소를 웹사이트로 바꿔 주는 스위치']], ['28%', '72%'])
         + '<div class="cols">' + qr('qr_novel', 'https://aixrartdesign-maker.github.io/book-bunbyeol-ui-sidae/', '완성된 웹사이트 보기') + qr('qr_nrepo', 'https://github.com/aixrartdesign-maker/book-bunbyeol-ui-sidae', '그 저장소 보기') + '</div>')
    page(h2('19-2', '직접 올려 보기') + '<p class="note" style="margin-bottom:6mm">github.com에서 무료 계정을 만든 뒤 시작합니다. 버튼 이름과 색은 실제 화면을 따랐고, 누를 곳에 빨간 테두리를 둘렀습니다.</p>'
         + two(1, '저장소 만들기', '오른쪽 위 <b>+</b> 를 눌러 <b>New repository</b>를 고릅니다. 이름은 영어 소문자와 하이픈만 씁니다. 웹사이트로 공개하려면 <b>Public</b>을 고릅니다.', shot('gh2_new'))
         + two(2, '파일 올리기', '<b>Add file → Upload files</b>를 누르고 폴더째 끌어다 놓습니다. 첫 화면 파일 이름은 반드시 <b>index.html</b>이어야 합니다.', shot('gh2_up'))
         + two(3, '저장 도장 찍기', '아래로 내려 <b>Commit changes</b>를 누릅니다. 메모 칸에는 "1화 올림"처럼 나중에 알아볼 말을 적습니다.', shot('gh2_commit')))
    page(two(4, '웹사이트 켜기', '저장소의 <b>Settings → Pages</b>로 갑니다. Branch를 <b>main</b>, 폴더를 <b>/ (root)</b>로 고르고 <b>Save</b>를 누릅니다.', shot('gh2_pages'))
         + two(5, '주소 확인하기', '1–2분 뒤 같은 화면 위쪽에 주소가 나타납니다. 휴대폰으로도 열어 보고, 이 주소를 QR 코드로 만들면 포스터나 책에 넣을 수 있습니다.', shot('gh2_live'))
         + h2('19-3', '자주 막히는 곳') +
         table(['증상', '까닭과 해결'], [['404 화면이 나온다', '첫 파일 이름이 index.html인지, Pages가 켜졌는지 확인하고 2분 기다린다'], ['그림이 안 보인다', '파일 이름의 대소문자가 다르다. 이름은 모두 영어 소문자로 통일한다'], ['고쳤는데 옛 화면이다', '브라우저가 옛 화면을 기억한다. 새로고침(Ctrl+F5) 한다'], ['올라가지 않는다', '웹에서는 파일 하나가 25MB까지다. 큰 PDF는 GitHub Desktop 프로그램으로 올린다(100MB까지)'], ['지우고 싶다', '파일을 열고 휴지통 아이콘을 누른 뒤 커밋한다. 옛 기록에는 남으므로 개인 정보는 처음부터 올리지 않는다']], ['26%', '74%'])
         + tip('직접 하기 어렵다면 Claude에게 "이 폴더를 GitHub에 올리고 웹사이트로 공개해 줘"라고 말해도 됩니다. 로그인만 본인이 하면 나머지는 맡길 수 있습니다. 다음 쪽부터가 그 기록입니다.'))


# ── 견본(이 작품으로 채운 콘티) ──
def _row(n, img, a, b, c, d, h=44):
    c4 = lambda t, v, r=0: f'<div>{lab(t)}<div class="hw{" r" if r else ""}" style="margin-top:.6mm;transform:rotate(-.6deg);transform-origin:left">{v}</div></div>'
    return (f'<div style="display:grid;grid-template-columns:78mm 1fr;gap:7mm;margin-bottom:7mm;align-items:start"><div><img src="{IMG}{img}.jpg" style="width:100%;height:{h}mm;object-fit:contain;display:block"></div>'
            f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:2.4mm 5mm;height:{h}mm;align-content:space-between">' + c4('샷 · 렌즈 · 길이', f'C#{n:02d} ' + a) + c4('카메라 움직임', b, 1) + c4('인물 · 동작', c) + c4('소리 · 대사', d) + '</div></div>')


def story_sample():
    page(h2('', '견본 — 『분별의 시대』 스토리보드(16:9)') + '<p class="note" style="margin-bottom:5mm">감독이 태블릿에 급히 그린 콘티입니다. 잘 그린 그림보다 <b>크기, 시선, 빛, 카메라의 길</b>이 먼저입니다. 빨간 화살표는 카메라가 움직이는 방향입니다.</p>'
         + _row(1, 'sk_1', '와이드 24mm / 7초', '왼쪽 선반을 스치며 천천히 전진', '아무도 없다. 삽의 등불만 켜져 있음', '환풍기 웅— 멀리 물방울')
         + _row(2, 'sk_2', '풀샷 28mm / 5초, 로우', '바닥에서 위로, 소금을 따라 뒤로', '상자를 안고 걸어온다. 발소리가 먼저', 'N. "그해 겨울, 사람들은 잘 놀라지 않았다."')
         + _row(3, 'sk_3', '어깨너머 50mm / 6초', '고정. 숫자가 바뀔 때만 숨 쉬듯', '화면을 본다. 고개는 움직이지 않기', '데겔 "남은 시간, 71시간 59분."')
         + _row(4, 'sk_4', '익스트림 CU 100mm / 3초', '아주 조금 다가가기(10cm)', '눈동자 위로 숫자가 비친다', '소리 전부 끊기. 무음!'))


def angle_page():
    A = [('sk_1', '아이레벨 · 와이드', '사람 눈높이. 공간이 먼저 말하게 한다', '첫 컷은 장소 소개!'), ('sk_2', '로우 앵글 · 풀샷', '아래에서 올려다본다. 작은 사람도 커 보인다', '소금이 결심한 뒤에만'),
         ('sk_3', '어깨너머(OTS)', '누가 무엇을 보는지 한 화면에', '180도 선 넘지 말 것'), ('sk_4', '익스트림 클로즈업', '생각을 보여 준다. 한 편에 두세 번만', '왼쪽 눈은 갈색'),
         ('sk_5', '하이 앵글(부감)', '위에서 내려다본다. 혼자라는 느낌', '편지는 원으로 깔기'), ('sk_6', '투샷 · 바스트', '두 인물의 거리가 관계다', '손이 먼저, 눈은 나중')]
    page(h2('', '카메라 각도와 샷 크기 읽기') + '<p>이번에는 각도와 크기로 읽습니다. 손글씨는 감독의 메모입니다.</p>'
         + '<div style="display:grid;grid-template-columns:1fr 1fr;gap:6mm 8mm">' + ''.join(f'<div><img src="{IMG}{i}.jpg" style="width:100%;height:48.5mm;object-fit:contain;display:block"><b style="font-size:10pt;display:block;margin-top:1.4mm">{t}</b><span class="note">{d}</span>{hw("→ " + m, "", -1)}</div>' for i, t, d, m in A) + '</div>')


def webtoon_sample():
    B = lambda x, y, t, w=15: f'<span class="hw" style="position:absolute;left:{x}%;top:{y}%;width:{w}%;transform:translate(-50%,-50%);text-align:center;font-size:10pt;line-height:1.05;color:#1f1f21">{t}</span>'
    N = [('1', '너비 꽉 채움', '비 오는 도시. 말풍선 하나로 시작. 세로 400px', 'N. 대신 소금의 혼잣말'), ('2', '오른쪽 작은 칸', '봉투가 손에 들어온다. 시선이 오른쪽으로', '빨간 실이 다음 칸으로 이어짐!'),
         ('3', '세로로 가장 긴 칸', '이 화의 "와" 하는 장면. 소금은 아주 작게', '편지 떨어지는 속도 = 스크롤 속도'), ('4', '왼쪽으로 튀어나온 칸', '눈 클로즈업을 큰 칸 위에 겹친다', '숨 멈춤. 효과음 없음'), ('5', '엔딩 컷', '벽에 비친 여우 그림자. 다음 화를 누르게', '"답장은 필요 없습니다."')]
    page(h2('', '견본 — 웹툰 세로 콘티') + '<p class="note" style="margin-bottom:4mm">한 화의 앞부분입니다. 칸 너비를 모두 다르게 했습니다. 오른쪽 손글씨는 그 칸을 그렇게 그린 까닭입니다.</p>'
         + '<div style="display:grid;grid-template-columns:104mm 1fr;gap:8mm"><div style="position:relative;align-self:start"><img src="' + IMG + 'sk_v.jpg" style="width:100%;display:block">' + B(35.5, 5.5, '사흘째<br>비가 온다') + B(49.6, 36.8, '…누구지?', 12) + B(76.5, 87, '답장은<br>필요 없습니다', 16) + '</div><div>'
         + ''.join(f'<div style="margin-bottom:7mm"><b style="color:var(--red);font-size:11pt">{n}</b> <b>{t}</b><div class="note" style="margin:.4mm 0 .8mm">{d}</div>{hw(m, "", -1.2, 13)}</div>' for n, t, d, m in N) + '</div></div>')


def ratio_sample():
    page(h2('', '견본 — 화면 비율이 바뀌면 콘티도 바뀐다') + '<p>같은 장면을 세 가지 화면으로 그렸습니다. 넓은 화면은 <b>거리</b>를, 긴 화면은 <b>높이</b>를, 360도는 <b>둘러싸인 느낌</b>을 말합니다.</p>'
         + '<b>21:9 가로</b> <span class="note">영화관, 대형 LED. 인물을 한쪽 끝에 두고 빈 곳을 남긴다</span><img src="' + IMG + 'sk_219.jpg" style="width:100%;display:block;margin:1.6mm 0 .6mm">' + hw('소금과 데겔 사이의 빈 바닥 = 망설임. 트래킹 8초, 대사 없음', '', -.5)
         + '<div style="display:grid;grid-template-columns:54mm 1fr;gap:9mm;margin-top:4mm"><div><b>9:16 세로</b> <span class="note">숏폼</span><img src="' + IMG + 'sk_921.jpg" style="width:100%;display:block;margin:1.6mm 0 .6mm">' + hw('위에서 아래로 틸트. 봉투를 따라 내려가면 소금', '', -.8, 12.5) + '</div><div><b>360도</b> <span class="note">VR 헤드셋, 돔</span><img src="' + IMG + 'sk_360.jpg" style="width:100%;display:block;margin:1.6mm 0 .6mm">' + hw('가운데 = 정면(데겔 책상). 왼쪽 문 앞에 삽, 오른쪽에 소금', '', -.6, 13)
         + '<ul style="margin-top:3.4mm"><li>둥근 공간을 납작하게 펼친 그림입니다. 양 끝이 등 뒤에서 만납니다.</li><li>컷으로 시선을 끌 수 없습니다. <b>소리와 빛</b>으로 돌아보게 합니다.</li><li>카메라를 움직이면 어지럽습니다. 한자리에 두고 사람이 움직입니다.</li><li>정면에서 좌우 60도 안에 중요한 일을 둡니다.</li></ul></div></div>')


def ratio_form():
    bx = lambda w, h, t: f'<div style="{F};width:{w}mm;height:{h}mm;padding:1.4mm 2mm;font-size:7.6pt;color:var(--mute)">{t}</div>'
    page(h2('', '실습 양식 — 21:9 · 9:16 · 360도') + '<p class="note" style="margin-bottom:4mm">한 장면을 골라 세 화면에 모두 그려 보십시오. 무엇을 버렸는지 아래에 적습니다.</p>'
         + bx(160, 68.5, '21:9') + '<div style="height:3mm"></div>' + ln(1, 7)
         + '<div style="display:flex;gap:8mm;margin-top:7mm">' + bx(47, 83.5, '9:16') + '<div>' + bx(105, 52.5, '360도(2:1). 가운데가 정면, 양 끝이 등 뒤') + '<div style="height:4mm"></div>' + lab('어디를 보게 할까 · 소리와 빛') + ln(3, 7.6) + '</div></div><div style="margin-top:6mm">' + lab('비율마다 버린 것과 얻은 것') + ln(3, 7.6) + '</div>')


def ratio_sets():
    bx = lambda w, h, t: f'<div style="{F};width:{w}mm;height:{h}mm;padding:1.4mm 2mm;font-size:7.6pt;color:var(--mute);flex:none">{t}</div>'
    row = lambda i, w, h, t, n: f'<div style="display:flex;gap:6mm;margin-bottom:4.5mm">{bx(w, h, t)}<div style="flex:1">{lab(f"컷 {i}  ·  길이")}{ln(n, 7.6)}</div></div>'
    nt = lambda t: f'<p class="note" style="margin-bottom:4mm">{t}</p>'
    page(h2('', '실습 양식 — 21:9 가로') + nt('이어지는 네 컷을 그립니다. 인물을 한쪽 끝에 두고, 남은 자리에 무엇이 있는지 옆에 적습니다.') + ''.join(row(i, 112, 48, '21:9', 5) for i in range(1, 5)))
    page(h2('', '실습 양식 — 9:16 세로') + nt('휴대폰으로 볼 여섯 컷입니다. 위에서 아래로 시선이 내려가게 그립니다.')
         + '<div style="display:grid;grid-template-columns:repeat(3,47mm);justify-content:space-between;row-gap:5mm">' + ''.join(f'<div>{bx(47, 83.5, "9:16")}<div style="height:1.6mm"></div>{lab(f"컷 {i}")}{ln(1, 5.5)}</div>' for i in range(1, 7)) + '</div>')
    page(h2('', '실습 양식 — 360도') + nt('가운데가 정면, 양 끝이 등 뒤입니다. 소리와 빛으로 어디를 보게 할지 옆에 적습니다.') + ''.join(row(i, 120, 60, '<span style="display:flex;justify-content:space-between"><i style="font-style:normal">뒤</i><i style="font-style:normal">왼쪽</i><i style="font-style:normal">정면</i><i style="font-style:normal">오른쪽</i><i style="font-style:normal">뒤</i></span>', 6) for i in range(1, 4)))


def decision_sample():
    H = lambda t: t.replace('<table>', '<table class="hand">')
    page(h2('', '견본 — 결정 기록과 회차 구성표') + '<p class="note">이 작품을 만들며 나온 말과 고친 결과를 양식에 옮겨 적은 예입니다. "예쁘게"처럼 넓은 말 대신 <b>무엇이, 왜, 어떻게</b>를 적습니다.</p>'
         + H(table(['순서', '문제라고 느낀 것', '넣은 지시문', '바뀐 것', '고른 기준'], [
             ['1', '인물과 표현이 너무 따뜻하고 약하다', 'strong serious gaze, no smiling', '눈매가 날카로워지고 회색이 차가워짐', '주제와 맞는 얼굴인가'],
             ['2', '사람들이 모두 똑같아 보인다', '승객 여섯 명의 나이, 옷, 자세를 따로 적음', '한 사람씩 다른 하루가 보임', '군중도 인물이다'],
             ['3', '누런 빛이 많아졌다', '색 규칙 필터: 회색 + 빨강 + 호박색', '데겔 화면만 따뜻함', '색은 뜻이 있을 때만'],
             ['4', '보석이 눈에 붙은 연출이 어색하다', '삭제. 짝눈만으로', '얼굴이 비워지고 눈이 살아남', '덜어 낼 수 있으면 던다']], ['10%', '25%', '26%', '22%', '17%']))
         + h2('', '한 화 회차 구성표 — 1화 「회색열」')
         + H(table(['컷', '샷 · 구도', '장면', '대사 · 효과음', '제작'], [
             ['1', '검은 여백', '빨간 방울 하나', '모든 실은 한 점을 지난다', '글자만'], ['2', '와이드', '회색 도시', '—', '새로'], ['3', '풀샷, 옆', '지하철. 모두 같은 화면을 봄', '내레이션 한 줄', '새로 ×2'],
             ['4', '클로즈업', '엘리베이터 표시판 B3', '띵', '새로'], ['5', '전신 → 눈', '소금 등장', '이름 상자', '기준 컷'], ['6', '투샷', '소금과 삽', '…', '새로'], ['7', '세로로 길게', '서류 산사태', '이게 다 한 사람 거라고?', '새로'], ['8', '화면 클로즈업', '데겔 → 여우', '갱신하시겠습니까', '편집']], ['7%', '18%', '30%', '30%', '15%']))
         + tip('구성표의 <b>제작</b> 칸이 비용입니다. "새로"가 많으면 컷을 줄이고, 앞에서 쓴 컷을 잘라 다시 쓸 수 있는지 봅니다.'))


def all_forms():
    story_sample(); story_form(); angle_page(); webtoon_sample(); webtoon_form(); ratio_sample(); ratio_form(); ratio_sets(); decision_sample(); decision_form()


def planner_guide():
    H = lambda t: t.replace('<table>', '<table class="hand">')
    page(h2('', '계획표를 채우는 방법') + '<p>빈칸을 위에서부터 채우지 않아도 됩니다. <b>하지 않을 것 → 색 → 인물 → 결과물</b> 순서가 가장 빠릅니다. 버릴 것이 정해지면 나머지는 저절로 좁아집니다.</p>'
         + table(['칸', '이렇게 적는다', '이렇게 적으면 막힌다'], [
             ['한 줄 줄거리', '누가 + 무엇 때문에 + 언제까지 + 무엇을 해야 한다', '"진실을 찾는 이야기". 누가 하는지 없다'],
             ['주인공', '멀리서도 알아볼 외형 두세 가지와 손에 든 물건 하나', '성격만 적는다. 그림으로 옮길 수 없다'],
             ['세계의 기본색', '색 이름과 비율. 회색 70, 먹색 20', '"어두운 느낌"'],
             ['의미 있는 색', '색마다 뜻 하나. 화면의 10% 안에서', '예뻐서 고른 색 다섯 가지'],
             ['하지 않을 것', '장면, 낱말, 표정까지 구체적으로 다섯 가지', '비워 둔다. 나중에 가장 많이 다시 그린다'],
             ['크레딧 예산', '그림 한 장 값 × 컷 수 × 3번. 영상은 시작 조건을 문장으로', '총액만 적는다'],
             ['저장소 이름', '영어 소문자와 하이픈. book-로 시작', '한글, 띄어쓰기']], ['18%', '45%', '37%'])
         + h2('', '견본 — 『분별의 시대』로 채운 계획표')
         + H(table(['항목', '내 원작'], [['한 줄 줄거리', '기록보관인 소금이 72시간 안에 여우의 편지에서 진짜를 가려낸다'], ['주인공', '흰 단발, 짝눈, 아이보리 코트 / 크리스털 목걸이'], ['세계의 기본색', '회색 62, 먹색 24'], ['의미 있는 색', '빨강 = 이어진 것, 호박색 = 기억'],
                                     ['하지 않을 것', '웃는 얼굴, 금빛 회상, 과한 보석'], ['예산 / 영상 조건', '컷 71 × 약 1크레딧. 영상은 내가 "만들라"고 말한 뒤에만'], ['저장소', 'book-bunbyeol-ui-sidae']], ['24%', '76%']))
         + point('막히면 거꾸로 물어보십시오. "이 작품을 <b>한 색</b>으로 말하면?", "독자가 딱 <b>한 장면</b>만 기억한다면?", "이걸 빼면 <b>다른 작품</b>이 되는가?" 세 질문에 답하면 표의 절반이 찹니다.'))
