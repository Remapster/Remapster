import re,subprocess
D=dict(re.findall(r'<path id="([^"]+)"[^>]* d="([^"]+)"',open('drawing.svg').read()))
P=lambda i:[tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',D[i])]
def between(i,a,b):
    p=P(i); x,y=p.index(a),p.index(b)
    return p[x:y+1] if x<=y else p[y:x+1][::-1]
R={
'central-caves':[
 ('pond.central',P('wall-41')+P('ledge-t68c4f')[1:]),
 ('pond.north-caves',P('wall-42')+between('wall-taf8c6',(874,685),(867,648)))],
'west-caves':[('pond.west',P('wall-43')+between('wall-tc74b7',(797,824),(780,776)))],
'south-chamber':[('pond.south-west',P('ledge-t25a07')),('pond.south-east',P('ledge-t295ee'))],
'east-ring':[
 ('pond.ring-west',P('wall-44')+between('wall-ta8217',(1514,1453),(1507,1416))),
 ('pond.ring-north',P('wall-45')+P('ledge-t1027a')[::-1]+[(1639,1294)])],
'south-east-chamber':[('pond.south-east-chamber',P('wall-46')+between('wall-t449af',(1784,1697),(1790,1714))[1:]
  +between('wall-6',(1789,1735),(1785,1791))+P('wall-47')+between('wall-tc002a',(1774,1823),(1758,1826))+between('wall-4',(1733,1810),(1700,1822)))],
}
for a,l in R.items():
  for i,p in l:
    e='<path id="%s" data-layer="water" class="rm-f-pond" d="M%s Z"/>'%(i,' L'.join('%d,%d'%q for q in p))
    print(e); subprocess.run(['./mgpy','svgq.py','add',a,e],check=True)
