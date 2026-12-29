p='out/decor.svg'; s=open(p).read()
fl={'west-tunnel':[(1014,871,1013,856),(1011,873,1007,857),(1008,874,1001,857),(1006,875,995,862),(1005,877,990,866),(1004,879,987,873),(1002,883,985,880),(1000,887,985,886)],
'south-tunnel':[(1100,1046,1101,1063),(1102,1044,1107,1061),(1104,1042,1113,1059),(1106,1040,1119,1057),(1108,1038,1124,1050),(1110,1036,1125,1044),(1110,1032,1126,1038),(1111,1028,1127,1032)],
'southwest-tunnel':[(954,1177,954,1193),(949,1178,950,1193),(944,1179,946,1194),(938,1180,943,1195),(932,1183,941,1195),(927,1187,940,1197),(923,1194,938,1201),(921,1200,936,1205),(920,1206,935,1209)]}
o=[]
for k,v in fl.items():
  o.append(f'<path id="stairs.{k}" class="rm-s-stair" data-layer="stairs" d="'+' '.join('M%d,%d L%d,%d'%t for t in v)+'"/>')
for k,x,y in(('north',1104,777),('east',1215,888)):
  pts=[(-3,-11),(6,-10),(11,-2),(8,7),(1,11),(-8,8),(-11,-1)]
  if k=='east':pts=[(-a,b) for a,b in pts]
  o.append(f'<path id="ice-column.{k}" class="rm-f-paper rm-s-building" data-layer="landmarks" d="M'+' L'.join('%d,%d'%(x+a,y+b) for a,b in pts)+' Z"/>')
for k,x,y,r in(('north',1080,805,-90),('west',1022,998,-90),('east',1226,922,90)):
  o.append(f'<use id="one-way.{k}" href="#rm-one-way" data-layer="decorations" x="{x-28.6:.1f}" y="{y-13.65:.2f}" width="72.8" height="26" transform="rotate({r} {x} {y})"/>')
a='<g id="caves" data-name="Caves">\n'
assert a in s and 'one-way.north' not in s
open(p,'w').write(s.replace(a,a+'\n'.join(o)+'\n'))
