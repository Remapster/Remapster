import re,subprocess,sys
cls=sys.argv[1]
s=open('drawing.svg').read()
d=lambda i:re.search(r'id="%s"[^>]* d="([^"]+)"'%re.escape(i),s).group(1)
pts=lambda i:d(i).replace('M','').strip().split(' L')
def ring(a,b): # a from A to B, b from B to A
    return 'M'+' L'.join(a+b[1:-1])+' Z'
w=ring(pts('wall-1'),pts('wall-19')[::-1])
e=ring(pts('wall-3'),pts('wall-20'))
S=[('lava-hall','lava-west',[w,d('wall-15'),d('wall-16')]),('lava-hall','lava-east',[e,d('wall-17'),d('wall-18')])]
area={}
for g in re.findall(r'<g id="([^"]+)"[^>]*>(.*?)</g>',s,re.S):
    for i in re.findall(r'id="([^"]+)"',g[1]): area[i]=g[0]
hole={'wall-ta77cb':'wall-12','wall-td8922':'wall-13','wall-tdda5e':'wall-14'}
for n,i in enumerate('wall-6 wall-7 wall-t64670 wall-ta77cb wall-t75cc3 wall-8 wall-9 wall-td8922 wall-t26059 wall-taf628 wall-10 wall-11 wall-tdda5e'.split(),1):
    S.append((area[i],'lava-pit-%d'%n,[d(i)]+([d(hole[i])] if i in hole else [])))
out=open('decor.svg').read()
for a,i,p in S:
    x='<path id="%s" data-layer="water" class="%s" fill-rule="evenodd" d="%s"/>\n'%(i,cls,' '.join(p))
    out=re.sub(r'(<g id="%s"[^>]*>\n)(.*?)(</g>)'%a,lambda m:m[1]+m[2]+x+m[3],out,flags=re.S)
open('out/decor.svg','w').write(out)
