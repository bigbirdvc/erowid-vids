"""pub.py <dir> <slug> <Master.mp4> <poster seconds> <json: title,line,color,report,author,url,drug>: web copy, poster, listing, commit, push."""
import sys,json,subprocess as sp,os,shutil,glob
d,slug,master,pt,meta=sys.argv[1:6];meta=json.loads(meta);R='/home/claude/erowid-vids';D='/home/claude/f/'+d;os.chdir(R)
run=lambda c:sp.run(c,shell=True,check=True)
run('git pull -q origin main');os.makedirs(f'{slug}/film',exist_ok=True)
# two passes to a fixed size (MB env: megabytes), so busy patterns get the bits and still rooms don't waste them
sec=float(sp.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {D}/{master}',shell=True));vb=int(float(os.environ.get('MB',10))*8e6/sec-100000)
for n in(1,2):run(f'ffmpeg -nostdin -y -v error -i {D}/{master} -vf scale=1600:900:flags=lanczos -c:v libx264 -preset medium -tune animation -b:v {vb} -maxrate 6000k -bufsize 12M -pix_fmt yuv420p -pass {n} -passlogfile /tmp/pub_{slug} '+('-an -f null -' if n==1 else f'-c:a aac -b:a 96k -movflags +faststart {slug}/watch.mp4'))
run(f'cd {D} && python3 render.py poster {pt} /tmp/po.jpg');run(f'ffmpeg -y -v error -i /tmp/po.jpg -vf scale=1280:-1 -q:v 3 {slug}/poster.jpg')
for f in ['engine.js','common.js','scenes.js','scenes.json','script.txt','gen.py','snd.py','audio.py','render.py','look.py','join.sh','list.txt','lilita-one.woff2','lilita-one-LICENSE.txt']+[f for f in('mush.js','mush.py','aya.js','aya.py','dmt.js','dmt.py','probe.py') if os.path.exists(f'{D}/{f}')]+[os.path.basename(x) for x in glob.glob(D+'/v[0-9]*.wav')]:shutil.copy(f'{D}/{f}',f'{slug}/film/{f}')
s=round(float(sp.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {slug}/watch.mp4',shell=True)));dur=f'{s//60}:{s%60:02d}'
F=[f for f in json.load(open('films.json')) if f['slug']!=slug];F.insert(0,{'slug':slug,'title':meta['title'],'line':meta['line'],'duration':dur,'color':meta['color'],'report':meta['report'],'author':meta['author'],'url':meta['url'],'drug':meta['drug']})
open('films.json','w').write(json.dumps(F,indent=2,ensure_ascii=False)+'\n')
r=open('README.md').read();row=f"| [{meta['title']}](https://bigbirdvc.github.io/erowid-vids/{slug}/) | {dur} | {meta['drug']} | [\"{meta['report']}\" by {meta['author']}]({meta['url']}) |\n"
L=[l for l in r.splitlines(True) if f'/erowid-vids/{slug}/)' not in l];i=L.index('|---|---|---|---|\n');L.insert(i+1,row);open('README.md','w').write(''.join(L))
run('python3 build.py');run(f'git add -A && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -q -m "Add {meta["title"]}" '+('' if os.environ.get('HOLD') else '&& git push -q origin HEAD:main'));print(dur,os.path.getsize(f'{slug}/watch.mp4')//10**6,'MB');run('git log --oneline | head -1; du -sh .git .')
