import json,re
S=json.load(open('style/stencils.json')); S=S.get('stencils',S)
def use(i,n,x,y,k=1,layer='decorations'):
    a,b=S[n]['anchor_px'];w,h=S[n]['size_px']; f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
    return f'<use id="{i}" data-layer="{layer}" href="#rm-{n}" x="{f(x-a*k)}" y="{f(y-b*k)}" width="{f(w*k)}" height="{f(h*k)}"/>'
A=[];C=[]
A.append('<circle id="disc" data-layer="landmarks" class="rm-s-building" cx="597" cy="1271" r="46"/>')
A.append('<path id="monument-fill" data-layer="landmarks" class="rm-f-paper" d="M569,1383 C573,1368 583,1358 597,1358 C617,1358 634,1373 634,1391 L630,1398 L585,1398 L570,1384 Z"/>')
A.append('<path id="monument" data-layer="landmarks" class="rm-s-building" d="M565,1384 C570,1368 582,1358 597,1358 C617,1358 634,1373 634,1392"/>')
A.append('<path id="monument-inner" data-layer="landmarks" class="rm-s-decoration" d="M577,1386 C580,1373 588,1367 597,1367 C612,1367 624,1377 625,1390"/>')
def lamp(g,i,x,y,r):
    g.append(f'<circle id="lamp-{i}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="{r}"/>')
for i,(x,y) in enumerate([(551,1217),(641,1217),(549,1344),(644,1344)],1): lamp(A,i,x,y,7)
for i,(x,y) in enumerate([(671,781),(595,832),(705,831),(642,853),(570,916),(627,911),(581,988),(645,988),(575,1071),(643,1074)],5): lamp(C,i,x,y,5)
for i,(x,y) in enumerate([(533,1183),(674,1181)],1):
    A.append(f'<circle id="palm-foot-{i}" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="19"/>')
    A.append(use(f'palm-{i}','palm',x,y+11))
A.append(use('tree-1','tree',516,1306)); A.append(use('tree-2','tree',680,1304,.95))
A.append(use('free-rock','rock',683,1371))
for i,(x,y,k) in enumerate([(571,1192,1),(708,1200,.95),(683,1226,1),(647,1150,1),(484,1277,.95),(526,1240,.95),(666,1240,.95)],1): A.append(use(f'tuft-{i}','tuft',x,y,k))
for i,(x,y,k) in enumerate([(638,792,1.05),(614,815,.95),(675,834,1),(581,884,1),(627,955,1),(581,1034,1),(638,1034,.95),(578,1104,1)],8): C.append(use(f'tuft-{i}','tuft',x,y,k))
s=open('decor.svg').read()
for g,L in(('arena',A),('canyon',C)):
    s=re.sub(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+'\n'.join(L)+'\n',s)
open('out/decor.svg','w').write(s)
