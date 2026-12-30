from aya import *
o=I('open');strings(o+.1,End('open'),90,57,'min',.55,0);slurp(At('open','drink',.1),.25);frogs(o,End('open'),.02)
atitle(I('title'),(.35,.9));strings(I('title')+1.2,End('title'),112,57,'min',.9,1)
o=I('meet');room(o,End('meet'),.012);frogs(o,End('meet'),.03);song(o+.2,At('meet',0),57,'min',88,.7);hum((45,52,57,60),At('meet',1),End('meet')-At('meet',1),.12)
o=I('arcade');chip(o,End('arcade'),150,.8);riser(o,1.4,.12);[ding(o+.2+i*.4,84+i*3,.1) for i in range(5)]
o=I('big');hum((33,40,45,52),o,3,.24,.4);drum(o+.1,.6,50);s=At('big','sing');vision(s,End('big')-s,57,'maj',.8,96);rat(s,End('big'),96,.08);whis(s+.2,End('big'),69,'maj',96,.06)
o=I('purge');room(o,End('purge'),.012);hum((45,52,57,60),o,At('purge','go')-o,.12);b=At('purge','go');blurgh(b+.3,.5,2,220);lights(b+1.7,.05,6);[drum(At('purge',3)+i*.3,.2,80) for i in range(2)]
o=I('more');song(o,At('more',0),57,'min',84,.7);cut(At('more',0,-.05),Ze('more',0,1.9));l=At('more','laugh')
for f,p in((330,-.3),(210,.2),(260,.5),(180,-.6),(400,0)):laugh(l+rg.uniform(0,.3),l+2.5,f,.09,p)
strings(l,End('more'),124,57,'maj',.7,1,(0,5,7,0))
o=I('love');vision(o,SX['love']['dur'],57,'lyd',.9,92);twinkle(o+.5,8)
o=I('soup');night(o,End('soup'),1.2);strings(o,At('soup','frog'),96,57,'maj',.65,1,(0,5,7,0),mel=.8);f=At('soup','frog');whoosh(f,.12,.5);plop(f+.6,.4,300);frogs(f+.9,End('soup'),.09,.5)
aend(57,'maj',ch=(0,5,7,0))
finish('V',{'I':300,'T':190,'W':260,'M':150},{'I':-.1,'T':.2,'W':.4,'M':.2},[(Ze('more',0,.05),At('more','laugh',-.05))])
