import numpy as np, cv2
W,H=2400,1350; rng=np.random.default_rng(7)
def fbm(w,h,oct=6,base=4,seed=0):
    r=np.random.default_rng(seed); out=np.zeros((h,w),np.float32); amp=1; tot=0
    for o in range(oct):
        gw,gh=base*2**o+1, max(2,int(base*2**o*h/w)+1)
        g=r.random((gh,gw)).astype(np.float32)
        out+=amp*cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC); tot+=amp; amp*=0.52
    return out/tot
y,x=np.mgrid[0:H,0:W].astype(np.float32)
R=W*2.6; cx=W*0.5; cy=H*0.70+R
d=np.sqrt((x-cx)**2+(y-cy)**2)-R      # <0 inside Earth, >0 space
img=np.zeros((H,W,3),np.float32)
# space: deep navy to black upward
t=np.clip(d/(H*0.7),0,1)
sky=np.stack([np.interp(t,[0,.06,.25,1],[230,140,30,4]), np.interp(t,[0,.06,.25,1],[245,190,60,6]), np.interp(t,[0,.06,.25,1],[255,255,140,14])],-1)
img=sky.astype(np.float32)
# stars
n=2600; sx=rng.integers(0,W,n); sy=rng.integers(0,H,n); b=rng.random(n)**3
for X,Y,B in zip(sx,sy,b):
    if d[Y,X]>H*0.16:
        v=min(255,90+165*B)*min(1,(d[Y,X]-H*0.16)/(H*0.15)); img[Y,X]=np.maximum(img[Y,X],v)
        if B>0.75 and Y+1<H and X+1<W: img[Y,X+1]=img[Y+1,X]=np.maximum(img[Y+1,X],v*.5)
# Earth
inside=d<0; depth=np.clip(-d,0,None)
u=(x-cx)/W; v=1.0/(depth/H+0.025)      # perspective coord
clouds_tex=fbm(1024,1024,7,3,3)
cu=((u*(6+0*v))*90+ v*0)%1024
U=np.clip((x-cx)/(depth*0.9+H*0.05)*140+512,-30000,30000); V=v*70
c=cv2.remap(clouds_tex,U.astype(np.float32),V.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
c=np.clip((c-0.5)*4.0,0,1)**1.2
ocean_t=np.clip(depth/(H*0.35),0,1)
ocean=np.stack([np.interp(ocean_t,[0,.08,1],[150,45,12]),np.interp(ocean_t,[0,.08,1],[205,120,55]),np.interp(ocean_t,[0,.08,1],[255,215,140])],-1)
haze=np.exp(-depth/(H*0.035))[...,None]
earth=ocean*(1-c[...,None]*0.9)+np.array([248,250,255])*c[...,None]*0.9*(0.75+0.25*ocean_t[...,None])
earth=earth*(1-haze*0.6)+np.array([200,230,255])*haze*0.6
img[inside]=earth[inside]
# limb glow line
g=np.exp(-np.abs(d)/(H*0.006)); img=img*(1-g[...,None]*.5)+np.array([235,248,255])*g[...,None]*.5
img=np.clip(img,0,255).astype(np.uint8)[...,::-1]
cv2.imwrite('fondo.jpg',img,[cv2.IMWRITE_JPEG_QUALITY,80])
small=cv2.resize(img,(1200,675));cv2.imwrite('/tmp/fondo_prev.jpg',small)
