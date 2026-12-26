# 전공책 조판 라이브러리 — 210×297mm(A4), 쪽을 직접 짜는 방식(넘침은 렌더 후 검사)
import html as _h

BOOK = '나의 IP, OSMU 실습'
IMG = 'img/'
PAGES = []          # (kind, head_left, head_right, body_html, extra_cls)
TOC = []            # (level, no, title, page)
state = {'part': '', 'chap': '', 'chno': 0}
import re as _re

CSS = r"""
@page { size:210mm 297mm; margin:0; }
* { box-sizing:border-box; }
:root { --ink:#1f1f21; --sub:#58585c; --mute:#8b8b90; --soft:#f4f4f5; --soft2:#e9e9eb; --red:#b3313a; --dark:#1b1b1d; }
@font-face { font-family:'Pen'; src:url('fonts/nanum-pen-script-korean-400-normal.woff2'); }
@font-face { font-family:'PenL'; src:url('fonts/nanum-pen-script-latin-400-normal.woff2'); }
html, body { margin:0; padding:0; }
body { font-family:"Noto Sans CJK KR",sans-serif; font-size:10pt; line-height:1.7; color:var(--ink); word-break:keep-all; letter-spacing:-0.005em; }
.pg { width:210mm; height:297mm; position:relative; overflow:hidden; break-after:page; background:#fff; }
.pg-body { position:absolute; left:25mm; top:31mm; width:160mm; height:236mm; overflow:hidden; }
.pg-head { position:absolute; left:25mm; right:25mm; top:16mm; display:flex; justify-content:space-between; font-size:6.8pt; color:#9b9ba0; letter-spacing:.06em; }
.pg-head .hl { font-weight:700; color:var(--red); letter-spacing:.14em; }
.pg-foot { position:absolute; left:0; right:0; bottom:15mm; text-align:center; font-size:7.2pt; color:var(--mute); letter-spacing:.08em; font-variant-numeric:tabular-nums; }
.pg.even .pg-foot { text-align:left; padding-left:25mm; } .pg.odd .pg-foot { text-align:right; padding-right:25mm; }
.serif { font-family:"Noto Serif CJK KR",serif; }
b, strong { font-weight:700; }
p { margin:0 0 2.1mm; }
.ch-no { font-size:8pt; letter-spacing:.3em; color:var(--red); font-weight:800; margin:0 0 2mm; }
h1.ch { font-family:"Noto Serif CJK KR",serif; font-size:25pt; line-height:1.3; letter-spacing:-0.03em; margin:0 0 3.5mm; font-weight:700; }
.lead { color:var(--sub); font-size:10.8pt; line-height:1.72; margin:0 0 8mm; }
h2 { font-size:13.4pt; line-height:1.38; letter-spacing:-0.015em; margin:7.5mm 0 2.4mm; }
h2 .n { color:var(--red); margin-right:2mm; font-variant-numeric:tabular-nums; }
h3 { font-size:11pt; margin:4.6mm 0 1.4mm; color:#29292c; }
.pg-body > :first-child { margin-top:0 !important; }
ul, ol { margin:0 0 2.8mm; padding-left:4.8mm; } li { margin-bottom:.9mm; line-height:1.58; } li::marker { color:var(--mute); }
.step { display:flex; gap:3mm; margin:1.6mm 0; }
.step .n { flex:0 0 5.6mm; height:5.6mm; border-radius:50%; background:var(--red); color:#fff; font-weight:800; font-size:7.8pt; display:flex; align-items:center; justify-content:center; margin-top:.5mm; }
.step .b { flex:1; line-height:1.6; }
.box { border-radius:1.2mm; padding:3.6mm 5mm; margin:3.4mm 0 4.4mm; font-size:9.4pt; line-height:1.62; }
.box .lbl { display:flex; align-items:center; gap:1.8mm; font-size:7.8pt; letter-spacing:.08em; font-weight:800; margin-bottom:1.2mm; color:var(--ink); }
.box .lbl svg { width:4.2mm; height:4.2mm; flex:none; }
.box { background:var(--soft); }
.point .lbl { color:var(--red); }
.dec { background:#222224; color:#e8e8ea; } .dec .lbl { color:#fff; } .dec b { color:#fff; }
.prompt { background:#f4f4f5; border-radius:1.2mm; padding:3.2mm 4.2mm; margin:2.6mm 0 4mm; font-family:"Noto Sans Mono CJK KR",monospace; font-size:8.2pt; line-height:1.62; color:#333336; white-space:pre-wrap; overflow-wrap:anywhere; word-break:normal; }
.prompt .lbl { display:block; font-family:"Noto Sans CJK KR",sans-serif; font-size:7.2pt; letter-spacing:.2em; color:var(--mute); font-weight:800; margin-bottom:1.2mm; }
.code { background:#222224; color:#e6e6e8; border-radius:1.2mm; padding:3.4mm 4.2mm; margin:2.6mm 0 4mm; font-family:"Noto Sans Mono CJK KR",monospace; font-size:8pt; line-height:1.58; white-space:pre; overflow:hidden; }
.code .c { color:#98989e; } .code .k { color:#fff; font-weight:700; } .code .s { color:#c9c9cd; }
table { width:100%; border-collapse:collapse; margin:3mm 0 4.4mm; font-size:9pt; line-height:1.48; }
th { text-align:left; font-size:7.6pt; letter-spacing:.08em; color:var(--red); font-weight:800; padding:1mm 2mm 1.4mm; border-bottom:.35mm solid #3a3a3d; }
td { padding:1.5mm 2mm; vertical-align:top; border-bottom:.15mm solid #d9d9dc; }
td:first-child { font-weight:700; } tr:last-child td { border-bottom:.35mm solid #3a3a3d; }
td.mono { font-family:"Noto Sans Mono CJK KR",monospace; font-size:7.6pt; }
figure { margin:3mm 0 4mm; }
figure img { display:block; width:100%; object-fit:cover; border-radius:1.2mm; }
figure.contain img, .grid.contain figure img { object-fit:contain; background:transparent; }
figcaption { font-size:8.2pt; color:var(--sub); line-height:1.5; margin-top:1.6mm; }
figcaption b { color:var(--red); margin-right:1.6mm; }
.grid { display:grid; gap:3mm; margin:3mm 0 4mm; }
.grid figure { margin:0; }
.g2 { grid-template-columns:1fr 1fr; } .g3 { grid-template-columns:1fr 1fr 1fr; } .g4 { grid-template-columns:1fr 1fr 1fr 1fr; }
.tag { font-weight:700; margin-right:1.2mm; color:#48484c; }
.tag.bad, .tag.good { background:none; color:#48484c; }
.tag::after { content:' ·'; font-weight:400; }
.grid.seq { column-gap:13mm; }
.grid.seq > figure { position:relative; }
.grid.seqp > figure:not(.b)::before { content:none !important; }
.grid.seq > figure:not(:last-child)::before { content:''; position:absolute; right:-10.8mm; top:calc(50% - 6mm); width:8.6mm; height:5.2mm; background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 24'%3E%3Cpath d='M2 12H33M24 3l10 9-10 9' fill='none' stroke='%231f1f21' stroke-width='3.6' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/contain no-repeat; }
.down { width:8.6mm; height:8.6mm; margin:0 auto 1.4mm; background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 24'%3E%3Cpath d='M2 12H33M24 3l10 9-10 9' fill='none' stroke='%231f1f21' stroke-width='3.6' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/contain no-repeat; transform:rotate(90deg); }
.cols { display:grid; grid-template-columns:1fr 1fr; gap:6mm; }
.kv { display:grid; grid-template-columns:22mm 1fr; gap:1.2mm 4mm; font-size:8.6pt; margin:2mm 0 4mm; }
.kv .k { color:var(--red); font-weight:800; font-size:7.6pt; letter-spacing:.06em; padding-top:.4mm; }
.mini { font-size:8pt; color:var(--sub); line-height:1.55; }
.big { font-family:"Noto Serif CJK KR",serif; font-size:15pt; line-height:1.55; letter-spacing:-0.02em; }
.red { color:var(--red); }
/* full-bleed and dark pages */
.pg.dark { background:var(--dark); color:#e8e8ea; }
.pg.dark .pg-head, .pg.dark .pg-foot { visibility:hidden; }
.pg.bleed .pg-body { left:0; top:0; width:210mm; height:297mm; }
/* part divider */
.part { position:absolute; left:22mm; right:22mm; bottom:40mm; }
.part .no { font-size:10pt; font-weight:800; letter-spacing:.3em; color:var(--red); margin-bottom:5mm; }
.part h1 { font-family:"Noto Serif CJK KR",serif; font-size:30pt; line-height:1.22; margin:0 0 6mm; letter-spacing:-0.03em; color:#f4f4f5; font-weight:700; }
.part p { font-size:9.8pt; line-height:1.8; color:#b9b9be; margin:0 0 9mm; max-width:120mm; }
.part ol { list-style:none; padding:0; margin:0; } .part li { display:flex; gap:5mm; font-size:9.6pt; color:#e8e8ea; margin:0 0 2.2mm; }
.part li span { color:#d5525b; font-weight:800; min-width:9mm; }
.part-img { position:absolute; left:0; right:0; top:0; height:150mm; }
.part-img img { width:100%; height:100%; object-fit:cover; opacity:.92; }

/* toc */
.toc .tp { display:flex; align-items:baseline; gap:4mm; margin:6.5mm 0 2mm; }
.tocw { margin:0 21mm; }
.toc .tp:first-child { margin-top:0; }
.toc .tpn { flex:0 0 16mm; font-size:7.4pt; font-weight:800; letter-spacing:.18em; color:var(--red); }
.toc .tpt { flex:1; font-size:10.8pt; font-weight:800; }
.toc .te { display:flex; align-items:baseline; gap:4mm; padding:.88mm 0; font-size:9.2pt; }
.toc .tn { flex:0 0 16mm; font-size:8pt; font-weight:700; color:var(--mute); }
.toc .tt { flex:1; } .toc .pn { flex:0 0 10mm; text-align:right; font-size:8.6pt; color:var(--sub); font-variant-numeric:tabular-nums; }
.pg.ff .pg-body { display:flex; flex-direction:column; }
.pg.ff .pg-body > * { flex:none; }
.pg.ff .pg-body > figure.grow { flex:1 1 0; min-height:0; display:flex; flex-direction:column; margin-bottom:0; }
.pg.ff figure.grow img { flex:1 1 0; min-height:0; height:auto; }
figure.grow.contain img { object-fit:contain; }
.grid > figure.grow { display:flex; flex-direction:column; min-height:0; }
.grid > figure.grow img { flex:1 1 0; min-height:0; height:auto; }
.memo-lines i { display:block; height:9mm; border-bottom:.15mm solid #d4d4d7; }
.bd { border:.15mm solid #c9c9cd; border-radius:0 !important; }
.spread { display:grid; grid-template-columns:1fr 1fr; gap:0; }
.spread img { width:100%; border:.15mm solid #c9c9cd; border-radius:0; } .spread img + img { border-left:0; } .spread.nl img { border:0; }
.spread.ln { border:.2mm solid #9d9da3; } .spread.ln img { height:100%; object-fit:cover; border:0; } .spread.ln img + img { border-left:.2mm solid #9d9da3; }
img[src*='/bk_'],img[src*='cover_v2'] { border:.25mm solid #b9b9be; box-sizing:border-box; border-radius:0 !important; }
img[src*='bk_sp_chars'] { border:0 !important; }
.bdr img { border:.25mm solid #b9b9be; border-radius:0; width:auto !important; max-width:100%; margin:0 auto; } .bdr figcaption { text-align:center; }
.hw { font-family:'PenL','Pen'; font-size:14pt; line-height:1.22; color:#56565a; letter-spacing:0; font-weight:400; }
.hw.r { color:#c0323c; }
.hwx .hw, .hwx table.hand td { color:transparent !important; }
table.hand td { font-family:'PenL','Pen'; font-size:14pt; line-height:1.2; color:#56565a; font-weight:400 !important; }
ul.chk { list-style:none; padding:0; } ul.chk li { display:flex; gap:3mm; align-items:flex-start; margin-bottom:2.2mm; } ul.chk li::before { content:''; flex:0 0 3.8mm; height:3.8mm; border:.3mm solid #58585c; border-radius:.5mm; margin-top:1.1mm; }
.chips { display:flex; height:9mm; border-radius:.8mm; overflow:hidden; margin:2mm 0 2mm; } .chips i { display:block; }
.note { font-size:8.6pt; color:var(--sub); line-height:1.6; }
.cards { display:grid; gap:4mm 4mm; margin:3mm 0 4mm; } .cards.c2 { grid-template-columns:1fr 1fr; } .cards.c3 { grid-template-columns:1fr 1fr 1fr; } .cards.c4 { grid-template-columns:repeat(4,1fr); }
.cd img { width:100%; display:block; object-fit:cover; border-radius:1.2mm; } .cd b.t { display:block; font-size:9.6pt; margin:1.8mm 0 .5mm; } .cd span { display:block; font-size:8.2pt; line-height:1.55; color:var(--sub); }
.cd .no { color:var(--red); font-weight:800; margin-right:1.4mm; }
.frame { border:.25mm solid #8b8b90; border-radius:.6mm; }
.dia svg { width:100%; display:block; } .dia.sm svg { width:84%; margin:0 auto; } .dia text { font-family:"Noto Sans CJK KR",sans-serif; }
.draft { display:inline-block; font-size:8pt; font-weight:800; letter-spacing:.08em; border:.25mm solid var(--ink); border-radius:1mm; padding:.3mm 2mm; margin-right:2mm; vertical-align:1mm; }
table.form td { height:9.6mm; } table.form.tall td { height:16mm; } table.form td, table.form th { border-right:.15mm solid #d9d9dc; } table.form td:last-child, table.form th:last-child { border-right:0; }
@media screen { body { background:#d6d3ce; } .pg { margin:6mm auto; box-shadow:0 1mm 4mm rgba(0,0,0,.18); } }
"""

