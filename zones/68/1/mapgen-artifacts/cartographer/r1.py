import re,json
f='out/drawing.svg';s=open(f).read()
ps=lambda r:'M'+' L'.join(f'{x},{y}' for x,y in r)
W=lambda i,p,z='':f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{ps(p)}{z}"/>'
O=[(-2,-4),(3,-4),(5,-2),(5,3),(3,5),(-2,5),(-4,3),(-4,-2)]
C=[(951,1089),(1020,1082),(1078,1072),(1108,1116),(1025,1147),(1086,1146)]
P=[[(x+a,y+b) for a,b in O] for x,y in C]
new=[W('ledge-t86552',[(917,1059),(919,1051),(922,1049),(925,1046)]),
 W('ledge-t329bf',[(1109,995),(1111,987),(1114,985),(1117,982)]),
 W('ledge-tb9dca',[(1173,1059),(1175,1051),(1178,1049),(1181,1046)]),
 W('ledge-1',[(981,1102),(986,1100),(992,1101),(1000,1107),(1007,1111),(1009,1117),(1009,1123),(1005,1129),(1001,1136),(994,1146),(992,1151)])]
new+=[W(f'wall-{i+2}',p,' Z') for i,p in enumerate(P)]
m=re.search(r'(<path id="floor-1"[^>]*? d="[^"]*)("/>)',s)
s=s.replace(m[0],m[1]+' '+' '.join(ps(p)+' Z' for p in P)+m[2])
i=s.index('</g>',s.index('<g id="caves"')); s=s[:i]+'\n'.join(new)+'\n'+s[i:]
n=s.replace('id="wall-1" class="rm-s-wall"','id="wall-1" class="rm-s-water_edge"');assert n!=s
open(f,'w').write(n)
