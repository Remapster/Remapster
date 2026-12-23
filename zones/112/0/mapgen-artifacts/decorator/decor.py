import re
s=open('scratch/base.svg').read()
def fill(area,xml):
    global s
    s,n=re.subn(rf'(<g id="{area}"[^>]*>\n).*?(</g><!--e-->|</g>)',lambda m:m[1]+xml+'\n</g>',s,count=1,flags=re.S); assert n==1
B='data-layer="landmarks" class="rm-s-building"'
castle=[f'<path id="castle-keep" {B} d="M491,938 L491,927 L476,916 L456,923 L448,940 L453,955 L468,964 L483,960 L488,950"/>']
for i,(x,y) in enumerate([(497,899),(499,982),(437,907),(437,971)]):
    r=13
    p=' '.join(f'{x+a},{y+b}' for a,b in [(5,-r),(r,-5),(r,5),(5,r),(-5,r),(-r,5),(-r,-5),(-5,-r)])
    castle+=[f'<polygon id="castle-tower-{i+1}" {B} points="{p}"/>',f'<circle id="castle-tower-{i+1}-top" data-layer="landmarks" class="rm-s-detail" cx="{x}" cy="{y}" r="5"/>']
castle+=[f'<path id="castle-bridge-1" {B} d="M478,917 L486,909 M484,922 L491,914"/>',f'<path id="castle-bridge-2" {B} d="M479,962 L488,974 M486,958 L494,968"/>']
fill('castle-gate','\n'.join(castle))
forts={'north-ledge':[(1,(781,920),(768,937),[(782,926),(779,933),(773,938)],(773,928))],
'mesas':[(2,(859,947),(874,962),[(865,948),(872,953),(877,960)],(865,956)),(7,(966,1111),(971,1132),[(971,1111),(974,1118),(975,1127)],(967,1121))],
'main-field':[(3,(862,1031),(855,1049),[(866,1034),(865,1042),(861,1049)],(857,1040)),(4,(894,1057),(894,1078),[(899,1060),(900,1067),(899,1075)],(892,1067)),(5,(959,1043),(959,1064),[(964,1047),(964,1054),(963,1061)],(956,1054)),(6,(905,1112),(920,1127),[(910,1110),(917,1114),(922,1121)],(911,1119)),(8,(1056,1082),(1045,1100),[(1059,1087),(1057,1094),(1051,1100)],(1050,1090)),(9,(981,986),(996,1000),[(986,986),(993,990),(998,995)],(987,995))]}
for a,l in forts.items():
    o=[]
    for n,p,q,r,b in l:
        for k,(x,y) in zip('ab',(p,q)): o.append(f'<circle id="barricade-{n}-ice-{k}" data-layer="decorations" class="rm-f-rock rm-s-decoration" cx="{x}" cy="{y}" r="5"/>'.replace('rm-f-rock rm-s-decoration','rm-s-decoration'))
        o.append(f'<path id="barricade-{n}-rail" data-layer="decorations" class="rm-s-building" d="M'+' L'.join(f'{x},{y}' for x,y in r)+'"/>')
        o.append(f'<circle id="barricade-{n}-post" data-layer="decorations" class="rm-f-ink" cx="{b[0]}" cy="{b[1]}" r="2.5"/>')
    fill(a,'\n'.join(o))
trees=[(1200,706),(1166,682),(1094,706),(1212,810),(1168,776),(1184,836),(1352,850),(1310,1062)]
fill('high-ground','\n'.join(f'<use id="tree-{i+1}" data-layer="decorations" href="#rm-conifer" x="{x-16}" y="{y-54}" width="32" height="56"/>' for i,(x,y) in enumerate(trees)))
t=(1008,896)
s=s.replace('</g>\n<g id="main-field"',f'<use id="tree-ledge" data-layer="decorations" href="#rm-conifer" x="{t[0]-16}" y="{t[1]-54}" width="32" height="56"/>\n</g>\n<g id="main-field"')
open('out/decor.svg','w').write(s)
