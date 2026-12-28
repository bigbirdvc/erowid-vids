"""Writes index.html and <slug>/index.html from films.json. Run it after every change to films.json."""
import json,os,sys
from html import escape as e
D=os.path.dirname(os.path.abspath(__file__));SITE='https://bigbirdvc.github.io/erowid-vids/';REPO='https://github.com/bigbirdvc/erowid-vids'
F=json.load(open(D+'/films.json'))
for f in F:
    for n in('watch.mp4','poster.jpg'):
        p=f"{D}/{f['slug']}/{n}"
        if not os.path.exists(p):sys.exit('Missing '+p)
        if os.path.getsize(p)>95e6:sys.exit(p+' is over 95 MB; GitHub refuses files over 100 MB')
def head(title,desc,img,up,kind):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="{kind}">
<meta property="og:image" content="{SITE}{img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{up}site.css">
</head>
'''
PLAY='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 2l18 10L4 22z"/></svg>'
cards=''.join(f'''<li><a class="film" style="--c:{f['color']}" href="{f['slug']}/">
<span class="shot"><img src="{f['slug']}/poster.jpg" alt="" width="1280" height="720"><span class="play">{PLAY}</span><span class="time">{f['duration']}</span></span>
<h2>{e(f['title'])}</h2>
<p>{e(f['line'])}</p>
</a></li>
''' for f in F)
open(D+'/index.html','w').write(head('Erowid Vids','Short cartoons of real trip reports.',F[0]['slug']+'/poster.jpg','','website')+f'''<body>
<header class="top"><h1>Erowid Vids</h1></header>
<main><ul class="films">
{cards}</ul></main>
<footer>
<p>Short cartoons of real trip reports from <a href="https://erowid.org/experiences/">Erowid</a>. Names and dialogue are mostly invented. Made independently, not by Erowid.</p>
<p>These are stories, not advice. <a href="{REPO}">How they're made</a></p>
</footer>
</body>
</html>
''')
for i,f in enumerate(F):
    n=F[(i+1)%len(F)];nx=f'<p class="next">Next: <a href="../{n["slug"]}/">{e(n["title"])}</a></p>\n' if len(F)>1 else ''
    open(f"{D}/{f['slug']}/index.html",'w').write(head(f['title'],f"{f['line']} A {f['duration']} cartoon short.",f['slug']+'/poster.jpg','../','video.other')+f'''<body class="watch" style="--c:{f['color']}">
<nav><a href="../">&larr; All films</a></nav>
<h1>{e(f['title'])}</h1>
<video controls playsinline preload="metadata" poster="poster.jpg" src="watch.mp4">Your browser can't play this video. <a href="watch.mp4">Download it</a>.</video>
<p>Based on <a href="{f['url']}">"{e(f['report'])}" by {e(f['author'])}</a>, a trip report on Erowid. Dialogue invented. <a href="{REPO}/tree/main/{f['slug']}/film">How it was made</a></p>
{nx}</body>
</html>
''')
print('built',len(F),'films')
