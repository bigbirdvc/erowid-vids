from kokoro_onnx import Kokoro
import soundfile as sf,numpy as np
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
Z='zˈiːzəsˌaʊ'
L=[('g0','You are not from here.',0),('g1','juː ɑː fɹɒm '+Z+'.',1),('g2','You were our messiah.',0),('g3','You were terrible at it.',0),('g4','So you ran away. And you forgot.',0),('g5','nˈəʊ wˈɒn lˈiːvz '+Z+'.',1),('g6','No.',0)]
fs=[]
for v in('bm_george',):
    for n,t,p in L:
        a,sr=k.create(t,voice=v,speed=1.0,lang='en-gb',is_phonemes=bool(p));i=np.where(np.abs(a)>.012)[0];a=a[max(0,i[0]-500):i[-1]+2500]
        a=np.interp(np.arange(0,len(a),.84),np.arange(len(a)),a);a/=np.abs(a).max()*1.1
        f=f'{n}_{v}.wav';sf.write(f,a,sr);fs.append(f);print(f,round(len(a)/sr,2))
