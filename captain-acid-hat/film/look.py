"""look.py [n]: stills at the middle of every line and named moment, 12 to a sheet -> /tmp/look_<k>.jpg"""
import json,subprocess,sys,os,shutil
S=json.load(open('scenes.json'));only=sys.argv[1:];L=[]
for s in S:
    if 'card' in s or (only and s['id'] not in only):continue
    ts=sorted([round((l[0]+l[1])/2+.2,2) for l in s['lines']]+[round(v+.5,2) for v in s['m'].values()]) or [.6,s['dur']*.6]
    if s['id'] in('title','end'):ts=[1.5,2.8] if s['id']=='title' else [2.5]
    out=[]
    for t in ts:
        if not out or t-out[-1]>.55:out.append(min(t,s['dur']-.05))
    L+=[(s['id'],t) for t in out]
for k in range(0,len(L),12):
    subprocess.run(['python3','render.py','stills']+[f'{i}:{t}' for i,t in L[k:k+12]]);shutil.move('sheet.jpg',f'/tmp/look_{k//12}.jpg');print(k//12,L[k:k+12])
