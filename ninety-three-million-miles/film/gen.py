"""script.txt -> scenes.json (timings) + v0.wav, v1.wav... (the one real voice, Kokoro).
  voice V bm_fable 1.0 1.0      who, voice, speed, pitch (below 1 is deeper)
  # id                          a scene        ## id CARD TEXT   a black time card
  N: Hello there.               a bubble       ends ^ = shouted, ends * = thought
  V: Onward! | onn-ward         real voice, with an optional respelling after |
  ~0.6                          silence        @crash 1.2        a named moment, held for 1.2 s
Needs kokoro-v1.0.onnx + voices-v1.0.bin in $KOK."""
import os,json,re,glob,hashlib,numpy as np,soundfile as sf
K=os.environ.get('KOK','/home/claude/kok');kk=None;os.makedirs('/tmp/vc',exist_ok=True)
def voice(tx,v,sp,p):
    global kk
    c='/tmp/vc/'+hashlib.md5(f'{tx}{v}{sp}{p}'.encode()).hexdigest()+'.wav'
    if not os.path.exists(c):
        if kk is None:
            from kokoro_onnx import Kokoro
            kk=Kokoro(K+'/kokoro-v1.0.onnx',K+'/voices-v1.0.bin')
        a,sr=kk.create(tx,voice=v,speed=sp,lang='en-gb' if v[0]=='b' else 'en-us')
        i=np.where(np.abs(a)>.012)[0];a=a[max(0,i[0]-400):i[-1]+2400];a=np.interp(np.arange(0,len(a),p),np.arange(len(a)),a);a/=np.abs(a).max()*1.1;sf.write(c,a,sr)
    return sf.read(c)
[os.remove(f) for f in glob.glob('v[0-9]*.wav')]
S=[];who=None;n=0;s=None
def close():
    if s is not None and 'card' not in s:s['dur']=round(np.ceil(s.pop('t')*30)/30,3)
for r in open('script.txt'):
    r=r.strip()
    if not r or r.startswith('//'):continue
    if r.startswith('voice '):_,who,vn,sp,p=r.split();sp=float(sp);p=float(p);continue
    if r.startswith('## '):close();_,i,tx=r.split(' ',2);s={'id':i,'dur':1.3,'card':tx,'lines':[],'m':{}};S.append(s);continue
    if r.startswith('# '):close();s={'id':r[2:],'t':0,'lines':[],'m':{}};S.append(s);continue
    if r[0]=='~':s['t']+=float(r[1:]);continue
    if r[0]=='@':a,*b=r[1:].split();s['m'][a]=round(s['t'],3);s['t']+=float(b[0]) if b else 0;continue
    w,tx=re.match(r'(\w): (.*)',r).groups()
    if w==who:
        tx,_,sy=tx.partition(' | ');a,sr=voice(sy or tx,vn,sp,p);sf.write(f'v{n}.wav',a,sr);n+=1;d=max(.9,len(a)/sr+.3)
    else:d=None
    f=None
    if tx[-1]=='^':f='loud';tx=tx[:-1]
    elif tx[-1]=='*':f=1;tx=tx[:-1]
    d=d or max(1.0,.72+.046*len(tx));l=[round(s['t'],3),round(s['t']+d,3),w,tx]
    if f:l.append(f)
    s['lines'].append(l);s['t']+=d+.32
close();json.dump(S,open('scenes.json','w'),ensure_ascii=False,indent=0)
T=0
for s in S:
    print(f"{T:6.1f} {s['id']:9}{s['dur']:6.1f}",' '.join(f'{k}={v}' for k,v in s['m'].items()),'|',' '.join(f"{i}:{l[2]}{l[0]:.1f}" for i,l in enumerate(s['lines'])));T+=s['dur']
print('TOTAL %d:%04.1f'%(T//60,T%60))
