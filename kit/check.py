"""check.py Film.mp4 [sheet.jpg]: flashing (whole-frame brightness swings a second), sound peak, and a contact sheet every 4 seconds."""
import sys,subprocess as sp,numpy as np
f=sys.argv[1];w,h=64,36
r=sp.run(['ffmpeg','-v','error','-i',f,'-vf',f'scale={w}:{h},format=gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(r,np.uint8).reshape(-1,h,w).astype(float)/255;n=len(a);ev=[]
# a flash is a pair of opposite changes of 10% or more over a quarter of the picture; count changes in any one second
last=a[0].copy();sgn=np.zeros((h,w));hits=np.zeros((n,h,w),bool)
for i in range(1,n):
    d=a[i]-last;m=np.abs(d)>.1;s=np.sign(d);t=m&(s!=sgn)&(np.minimum(a[i],last)<.8);hits[i]=t;sgn=np.where(m,s,sgn);last=np.where(m,a[i],last)
c=np.cumsum(hits,0,dtype=int);best=0;at=0
for i in range(30,n):
    k=(c[i]-c[i-30])//2;v=0
    for q in range(1,8):
        if (k>=q).mean()>=.25:v=q
    if v>best:best=v;at=i/30
print(f'{f}: {n/30:.1f}s, most flashes in a second {best} at {at:.1f}s',end=' ')
o=sp.run(['ffmpeg','-i',f,'-af','volumedetect','-vn','-f','null','-'],capture_output=True,text=True).stderr
print([l.split(':')[-1].strip() for l in o.splitlines() if 'mean_volume' in l or 'max_volume' in l])
if len(sys.argv)>2:sp.run(['ffmpeg','-y','-v','error','-i',f,'-vf','fps=1/4,scale=300:-1,tile=8x4:padding=3','-frames:v','1',sys.argv[2]])
