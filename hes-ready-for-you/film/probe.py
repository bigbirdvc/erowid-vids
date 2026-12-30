"""probe.py: draws every scene at 6 frames a second, start to end, and reports any that crash. Run it before filming."""
import sys;sys.argv=['render.py','none'];src=open('render.py').read().split('with sync_playwright')[0];exec(src);bad=0
with sync_playwright() as p:
    pg=page(p)
    for s in SC:
        n=int(s['dur']*6)
        r=pg.evaluate('([id,n,d])=>window.probe(id,n,d)',[s['id'],n,s['dur']])
        if r:bad=1;print(s['id'],len(r),r[0])
print('CRASHES' if bad else 'all scenes draw');sys.exit(bad)
