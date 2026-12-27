import re
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<style id="rm-tokens">.*?</style>',lambda m:'<style id="rm-tokens">\n'+open('style/tokens.css').read().strip()+'\n</style>',s,flags=re.S)
for i in ['pond-pit','rock-pit','drop-line-west','drop-line-east','drop-mark-west-1','drop-mark-west-2','drop-mark-west-3','drop-mark-east-1','drop-mark-east-2','gate-hut-west','gate-hut-east']:
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
new='''<path id="pond-den-west-edge" class="rm-s-water_edge" data-layer="water" d="M689,1491 L678,1488 L676,1496 L678,1503 L683,1510 L687,1510"/>
<path id="pond-den-east-edge" class="rm-s-water_edge" data-layer="water" d="M1456,1553 L1446,1552 L1444,1560 L1446,1567 L1451,1574 L1459,1568"/>
<path id="gate-hut-west-fill" class="rm-f-paper" data-layer="landmarks" d="M930,1481 L917,1484 L909,1492 L905,1506 L926,1510 L935,1506 L941,1497 Z"/>
<path id="gate-hut-west" class="rm-s-building" data-layer="landmarks" d="M930,1481 L917,1484 L909,1492 L905,1506 M926,1510 L935,1506 L941,1497"/>
<path id="gate-hut-east-fill" class="rm-f-paper" data-layer="landmarks" d="M1182,1480 L1196,1482 L1205,1489 L1209,1506 L1188,1508 L1179,1504 L1173,1493 Z"/>
<path id="gate-hut-east" class="rm-s-building" data-layer="landmarks" d="M1182,1480 L1196,1482 L1205,1489 L1209,1506 M1188,1508 L1179,1504 L1173,1493"/>
'''
for i,(x,y) in enumerate([(892,1357),(1238,1256),(1297,1442),(1391,1441),(862,1455)],1):
    q=[(8,3),(3,8),(-3,8),(-8,3),(-8,-3),(-3,-8),(3,-8),(8,-3)]
    new+='<path id="tower-hut-%d" class="rm-f-paper" data-layer="landmarks" d="M%s Z"/>\n'%(i,' L'.join(f'{x+a},{y+b}' for a,b in q))
new+='<path id="block-south" class="rm-f-paper" data-layer="landmarks" d="M1068,1754 L1078,1754 L1078,1764 L1068,1764 Z"/>\n'
for i,x,y,r in [('drop-west',922,1214,145),('drop-south',972,1246,90),('drop-east',1254,1447,42)]:
    new+=f'<use id="{i}" data-layer="decorations" href="#rm-one-way" x="{x-44}" y="{y-21}" width="112" height="40" transform="rotate({r} {x} {y})"/>\n'
k=s.rindex('</g>'); s=s[:k]+new+s[k:]
open(p,'w').write(s)