esc = _h.escape


def page(body, cls='', head=True):
    if 'class="grow' in body: cls += ' ff'
    PAGES.append(dict(body=body, cls=cls, head=head, part=state['part'], chap=state['chap']))
    return len(PAGES)


def part(no, title, desc, chapters, img=None):
    state['part'] = f'PART {no}'; state['chap'] = ''
    # 간지는 홀수 쪽에서 시작
    if len(PAGES) % 2 == 1: page(MEMO, head=False)
    TOC.append((0, f'PART {no}', title, len(PAGES) + 1))
    li = '__PARTLI__'
    im = f'<div class="part-img"><img src="{IMG}{img}_pb.jpg"></div>' if img else ''
    page(f'{im}<div class="part"><div class="no">PART {no}</div><h1>{title}</h1><p>{desc}</p><ol>{li}</ol></div>', cls='dark bleed', head=False)


def chapter(no, title, lead):
    state['chno'] += 1; no = f"{state['chno']:02d}"
    state['chap'] = f'{no}  {title.split(" — ")[0]}'
    TOC.append((1, no, title, len(PAGES) + 1))
    return f'<div class="ch-no">CHAPTER {no}</div><h1 class="ch">{title}</h1><p class="lead">{lead}</p>'


def _fno(no):
    if no and _re.match(r'^그림 \d+-\d+$', no): return f"그림 {state['chno']}-{no.split('-')[1]}"
    return no


