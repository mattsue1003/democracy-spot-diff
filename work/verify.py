# 獨立驗證：最終 img/k_a.jpg vs k_b.jpg，所有明顯差異像素必須落在熱區圓內，且每個熱區都有足夠差異
import json,glob,numpy as np
from PIL import Image,ImageFilter
ok=True
for f in sorted(glob.glob('spots/*.json')):
    k=f.split('/')[-1][:-5]; S=json.load(open(f))
    A=Image.open(f'../img/{k}_a.jpg').filter(ImageFilter.GaussianBlur(2)); B=Image.open(f'../img/{k}_b.jpg').filter(ImageFilter.GaussianBlur(2))
    W,H=A.size; d=np.abs(np.asarray(A,np.int16)-np.asarray(B,np.int16)).max(2)
    yy,xx=np.mgrid[0:H,0:W]; inside=np.zeros((H,W),bool); per=[]
    for s in S:
        c=(xx-s['x']*W)**2+(yy-s['y']*H)**2<=(s['r']*W*1.15)**2; inside|=c; per.append(int(((d>40)&c).sum()))
    stray=int(((d>30)&~inside).sum())
    bad=stray>40 or min(per)<150
    ok&=not bad
    print(f"{k:9s} spots {len(S)} strong-px/spot {per} stray-px {stray} {'FAIL' if bad else 'ok'}")
print('ALL OK' if ok else 'SOME FAIL')
