from PIL import Image
D='/home/claude/deck/gen/'; I='img/'; G='gen/'
def sv(im,n,w=1700):
    im=im.convert('RGB')
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(I+n+'.jpg',quality=88)
for f in 'het cls2 fan web makeup subway train green plan local show brain team table lab group ui_ue ui_mcp hero sb4 pc_sogeum look'.split(): sv(Image.open(D+f+'.jpg'),'vp_'+f)
sv(Image.open(D+'train0.jpg'),'vp_train0')
sv(Image.open(G+'ln_stage.jpg').crop((420,60,1980,1290)),'ln_stage')
def cells(p,boxes,names,w=1000):
    im=Image.open(p)
    for b,n in zip(boxes,names): sv(im.crop(b),n,w)
e=Image.open(D+'eq.jpg'); s=e.width/1932
bx=[(int(x*s)+3,int(y*s)+3,int((x+593)*s)-3,int((y+592)*s)-3) for y in (38,670,1301) for x in (38,670,1301)]
cells(D+'eq.jpg',bx,[f'eq{i}' for i in range(1,10)],800)
cells(D+'light.jpg',[(0,0,1090,611),(1110,0,2200,611),(0,631,1090,1242),(1110,631,2200,1242)],['lt_led','lt_amber','lt_rim','lt_hard'])
cells(D+'an_new.jpg',[(222,90,1028,540),(1172,90,1978,540),(222,601,1028,1051),(1172,601,1978,1051),(222,1111,1028,1561),(1172,1111,1978,1561)],[f'an_n{i}' for i in range(1,7)])
im=Image.open(G+'ln_pov.jpg'); W,H=im.size
cells(G+'ln_pov.jpg',[(0,0,W//2,H//2),(W//2,0,W,H//2),(0,H//2,W//2,H),(W//2,H//2,W,H)],['pov1','pov2','pov3','pov4'])
im=Image.open(G+'ln_print.jpg'); W,H=im.size; k=W/2208
cells(G+'ln_print.jpg',[tuple(int(v*k) for v in b) for b in [(120,170,1050,740),(1160,170,2090,740),(120,880,1050,1480),(1160,850,2090,1530)]],['pr1','pr2','pr3','pr4'])
cells(D+'ln_tech.jpg',[(90,430,585,922),(665,430,1160,922),(1240,430,1735,922),(1816,430,2309,922)],['tk1','tk2','tk3','tk4'])
S=Image.new('RGB',(2000,900),'#888')
for i,n in enumerate(['pov1','pov2','pov3','pov4','pr1','pr2','pr3','pr4','tk1','tk4','an_n1','an_n6','eq1','eq9','lt_hard','ln_stage']):
    im=Image.open(I+n+'.jpg'); im.thumbnail((240,430)); S.paste(im,((i%8)*250,(i//8)*450))
S.save('/tmp/p.jpg')
