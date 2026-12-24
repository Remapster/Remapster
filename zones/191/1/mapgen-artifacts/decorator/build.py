import re
dr=open('drawing.svg').read()
d=re.search(r'id="floor-1"[^>]* d="([^"]+)"',dr)[1]
names={(1060,401):'north',(1060,1489):'south',(676,913):'west',(740,1233):'south-west',(654,1235):'small-1',(910,595):'small-2',(1230,851):'small-3',(1102,1491):'small-4',(1294,1619):'small-5',(910,1235):'small-6'}
water=[];n=0
for sub in re.split(r'(?=M)',d):
    p=[tuple(map(int,x.split(','))) for x in re.findall(r'\d+,\d+',sub)]
    if p and p[0] in names:
        n+=1
        water.append(f'<path id="pool.{names[p[0]]}" data-layer="water" class="rm-f-pond" d="{sub.strip()}"/>')
        water.append(f'<path id="pool-edge.{names[p[0]]}" data-layer="decorations" class="rm-s-water_edge" d="{sub.strip()}"/>')
assert n==10,n
rock=[(1036,397),(1042,398),(1050,396),(1051,400),(1047,403),(1044,407),(1038,411),(1036,415),(1036,421),(1033,425),(1030,422),(1028,415),(1031,409),(1032,403),(1034,400)]
rocks=[f'<path id="rock.{k}" data-layer="decorations" class="rm-f-rock rm-s-decoration" d="M'+' L'.join(f'{x+dx},{y+dy}' for x,y in rock)+' Z"/>' for k,dx,dy in (('north',0,0),('south',0,1088),('west',-384,512),('south-west',-320,832))]
def st(i,lines): return [f'<path id="stairs.{i}" data-layer="stairs" class="rm-s-stair" d="'+' '.join(lines)+'"/>'] if 0 else [f'<path id="stairs.{i}-{k+1}" data-layer="stairs" class="rm-s-stair" d="{l}"/>' for k,l in enumerate(lines)]
G={'canyons':water+rocks,
'stairway-north-west':st('north',[f'M794,{y} L806,{y}' for y in range(597,622,4)])+st('south',[f'M666,{y} L678,{y}' for y in range(787,812,4)]),
'stairway-west':st('west',[f'M{x},1370 L{x},1383' for x in range(597,622,4)]),
'stairway-south-west':st('south-west',[f'M{x},1497 L{x},1510' for x in range(723,748,4)])}
s=open('out/decor.svg').read()
for g,els in G.items():
    s,c=re.subn(rf'(<g id="{g}"[^>]*>)[\s\S]*?</g>',lambda m:m[1]+'\n'+'\n'.join(els)+'\n</g>',s); assert c==1
open('out/decor.svg','w').write(s)
