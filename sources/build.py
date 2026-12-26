import re
import lib
from lib import *
import book1, book2, book3, book6
book1.front(); book1.part1(); book1.part2(); book2.part3(); book3.part4(); book3.part5(); import book7; book7.part6(); book3.appendix(); import book8; book8.places()
book6.references()
page('__INDEX__'); page('__INDEX2__')
while len(PAGES) % 8:
    page(MEMO, head=False)

FILL = {
 'AI 작품을 받는 영화제': ('vp_show','상영회. 관객 앞에서 비로소 작품이 끝납니다',''),
 '탐정 구조 10분': ('an_n5','실마리를 읽는 소금',''),
 '사람과 동물이 섞인 인물들도': ('pl_066','',''),
 '이 책의 용어': ('pl_010','',''),
 'CHAPTER 09': ('pl_022','',''),
 '사람이 정하고 AI가 만든다': ('nw_e304','규칙을 깬 장면 — 3화의 파스텔 반창고',''),
}
# 간지 장 목록
cur=None; lists={}
for lv,no,t,pg in TOC:
    if lv==0: cur=pg; lists[cur]=[]
    elif cur: lists[cur].append((no,t))
for pg,items in lists.items():
    li=''.join(f'<li><span>{n}</span>{esc(t)}</li>' for n,t in items)
    PAGES[pg-1]['body']=PAGES[pg-1]['body'].replace('__PARTLI__',li)
    if len(items)>7: PAGES[pg-1]['body']=PAGES[pg-1]['body'].replace('class="part-img"','class="part-img" style="height:118mm"')
# 차례 3쪽
chunks=[[]]; acc=0
for i,(lv,*_) in enumerate(TOC):
    w=2.3 if lv==0 else 1
    lim=27 if len(chunks)==1 else 33
    if acc+w>lim and len(chunks)<2: chunks.append([]); acc=0
    chunks[-1].append(i); acc+=w
title='<div class="ch-no">CONTENTS</div><h1 class="ch" style="margin-bottom:7mm">차례</h1>'
for k,p in enumerate(PAGES):
    for j in range(3):
        if p['body']==f'__TOC{j+1}__':
            idx=chunks[j] if j<len(chunks) else []
            p['body']='<div class="tocw">'+(title if j==0 else '')+(toc_html(idx[0],idx[-1]+1) if idx else '')+'</div>'
# 찾아보기
terms={}
for t in book6.INDEX_TERMS:
    ps=[]
    for i,p in enumerate(PAGES,1):
        if p['body'].startswith('__INDEX') or 'dark' in p['cls']: continue
        if t in re.sub('<[^>]+>',' ',p['body']): ps.append(i)
    terms[t]=ps
for p in PAGES:
    if p['body']=='__INDEX__': p['body']=book6.index_pages({k:v for k,v in terms.items() if k in sorted(terms,key=str.lower)[:len(terms)//2]})
    elif p['body']=='__INDEX2__': p['body']=book6.index_pages({k:v for k,v in terms.items() if k in sorted(terms,key=str.lower)[len(terms)//2:]}).replace('<div class="ch-no">INDEX</div><h1 class="ch">찾아보기</h1>','')
over0 = build('/home/claude/textbook/book.html','/tmp/_pre.pdf')
for no,o,left in over0:
    p=PAGES[no-1]
    if left>55 and 'ff' not in p['cls'] and 'dark' not in p['cls'] and 'class="toc"' not in p['body'] and 'INDEX' not in p['body']:
        plain=re.sub('<[^>]+>',' ',p['body'])
        for k,(im,cap,cl) in FILL.items():
            if k in plain[:160]:
                p['body']+=gfig(im,cap,cls=cl); p['cls']+=' ff'; break
# 손글씨: 글꼴 대신 펜으로 쓴 글씨 그림을 같은 자리에 얹는다(글자는 투명하게 남겨 검색이 된다)
import json as _j
_hw={}
for p_,n_,x_,y_,w_,t_ in _j.load(open('/home/claude/textbook/hw_lines.json')): _hw.setdefault(p_,[]).append(f'<img src="img/hw/{n_}.png" style="position:absolute;left:{x_}pt;top:{y_}pt;width:{w_}pt;height:auto">')
for p_,l_ in _hw.items():
    p=PAGES[p_-1]; assert 'class="hw' in p['body'] or 'class="hand"' in p['body'],p_
    p['cls']+=' hwx'; p['over']=''.join(l_)
over = build('/home/claude/textbook/book.html','/home/claude/textbook/out/AI_원작_확장_실습.pdf')
print('pages',len(PAGES), 'toc chunks',[len(c) for c in chunks])
for no,o,left in over:
    p=PAGES[no-1]
    if (o>0 or left>55) and 'blank' not in p['cls'] and 'dark' not in p['cls'] and 'MEMO' not in p['body']:
        txt=re.sub('<[^>]+>',' ',p['body']); txt=re.sub(r'\s+',' ',txt)[:60]
        print(no, 'over' if o>0 else 'left', o if o>0 else left, '|', txt)
print('blank',[i for i,p in enumerate(PAGES,1) if 'blank' in p['cls']],'memo',[i for i,p in enumerate(PAGES,1) if 'MEMO' in p['body']])