def fig(src, cap='', h=None, no=None, cls='', pos=None):
    no = _fno(no)
    if h: h = round(h * 1.06, 1)
    if h and 'contain' in cls:
        st = f' style="max-height:{h}mm;width:auto;max-width:100%;height:auto;display:block;margin:0 auto"'
    else:
        st = f' style="height:{h}mm' + (f';object-position:{pos}' if pos else '') + '"' if h else ''
    c = f'<figcaption>{f"<b>{no}</b>" if no else ""}{cap}</figcaption>' if cap else ''
    img = f'<img src="{IMG}{src}.jpg"{st}>'
    return f'<figure class="{cls}">{img}{c}</figure>'


def gfig(src, cap='', cls='', pos=None, no=None):
    no = _fno(no)
    st = f' style="object-position:{pos}"' if pos else ''
    c = f'<figcaption>{f"<b>{no}</b>" if no else ""}{cap}</figcaption>' if cap else ''
    return f'<figure class="grow {cls}"><img src="{IMG}{src}.jpg"{st}>{c}</figure>'


def grid(n, items, h=None, cls=''):
    return f'<div class="grid g{n} {cls}">' + ''.join(fig(*it, h=h) if isinstance(it, tuple) else fig(it, h=h) for it in items) + '</div>'


_I = {
 'tip': '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.6 10.8c.7.6 1.1 1.3 1.1 2.2h5c0-.9.4-1.6 1.1-2.2A6 6 0 0 0 12 3z"/>',
 'warn': '<path d="M12 4 2.8 20h18.4zM12 10v4.6M12 17.4v.1"/>',
 'point': '<path d="M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.2"/>',
 'dec': '<circle cx="12" cy="7.5" r="3.7"/><path d="M4.5 21c.6-4.6 3.6-7 7.500-7s6.900 2.400 7.500 7"/>',
 'task': '<path d="M4 20l1.200-4.600L16.200 4.400l3.400 3.400L8.600 18.800zM14 6.600l3.400 3.400"/>'}


