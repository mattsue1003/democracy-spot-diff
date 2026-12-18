# comp.py key A B N [thr] -> img/key_a.jpg, img/key_b.jpg, spots/key.json ; prints blob table
import sys, json, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage
import argparse
ap=argparse.ArgumentParser();ap.add_argument('k');ap.add_argument('a');ap.add_argument('b');ap.add_argument('n',type=int)
ap.add_argument('--thr',type=float,default=40);ap.add_argument('--skip',default='');ap.add_argument('--merge',default='');ap.add_argument('--dil',type=float,default=0.012);ap.add_argument('--cut',default='');ap.add_argument('--grow',type=float,default=0.006)
o=ap.parse_args();k,fa,fb,N,thr=o.k,o.a,o.b,o.n,o.thr
skip=[int(x) for x in o.skip.split(',') if x]
merges=[[int(x) for x in g.split(',')] for g in o.merge.split(';') if g]
A=Image.open(fa).convert('RGB'); B=Image.open(fb).convert('RGB')
if B.size!=A.size: B=B.resize(A.size,Image.LANCZOS)
W,H=A.size
a=np.asarray(A.filter(ImageFilter.GaussianBlur(3)),dtype=np.int16); b=np.asarray(B.filter(ImageFilter.GaussianBlur(3)),dtype=np.int16)
d=np.abs(a-b).max(axis=2)
m=ndimage.binary_opening(d>thr,iterations=2)
m=ndimage.binary_dilation(m,iterations=int(W*o.dil))
lab,n=ndimage.label(m)
for c in [c for c in o.cut.split(';') if c]:
    hz=c.startswith('h'); px,py=[int(v) for v in c.lstrip('h').split(':')]  # point inside blob; cut vertical at px (or horizontal at py if 'h')
    L=lab[py,px]
    if L==0:
        w=lab[max(0,py-80):py+80,max(0,px-80):px+80]; L=np.bincount(w[w>0]).argmax()
    sel=(lab==L); xs=np.arange(W)[None,:]; ys=np.arange(H)[:,None]
    n+=1; lab[sel&((ys>=py) if hz else (xs>=px))]=n
blobs=[]
for i,sl in enumerate(ndimage.find_objects(lab)):
    reg=lab==i+1; blobs.append((int(reg.sum()),i+1,sl,float(d[reg].mean())))
blobs.sort(reverse=True)
print(k,'blobs',n,'global',round(float(d.mean()),2))
for j,(ar,i,sl,md) in enumerate(blobs): print(' #%d area %d x%d-%d y%d-%d md %.1f'%(j,ar,sl[1].start,sl[1].stop,sl[0].start,sl[0].stop,md))
groups=[];used=set()
for g in merges: groups.append(g);used|=set(g)
for j in range(len(blobs)):
    if j not in used and j not in skip: groups.append([j])
groups=groups[:N] if not merges else (groups[:len(merges)]+[g for g in groups[len(merges):]])[:N]
mask=np.zeros((H,W),bool)
spots=[]
for g in groups:
    x0=min(blobs[j][2][1].start for j in g);x1=max(blobs[j][2][1].stop for j in g)
    y0=min(blobs[j][2][0].start for j in g);y1=max(blobs[j][2][0].stop for j in g)
    for j in g: mask|=lab==blobs[j][1]
    cx=(x0+x1)/2/W; cy=(y0+y1)/2/H
    r=max(x1-x0,y1-y0)/2/W
    spots.append({'x':round(cx,4),'y':round(cy,4),'r':round(max(r,0.035),4)})
# soft feather mask, after extra small dilation
mk=ndimage.binary_dilation(mask,iterations=int(W*o.grow)).astype(np.float32)
mk=np.asarray(Image.fromarray((mk*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(W*0.004)),dtype=np.float32)[...,None]/255
fin=(np.asarray(A,np.float32)*(1-mk)+np.asarray(B,np.float32)*mk).astype(np.uint8)
OW,OH=1440,1080
A.resize((OW,OH),Image.LANCZOS).save('../img/%s_a.jpg'%k,quality=86)
Image.fromarray(fin).resize((OW,OH),Image.LANCZOS).save('../img/%s_b.jpg'%k,quality=86)
spots.sort(key=lambda s:(s['x']))
json.dump(spots,open('spots/%s.json'%k,'w'))
# check sheet: A | B with circles
sh=Image.new('RGB',(1440,540),'white')
sa=A.resize((720,540)); sb=Image.fromarray(fin).resize((720,540)); dr=ImageDraw.Draw(sb)
for s in spots: x,y,r=s['x']*720,s['y']*540,s['r']*720; dr.ellipse((x-r,y-r,x+r,y+r),outline=(255,0,0),width=4)
sh.paste(sa,(0,0)); sh.paste(sb,(720,0)); sh.save('check/%s.jpg'%k,quality=80)
# verify final: re-diff A vs fin
f2=np.asarray(Image.fromarray(fin).filter(ImageFilter.GaussianBlur(3)),dtype=np.int16)
m2=ndimage.binary_opening(np.abs(a-f2).max(axis=2)>thr,iterations=2)
m2=ndimage.binary_dilation(m2,iterations=int(W*0.012)); print(' final blobs:',ndimage.label(m2)[1],'spots',len(spots))
