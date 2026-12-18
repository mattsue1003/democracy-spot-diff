# usage: python3 diff.py A.jpg B.jpg out_prefix  -> prints blobs (bbox in A coords, area, mean diff)
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
A=Image.open(sys.argv[1]).convert('RGB'); B=Image.open(sys.argv[2]).convert('RGB')
if B.size!=A.size: B=B.resize(A.size, Image.LANCZOS)
W,H=A.size
a=np.asarray(A.filter(ImageFilter.GaussianBlur(3)),dtype=np.int16); b=np.asarray(B.filter(ImageFilter.GaussianBlur(3)),dtype=np.int16)
d=np.abs(a-b).max(axis=2)
thr=float(sys.argv[4]) if len(sys.argv)>4 else 40
m=d>thr
m=ndimage.binary_opening(m,iterations=2)
m=ndimage.binary_dilation(m,iterations=int(W*0.012))
lab,n=ndimage.label(m)
out=[]
for i,sl in enumerate(ndimage.find_objects(lab)):
    ys,xs=sl; reg=lab[sl]==i+1
    area=int(reg.sum()); md=float(d[sl][reg].mean())
    out.append((area,xs.start,ys.start,xs.stop,ys.stop,md))
out.sort(reverse=True)
print('size',W,H,'blobs',n,'global mean diff',round(float(d.mean()),2))
for o in out[:25]: print('area %7d box x%d-%d y%d-%d md %.1f'%(o[0],o[1],o[3],o[2],o[4],o[5]))
vis=np.asarray(B).copy(); vis[m]=(vis[m]*0.5+np.array([255,0,0])*0.5).astype(np.uint8)
Image.fromarray(vis).resize((W//2,H//2)).save(sys.argv[3]+'_vis.jpg',quality=80)
np.save(sys.argv[3]+'_mask.npy',lab)