def icon(k):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{_I[k]}</svg>'


def box(kind, label, text):
    k = 'task' if label == '과제 안내' else kind
    return f'<div class="box {kind}"><span class="lbl">{icon(k)}{label}</span>{text}</div>'


def spread(name, cap='', no=None, w=160, line=True):
    no = _fno(no)
    c = f'<figcaption>{f"<b>{no}</b>" if no else ""}{cap}</figcaption>' if cap else ''
    return f'<figure style="width:{w}mm;margin-left:auto;margin-right:auto"><div class="spread{" ln" if line=="ln" else "" if line else " nl"}"><img src="{IMG}{name}_L.jpg"><img src="{IMG}{name}_R.jpg"></div>{c}</figure>'


def cards(n, items, h, contain=False):
    """items: (img, title, desc)"""
    f = ';object-fit:contain' if contain else ''
    return f'<div class="cards c{n}">' + ''.join(f'<div class="cd"><img src="{IMG}{i}.jpg" style="height:{h}mm{f}"><b class="t">{t}</b><span>{d}</span></div>' for i, t, d in items) + '</div>'


def dia(svg, cap='', no=None, cls=''):
    no = _fno(no)
    c = f'<figcaption>{f"<b>{no}</b>" if no else ""}{cap}</figcaption>' if cap else ''
    return f'<figure class="dia {cls}">{svg}{c}</figure>'


