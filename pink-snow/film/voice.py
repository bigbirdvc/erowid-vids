"""The toy piano's voice (Kokoro). Needs kokoro-v1.0.onnx + voices-v1.0.bin in $KOK."""
import os,sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
K=os.environ.get('KOK','/home/claude/kok');k=Kokoro(K+'/kokoro-v1.0.onnx',K+'/voices-v1.0.bin')
L=["Hello! Let's learn a song!","Press the red one!","It's coming from you!","Yellow! Blue! Yellow again!","You are exactly the right size.","For ages three and up!","Great job!","Great job, Wren."]
v=sys.argv[1] if len(sys.argv)>1 else 'bf_isabella'
for n,t in enumerate(L):
    a,sr=k.create(t,voice=v,speed=.8 if n==7 else .82,lang='en-gb' if v[0]=='b' else 'en-us')
    i=np.where(np.abs(a)>.012)[0];a=a[max(0,i[0]-400):i[-1]+2400];p=1.05 if n==7 else 1.16   # pitched up: small plastic speaker
    a=np.interp(np.arange(0,len(a),p),np.arange(len(a)),a);a/=np.abs(a).max()*1.1
    sf.write(f'v{n}.wav',a,sr);print(n,t,round(len(a)/sr,2))
