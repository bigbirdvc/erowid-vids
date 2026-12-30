"""python3 render.py stills scene:t,t scene:t   -> sheet.jpg
   python3 render.py film id id ...              -> clips/<id>.mp4 (one file per scene, same settings)"""
import sys,base64,json,subprocess,time,os
from playwright.sync_api import sync_playwright
D=os.path.dirname(os.path.abspath(__file__));r=lambda f:open(f if os.path.exists(f) else os.path.join(D,f)).read()
FONT=base64.b64encode(open(D+'/lilita-one.woff2','rb').read()).decode()
SC=json.loads(r('scenes.json'));ST=next((k for k in('mush','aya','dmt') if os.path.exists(f'{D}/{k}.js')),'');MU=r(ST+'.js') if ST else '';env=r('env.json') if os.path.exists('env.json') else 'null'
def page(p):
    pg=p.chromium.launch().new_page();pg.on('pageerror',lambda e:print('ERR',e));pg.on('console',lambda m:print(m.text));pg.set_content('<canvas id=c width=1920 height=1080></canvas>')
    pg.evaluate('async()=>{const f=new FontFace("Lilita One","url(data:font/woff2;base64,'+FONT+')");await f.load();document.fonts.add(f);const cv=document.getElementById("c"),SCENES='+json.dumps(SC)+',ENV='+env+';\n'+r('engine.js')+r('common.js')+MU+r('scenes.js')+({'mush':';for(const k in F)F[k].grade=F[k].grade||WARM;','aya':';for(const k in F)F[k].grade=F[k].grade||AWARM;','dmt':';for(const k in F)F[k].grade=F[k].grade||LOUD;'}.get(ST,''))+'\nwindow.probe=(id,n,d)=>{const o=[];for(let i=0;i<=n;i++){const t=Math.min(i/6,d-1/30);try{frame(id,t)}catch(e){o.push(t.toFixed(2)+" "+e.message.slice(0,120))}}return o};window.fr=(id,t,q)=>{frame(id,t);return cv.toDataURL("image/jpeg",q).split(",")[1]}}')
    return pg
with sync_playwright() as p:
    pg=page(p)
    if sys.argv[1]=='poster':   # poster scene:t out.jpg, without its bubble
        i,t=sys.argv[2].split(':');open(sys.argv[3],'wb').write(base64.b64decode(pg.evaluate(f'window.NOBUB=1,fr("{i}",{t},.93)')))
    elif sys.argv[1]=='stills':
        n=0
        for a in sys.argv[2:]:
            i,ts=a.split(':')
            for t in ts.split(','):
                open(f'/tmp/s_{n:03d}.jpg','wb').write(base64.b64decode(pg.evaluate(f'fr("{i}",{t},.85)')));n+=1
        subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/s_%03d.jpg','-frames:v','1','-vf',f'scale=480:-1,tile=4x{-(-n//4)}:padding=6','sheet.jpg']);[os.remove(f'/tmp/s_{i:03d}.jpg') for i in range(n)]
    else:
        os.makedirs('clips',exist_ok=True)
        for i in sys.argv[2:]:
            d=next(s['dur'] for s in SC if s['id']==i);n=round(d*30);a=time.time();tmp=f'clips/tmp_{i}.mp4'
            ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-vf','scale=in_range=full:out_range=tv,format=yuv420p','-video_track_timescale','30000',tmp],stdin=subprocess.PIPE)
            for f in range(n):ff.stdin.write(base64.b64decode(pg.evaluate(f'fr("{i}",{f/30},.92)')))
            ff.stdin.close()
            if ff.wait()==0:os.rename(tmp,f'clips/{i}.mp4');print(i,n,round(time.time()-a),'s',flush=True)