def qr(name, url, label):
    return (f'<a href="{url}" style="display:flex;gap:5mm;align-items:center;color:inherit;text-decoration:none;background:var(--soft);border-radius:1.2mm;padding:4mm 5mm;margin:3mm 0">'
            f'<img src="{IMG}{name}.png" style="width:24mm;height:24mm"><span style="font-size:9pt;line-height:1.6"><b style="display:block;font-size:10pt">{label}</b>{url.replace("https://","")}</span></a>')


def chips(items):
    # (색, 비율, 이름, 쓰임) — 쓰는 양만큼 길이
    import colorsys
    def cmyk(h):
        r, g, b = [int(h[i:i+2], 16) / 255 for i in (1, 3, 5)]; k = 1 - max(r, g, b)
        return ' '.join(str(round(100 * v)) for v in (*[(1 - x - k) / (1 - k) if k < 1 else 0 for x in (r, g, b)], k))
    bar = '<div class="chips">' + ''.join(f'<i style="width:{w}%;background:{c}"></i>' for c, w, *_ in items) + '</div>'
    lg = '<div style="display:grid;grid-template-columns:repeat(%d,1fr);gap:4mm;margin:0 0 4mm">' % len(items) + ''.join(
        f'<div style="font-size:7.6pt;line-height:1.5;color:var(--sub)"><b style="font-size:9pt;color:var(--ink)">{t}</b> <b style="color:var(--red)">{w}%</b><br>{d}<br><span style="font-variant-numeric:tabular-nums">{c.upper()}<br>CMYK {cmyk(c)}</span></div>' for c, w, t, d in items) + '</div>'
    return bar + lg


def hw(t, cls='', rot=0, size=None):
    st = (f'transform:rotate({rot}deg);' if rot else '') + (f'font-size:{size}pt;' if size else '')
    return f'<div class="hw {cls}" style="{st}">{t}</div>'


def checks(items): return '<ul class="chk">' + ''.join(f'<li><span>{x}</span></li>' for x in items) + '</ul>'


MEMO = '<div style="font-size:8pt;font-weight:800;letter-spacing:.3em;color:var(--mute);padding-bottom:3mm">MEMO</div><div class="memo-lines">' + '<i></i>' * 24 + '</div>'


def tip(t, l='TIP'): return box('tip', l, t)
def warn(t, l='주의'): return box('warn', l, t)
def point(t, l='POINT'): return box('point', l, t)
def dec(t, l='사람이 정한 것'): return box('dec', l, t)
def prompt(t, l='PROMPT'): return f'<div class="prompt"><span class="lbl">{l}</span>{esc(t)}</div>'
def code(t): return f'<div class="code">{t}</div>'


