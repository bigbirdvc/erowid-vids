"""The lamp's voice (Kokoro). Needs kokoro-v1.0.onnx + voices-v1.0.bin in $KOK.  voice.py [voice] [outprefix]"""
import os,sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
K=os.environ.get('KOK','/home/claude/kok');k=Kokoro(K+'/kokoro-v1.0.onnx',K+'/voices-v1.0.bin')
L=["What's all this?", "Is there pudding?", "Oh dear.", "You look heavy.", "Plenty of room.", "You need to go to bed.", "Are those ping pong balls?", "What can you see?", "Take them off, love.", "You had them before.", "That's you.", "He's tired. Put him to bed."]
v=sys.argv[1] if len(sys.argv)>1 else 'af_nicole';pre=sys.argv[2] if len(sys.argv)>2 else 'v'
for n,t in enumerate(L):
    a,sr=k.create(t,voice=v,speed=1.0,lang='en-gb' if v[0]=='b' else 'en-us')
    i=np.where(np.abs(a)>.012)[0];a=a[max(0,i[0]-400):i[-1]+2400];p=.97   # it whispers: people are asleep
    a=np.interp(np.arange(0,len(a),p),np.arange(len(a)),a);a/=np.abs(a).max()*1.1
    f=np.fft.rfft(a);ps=np.abs(f)**2;ac=np.correlate(a[len(a)//4:len(a)//4+4096],a[len(a)//4:len(a)//4+4096],'full')[4096:];lag=60+np.argmax(ac[60:400])
    sf.write(f'{pre}{n}.wav',a,sr);print(n,t,round(len(a)/sr,2),'~%dHz'%(sr/lag))
