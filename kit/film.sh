# film.sh <dir> <Output.mp4>: films every scene over two processes and joins
cd /home/claude/f/$1; exec 9>/tmp/film.lock; flock 9; rm -rf clips; python3 - <<'P'
import json
S=json.load(open('scenes.json'));open('list.txt','w').write(''.join(f"file 'clips/{s['id']}.mp4'\n" for s in S))
a=[[],[]];w=[0,0]
for s in sorted(S,key=lambda s:-s['dur']):i=w.index(min(w));a[i].append(s['id']);w[i]+=s['dur']
for i in(0,1):open(f'p{i}','w').write(' '.join(a[i]))
P
python3 probe.py || exit 1
python3 render.py film $(cat p0) & python3 render.py film $(cat p1) & wait
[ $(ls clips | grep -vc tmp_) = $(wc -l < list.txt) ] || { echo MISSING CLIPS; exit 1; }
bash join.sh $2 && ffprobe -v error -show_entries format=duration,size -of csv $2