def steps(items):
    return ''.join(f'<div class="step"><div class="n">{i}</div><div class="b">{t}</div></div>' for i, t in enumerate(items, 1))


def table(head, rows, widths=None):
    cg = ''.join(f'<col style="width:{w}">' for w in widths) if widths else ''
    th = ''.join(f'<th>{x}</th>' for x in head)
    tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<table><colgroup>{cg}</colgroup><tr>{th}</tr>{tr}</table>'


def h2(n, t):
    if _re.match(r'^\d+-\d+$', n): n = f"{state['chno']}-{n.split('-')[1]}"
    return f'<h2><span class="n">{n}</span>{t}</h2>' if n else f'<h2>{t}</h2>'


def _seq(body):
    import re
    grids = []
    def keep(m):
        g = m.group(0)
        inner = m.group(3)
        if 'tag bad' in inner and 'tag good' in inner:
            g = g.replace('class="grid ' + m.group(1), 'class="grid seq seqp ' + m.group(1), 1)
            g = re.sub(r'<figure class="([^"]*)">(?=(?:(?!</figure>).)*?tag bad)', r'<figure class="\1 b">', g, flags=re.S)
        elif 'tag bad' in inner or re.search(r'\d차|\d판|처음', inner):
            g = g.replace('class="grid ' + m.group(1), 'class="grid seq ' + m.group(1), 1)
        grids.append(g); return f'@@G{len(grids)-1}@@'
    body = re.sub(r'<div class="grid (g\d)([^"]*)"(?: style="[^"]*")?>(.*?)</div>', keep, body, flags=re.S)
    body = re.sub(r'(<figure[^>]*>(?:(?!</figure>).)*?tag bad(?:(?!</figure>).)*?</figure>)\s*(?=<figure[^>]*>(?:(?!</figure>).)*?tag good)', r'\1<div class="down"></div>', body, flags=re.S)
    return re.sub(r'@@G(\d+)@@', lambda m: grids[int(m.group(1))], body)


def render_html():
    out = []
    for i, p in enumerate(PAGES, 1):
        side = 'odd' if i % 2 else 'even'
        head = foot = ''
        if p['head'] and 'blank' not in p['cls']:
            head = f'<div class="pg-head"><span><span class="hl">{esc(BOOK)}</span></span><span>{esc(p["part"] + ("  ·  " + p["chap"] if p["chap"] else ""))}</span></div>'
            foot = f'<div class="pg-foot">{i}</div>'
        out.append(f'<section class="pg {side} {p["cls"]}">{head}<div class="pg-body">{_seq(p["body"])}</div>{p.get("over","")}{foot}</section>')
    return f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>{BOOK}</title><style>{CSS}</style></head><body>{"".join(out)}</body></html>'


def toc_html(start=0, end=None):
    rows = []
    for lv, no, t, pg in TOC[start:end]:
        if lv == 0: rows.append(f'<div class="tp"><span class="tpn">{no}</span><span class="tpt">{esc(t)}</span><span class="pn">{pg}</span></div>')
        else: rows.append(f'<div class="te"><span class="tn">{no}</span><span class="tt">{esc(t)}</span><span class="pn">{pg}</span></div>')
    return '<div class="toc">' + ''.join(rows) + '</div>'


def build(path_html, path_pdf):
    open(path_html, 'w', encoding='utf-8').write(render_html())
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
        pg = b.new_page(viewport={'width': 900, 'height': 1200})
        pg.goto('file://' + path_html, timeout=120000); pg.wait_for_load_state('networkidle')
        over = pg.evaluate("""() => [...document.querySelectorAll('.pg')].map((s,i)=>{const b=s.querySelector('.pg-body');
            return [i+1, Math.round((b.scrollHeight-b.clientHeight)/3.78), Math.round((b.clientHeight - [...b.children].reduce((m,c)=>Math.max(m,c.offsetTop+c.offsetHeight),0))/3.78)]})""")
        pg.pdf(path=path_pdf, width='210mm', height='297mm', print_background=True, prefer_css_page_size=True)
        b.close()
    return over


def h3(t): return f'<h3>{t}</h3>'
