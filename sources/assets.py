from PIL import Image, ImageOps
import os, glob, shutil
H='/home/claude/'; S=H+'textbook/src/'; O=H+'textbook/img/'
def put(name, path, maxpx=1700, crop=None):
    im=Image.open(path).convert('RGB')
    if crop: im=im.crop(crop)
    im.thumbnail((maxpx,maxpx), Image.LANCZOS); im.save(O+name+'.jpg', quality=86)
def spread(name, a, b, gap=40, bg=(232,229,224)):
    A=Image.open(a).convert('RGB'); B=Image.open(b).convert('RGB').resize(A.size)
    o=Image.new('RGB',(A.width*2+gap*3, A.height+gap*2), bg); o.paste(A,(gap,gap)); o.paste(B,(A.width+gap*2,gap))
    o.thumbnail((1800,1800)); o.save(O+name+'.jpg', quality=86)
M={
 # 소설 삽화
 'ill_sogeum':'ill/ch_sogeum.jpg','ill_degel':'ill/ch_degel.jpg','ill_sap':'ill/ch_sap.jpg','ill_fox':'ill/ch_fox.jpg',
 'ill_mulpure':'ill/ch_mulpure.jpg','ill_mom':'ill/ch_mom.jpg','ill_peacock':'ill/ch_peacock.jpg','ill_hyena':'ill/ch_hyena.jpg',
 'ill_owl':'ill/ch_owl.jpg','ill_crow':'ill/ch_crow.jpg','ill_bat':'ill/ch_bat.jpg','ill_dealer':'ill/ch_dealer.jpg',
 'pl_ch02':'ill/plate_ch02.jpg','pl_ch02_old':'ill/plate_ch02_old.jpg','pl_ch07':'ill/plate_ch07.jpg','pl_ch07_old':'ill/plate_ch07_old.jpg',
 'pl_ch13':'ill/plate_ch13.jpg','pl_ch13_old':'ill/plate_ch13_old.jpg','pl_096':'ill/plate_096.jpg','pl_066':'ill/plate_066.jpg',
 'pl_028':'ill/plate_028.jpg','pl_022':'ill/plate_022.jpg','pl_010':'ill/plate_010.jpg','pl_128':'ill/plate_128.jpg',
 'end_046':'ill/end_046.jpg','end_109':'ill/end_109.jpg','end_016':'ill/end_016.jpg','end_016_old':'ill/end_016_old.jpg',
 'vig_01':'ill/vig_01.jpg','vig_02':'ill/vig_02.jpg','vig_12':'ill/vig_12.jpg','vig_12_old':'ill/vig_12_old.jpg',
 # 애니메이션
 'an_style':'short10/style_tests.jpg','an_A':'short10/A.jpg','an_B':'short10/B.jpg','an_C':'short10/C.jpg',
 'an_look2':'short10/look2_salt.jpg','an_look3':'short10/look3_salt.jpg','an_look4':'short10/look4_salt_anim.jpg',
 'an_family':'short10/family_lineup_final.jpg','an_family0':'short10/family_lineup.jpg','an_mother':'short10/mother_final_sheet_v4.jpg',
 'an_mother_t':'short10/mother_turnaround_v5.jpg','an_sapdegel':'short10/sap_degel_sheet.jpg','an_world':'short10/R4.jpg',
 'an_sb1':'short10/storyboard10_1.jpg','an_sb2':'short10/storyboard10_2.jpg','an_sb3':'short10/storyboard10_3.jpg',
 'an_sbA1':'short10/storyboardA_1.jpg','an_kf':'short/kf/storyboard_keyframes.jpg','an_testkf':'short10/look4_test_keyframe.jpg',
 'an_refA1':'short10/refA_1.jpg','an_refA3':'short10/refA_3.jpg',
 'an_poster_ko':'gh/book-bunbyeol-ui-sidae/animation/posters/분별의시대_단편애니메이션_포스터_A3_v5.jpg',
 'an_poster_en':'gh/book-bunbyeol-ui-sidae/animation/posters/분별의시대_단편애니메이션_포스터_A3_EN.jpg',
 'an_poster_fr':'gh/book-bunbyeol-ui-sidae/animation/posters/분별의시대_단편애니메이션_포스터_A3_FR.jpg',
 'an_poster_de':'gh/book-bunbyeol-ui-sidae/animation/posters/분별의시대_단편애니메이션_포스터_A3_DE.jpg',
 'an_title':'titlecard/분별의시대_인트로_타이틀_EN_16x9_v3_기울임.png','an_title_lv':'titlecard/분별의시대_인트로_타이틀_EN_16x9_v3_수평.png',
 # 웹툰 캐릭터
 'wt_c1':'webtoon/chars/01_sogeum.jpg','wt_c1b':'webtoon/chars/03_sap.jpg','wt_c2':'webtoon/chars_v2/01_sogeum.jpg','wt_c2m':'webtoon/chars_v2/02_mulpure.jpg',
 'wt_c2old':'webtoon/chars_v2/old/01_sogeum_eastasian.jpg','wt_c3kv':'webtoon/chars_v3/00_keyvisual.jpg','wt_c3fox':'webtoon/chars_v3/03_black_fox.jpg',
 'wt_c3s':'webtoon/chars_v3/01_sogeum.jpg','wt_kv3':'webtoon/keyvisual/keyvisual_v3_lineup.jpg','wt_teaser':'webtoon/teaser/teaser_A4_v7.jpg',
 # 새 웹툰
 'nw_p01':'webtoon/pilot/panels/p01.jpg','nw_p02':'webtoon/pilot/panels/p02.jpg','nw_p02old':'textbook/src/p02_old.jpg',
 'nw_p03':'webtoon/pilot/panels/p03.jpg','nw_p04':'webtoon/pilot/panels/p04.jpg','nw_p05':'webtoon/pilot/panels/p05.jpg','nw_p06':'webtoon/pilot/panels/p06.jpg',
 'nw_p07':'webtoon/pilot/panels/p07.jpg','nw_p08':'webtoon/pilot/panels/p08.jpg','nw_p12':'webtoon/pilot/panels/p12.jpg',
 'nw_p10o':'textbook/src/p10_orig.jpg','nw_p10a':'textbook/src/p10_edit1.jpg','nw_p10f':'textbook/src/p10_final.jpg',
 'nw_n08':'webtoon/pilot/panels/n08.jpg','nw_n06':'webtoon/pilot/panels/n06.jpg','nw_sfx':'webtoon/pilot/out/효과음_글자_시안.jpg',
 'nw_e207':'webtoon/v2/p2/e2_07.jpg','nw_e208':'webtoon/v2/p2/e2_08.jpg','nw_e209':'webtoon/v2/p2/e2_09.jpg','nw_e210':'webtoon/v2/p2/e2_10.jpg','nw_e213':'webtoon/v2/p2/e2_13.jpg',
 'nw_e302':'webtoon/v2/p3/e3_02.jpg','nw_e304':'webtoon/v2/p3/e3_04.jpg','nw_e305':'webtoon/v2/p3/e3_05.jpg','nw_e310':'webtoon/v2/p3/e3_10.jpg','nw_e315':'webtoon/v2/p3/e3_15.jpg','nw_e318':'webtoon/v2/p3/e3_18.jpg',
 'nw_e402':'webtoon/v2/p4/e4_02.jpg','nw_e409':'webtoon/v2/p4/e4_09.jpg','nw_e410':'webtoon/v2/p4/e4_10.jpg','nw_e412':'webtoon/v2/p4/e4_12.jpg','nw_e404':'webtoon/v2/p4/e4_04.jpg',
 'bk_cover':'textbook/src/cov_front.jpg',
}
os.makedirs(O, exist_ok=True)
# book covers
c=Image.open('/tmp/bkp/cov-1.jpg'); c.save(S+'cov_front.jpg'); Image.open('/tmp/bkp/cov-2.jpg').save(S+'cov_back.jpg')
M['bk_back']='textbook/src/cov_back.jpg'
for k,v in M.items(): put(k, H+v)
spread('bk_sp_title', S+'bk_2-002.jpg', S+'bk_5-005.jpg')
spread('bk_sp_chars', S+'bk_9-009.jpg', S+'bk_10-010.jpg')
spread('bk_sp_part', S+'bk_12-012.jpg', S+'bk_13-013.jpg')
spread('bk_sp_open', S+'bk_14-014.jpg', S+'bk_15-015.jpg')
spread('bk_sp_toc', S+'bk_6-006.jpg', S+'bk_11-011.jpg')
spread('bk_sp_plate', S+'bk_21-021.jpg', S+'bk_22-022.jpg')
spread('bk_sp_web', S+'bk_28-028.jpg', S+'bk_29-029.jpg')
# old/new webtoon strips: 3 slices side by side
def strip(name, files, bg=(30,30,32)):
    ims=[Image.open(f).convert('RGB') for f in files]; w,h=ims[0].size; g=24
    o=Image.new('RGB',(len(ims)*w+(len(ims)+1)*g,h+2*g),bg)
    for i,im in enumerate(ims): o.paste(im.resize((w,h)),(g+i*(w+g),g))
    o.thumbnail((1800,1800)); o.save(O+name+'.jpg',quality=86)
W=H+'webtoon/'
strip('old_ep1', [W+'ep01/out/ep01_%02d.jpg'%i for i in (2,5,9)])
strip('old_ep1b', [W+'ep01/out/ep01_%02d.jpg'%i for i in (14,20,26)])
strip('new_ep1', [W+'v2/out/ep01/ep01_%02d.jpg'%i for i in (1,3,7)])
strip('new_ep1b', [W+'v2/out/ep01/ep01_%02d.jpg'%i for i in (10,13,15)])
strip('new_ep2', [W+'v2/out/ep02/ep02_%02d.jpg'%i for i in (2,6,8)])
strip('new_ep3', [W+'v2/out/ep03/ep03_%02d.jpg'%i for i in (2,5,8)])
strip('new_ep4', [W+'v2/out/ep04/ep04_%02d.jpg'%i for i in (2,9,12)])
strip('new_deg', [W+'v2/out/ep02/ep02_%02d.jpg'%i for i in (1,4)])
print(len(os.listdir(O)))
