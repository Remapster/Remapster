import subprocess
def st(i,segs): return f'<path id="{i}" data-layer="stairs" class="rm-s-stair" d="'+' '.join(f'M{a},{b} L{c},{d}' for a,b,c,d in segs)+'"/>'
def use(i,k,x,y,s,a): return f'<use id="{i}" data-layer="decorations" href="#rm-{k}" x="{x-a[0]}" y="{y-a[1]}" width="{s[0]}" height="{s[1]}"/>'
T=((44,52),(22,50)); B=((32,25),(16,23))
items=[('middle-court',[
 '<path id="water.basin" data-layer="water" class="rm-f-pond" d="M970,958 L1022,958 L1034,970 L1034,1022 L1022,1034 L970,1034 L958,1022 L958,970 Z"/>',
 '<path id="basin-pillar" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M985,985 L1007,985 L1007,1007 L985,1007 Z"/>',
 st('stair-west',[(x,791,x,817) for x in range(748,861,5)]),
 st('stair-east',[(x,1175,x,1201) for x in range(1133,1246,5)]),
 use('bush-north','bush-3',1011,826,*B),
 use('tree-north','tree',1045,897,*T),
 use('tree-east','tree',1109,974,*T),
 use('tree-south-east','tree',1155,1036,*T),
 use('bush-south-east','bush-3',1146,1061,*B)]),
('south-stair',[st('stair-south',[(919,y,945,y) for y in range(1260,1296,5)]+[(924,1300,945,1300)])]),
('east-court',[st('stair-north',[(1303,987,1329,987),(1303,982,1329,982),(1303,977,1324,977),(1303,972,1317,972)])])]
for g,l in items:
  for e in l:
    r=subprocess.run(['./mgpy','svgq.py','add',g,e],capture_output=True,text=True);print(r.stdout.strip()[-200:],r.stderr.strip()[-300:])
