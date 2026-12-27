import re
B='rm-s-wall_built'
def P(s,close=False): return 'M'+' L'.join(s.split())+(' Z' if close else '')
def mir(s): return ' '.join(f"{2240-int(a)},{b}" for a,b in (p.split(',') for p in s.split()))
def wall(i,s,close=False): return f'<path id="{i}" class="{B}" data-layer="walls" d="{P(s,close)}"/>'
def floor(i,l,d,extra=''): return f'<path id="{i}" class="rm-f-floor_built" data-layer="{l}"{extra} d="{d}"/>'
half='1114,1229 1106,1234 1101,1242 1100,1248 1102,1257 1106,1262 1112,1266 1120,1268'
rnd=half+' '+' '.join(reversed(mir(half).split()[:-1]))
# outline of all the floor, clockwise from the exit
out=('1134,858 1190,858 1190,912 1200,912 1200,944 1168,944 1168,934 1072,934 1072,944 1062,944 1062,986 '
 '1107,986 1111,991 1117,986 1168,986 1168,976 1200,976 1200,1008 1168,1008 1168,998 1123,998 1120,1002 1126,1005 '
 '1126,1107 1120,1110 1123,1114 1168,1114 1168,1104 1200,1104 1200,1136 1168,1136 1168,1126 1117,1126 1111,1121 1107,1126 '
 '1062,1126 1062,1178 1104,1178 1104,1168 1136,1168 1136,1200 1126,1200 '
 +' '.join(reversed(rnd.split()))+' 1114,1200 1104,1200 1104,1190 986,1190 986,1178 1050,1178 1050,1126 '
 '1005,1126 1001,1121 995,1126 944,1126 944,1136 934,1136 934,1140 922,1140 922,1136 912,1136 912,1104 944,1104 944,1114 989,1114 992,1110 986,1107 '
 '986,1005 992,1002 989,998 944,998 944,1008 912,1008 912,976 922,976 922,972 934,972 934,976 944,976 944,986 995,986 1001,991 1005,986 '
 '1050,986 1050,944 1040,944 1040,912 1072,912 1072,922 1168,922 1168,912 1178,912 1178,870 1134,870')
sq=lambda x0,y0,x1,y1:f'{x0},{y0} {x1},{y0} {x1},{y1} {x0},{y1}'
block=sq(1024,1024,1088,1088)
pil={'wall-td542d':sq(1026,1000,1035,1010),'wall-te13ae':sq(1077,1000,1086,1010),'wall-ta1bfe':sq(1026,1102,1035,1112),'wall-t59a23':sq(1077,1102,1086,1112)}
main=' '.join([P(out,1),P(block,1)]+[P(s,1) for s in pil.values()])
def seg(a,b):  # part of the outline between two points
    L=out.split();i=L.index(a);j=L.index(b,i);return ' '.join(L[i:j+1])
ent=[floor('floor-2','context','M1134,858 L1134,870 L1102,870 L1102,858 Z',' data-covered="no"'),
 wall('wall-te36e8',seg('1134,858','1072,934')), wall('wall-t493d1',seg('1072,934','1062,986')),
 wall('wall-td5f16',seg('1072,922','1134,870'))]
hall=[floor('floor-1','floor-L0',main+'" fill-rule="evenodd'),
 floor('floor-3','context','M922,972 L934,972 L934,941 L922,941 Z',' data-covered="no"'),
 floor('floor-4','context','M922,1140 L934,1140 L934,1171 L922,1171 Z',' data-covered="no"'),
 wall('wall-t5e552',seg('1062,986','1107,1126')+' 1061,1126'),
 wall('wall-t18847','933,976 '+seg('944,976','1072,922')),
 wall('wall-t73f6a','923,1136 '+seg('912,1136','912,976')+' 923,976'),
 wall('wall-1','1051,1126 '+seg('1005,1126','944,1136')+' 933,1136'),
 wall('wall-tb1b82',block,1)]+[wall(i,s,1) for i,s in pil.items()]
for i,(x,a,b) in enumerate([(922,976,972),(934,976,972),(922,1136,1140),(934,1136,1140)],3): hall.append(wall(f'wall-{i}',f'{x},{a} {x},{b}'))
# platforms: open side at the steps
for i,(n,bx,fx,y) in enumerate([('t19460',917,926,987),('t71404',917,926,1115),('tb829a',1018,1009,1051),('t26fdc',1195,1186,987),('t9b028',1195,1186,1115),('t425ea',1094,1103,1051)],1):
    hall.append(floor(f'floor-{i+4}','floor-L1',P(sq(min(bx,fx),y,max(bx,fx),y+10),1)))
    hall.append(wall('ledge-'+n,f'{fx},{y} {bx},{y} {bx},{y+10} {fx},{y+10}'))
south=[wall('wall-2',seg('1062,1126','1126,1200')+' 1126,1229'),wall('wall-t7f202',rnd),
 wall('wall-tc1725',seg('1114,1229','1050,1126'))]
s=open('out/drawing.svg').read(); head=s[:s.index('</defs>')+7]
g=lambda i,n,L:f'<g id="{i}" data-name="{n}">\n'+'\n'.join(L)+'\n</g>\n'
open('out/drawing.svg','w').write(head+'\n'+g('great-hall','Great Hall',hall)+g('entrance','Entrance Stairs',ent)+g('south-wing','South Wing',south)+'</svg>\n')
