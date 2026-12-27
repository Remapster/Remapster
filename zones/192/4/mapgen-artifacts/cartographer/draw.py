import json
p='out/drawing.svg'; s=open(p).read()
s=s[:s.index('</defs>')+7]
W=lambda i,d:f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>'
F=lambda i,d,l='floor-L0':f'<path id="{i}" class="rm-f-floor_built" data-layer="{l}"'+(' fill-rule="evenodd"' if d.count('M')>1 else '')+f' d="{d}"/>'
R=lambda a,b,c,d:f'M{a},{b} L{c},{b} L{c},{d} L{a},{d} Z'
pil=[('wall-t33c3a',1000,872),('wall-t81b1a',1038,872),('wall-t218f9',1000,910),('wall-t3aa0e',1038,910)]
hall=[F('floor-1',"M976,784 L1008,784 L1008,816 L998,816 L998,848 L1050,848 L1050,816 L1040,816 L1040,784 L1072,784 L1072,816 L1062,816 L1062,848 L1072,848 L1072,858 L1098,858 L1098,842 L1117,842 L1117,886 L1098,886 L1098,870 L1072,870 L1072,922 L1098,922 L1098,906 L1117,906 L1117,950 L1098,950 L1098,934 L1072,934 L1072,944 L1062,944 L1062,960 L1050,960 L1050,944 L998,944 L998,960 L986,960 L986,944 L976,944 L976,934 L950,934 L950,950 L931,950 L931,906 L950,906 L950,922 L976,922 L976,870 L950,870 L950,886 L931,886 L931,842 L950,842 L950,858 L976,858 L976,848 L986,848 L986,816 L976,816 Z "+' '.join(R(x,y,x+10,y+10) for _,x,y in pil)),
W('wall-t9e41c',"M986,784 L976,784 L976,816 L986,816 L986,848 L976,848 L976,858 L945,858"),
W('wall-t67411',"M998,784 L1008,784 L1008,816 L998,816 L998,848 L1050,848 L1050,816 L1040,816 L1040,784 L1072,784 L1072,816 L1062,816 L1062,848 L1072,848 L1072,858 L1103,858"),
W('wall-tdb779',"M945,870 L976,870 L976,922 L945,922"),
W('wall-tad402',"M1103,870 L1072,870 L1072,922 L1103,922"),
W('wall-tcb63d',"M945,934 L976,934 L976,944 L986,944 L986,960"),
W('wall-t91f6f',"M1103,934 L1072,934 L1072,944 L1062,944 L1062,960"),
W('wall-t979f3',"M998,960 L998,944 L1050,944 L1050,960")]
hall+=[W(i,R(x,y,x+10,y+10)) for i,x,y in pil]
cells=[W('wall-t822a2',"M950,858 L950,842 L931,842 L931,886 L950,886 L950,870"),
W('wall-t1bcf6',"M931,858 L937,858 M931,870 L937,870"),
W('wall-tae1d1',"M950,922 L950,906 L931,906 L931,950 L950,950 L950,934"),
W('wall-tb7802',"M931,922 L937,922 M931,934 L937,934"),
W('wall-te83ba',"M1098,858 L1098,842 L1117,842 L1117,886 L1098,886 L1098,870"),
W('wall-t7178e',"M1117,858 L1111,858 M1117,870 L1111,870"),
W('wall-t3a7b6',"M1098,922 L1098,906 L1117,906 L1117,950 L1098,950 L1098,934"),
W('wall-t8a669',"M1117,922 L1111,922 M1117,934 L1111,934")]
tele=[F('floor-2',R(1050,784,1062,799),'floor-L1'),
W('ledge-t3b5c4',"M1050,784 L1050,799 L1052,799"),W('ledge-tc7482',"M1062,784 L1062,799 L1060,799")]
way=[F('floor-3',"M986,784 L986,730 L1050,730 L1050,688 L1062,688 L1062,742 L998,742 L998,784 Z"),
F('floor-4',"M1050,688 L1050,602 L1088,602 L1088,614 L1062,614 L1062,688 Z",'context').replace(' d=',' data-covered="no" d='),
W('wall-t51d43',"M986,784 L986,730 L1050,730 L1050,688"),W('wall-t0c9dc',"M998,784 L998,742 L1062,742 L1062,688")]
way+=[W('wall-1',"M986,784 L988,784"),W('wall-2',"M998,784 L996,784")]
sth=[F('floor-5',R(986,960,998,992),'context'),F('floor-6',R(1050,960,1062,992),'context')]
for i,n,g in [('rose-tower','Rose Tower',hall),('cells','Cells',cells),('teleporter-platform','Teleporter platform',tele),('way-down','Way down',way),('south-passages','South passages',sth)]:
    s+=f'\n<g id="{i}" data-name="{n}">\n'+'\n'.join(g)+'\n</g>'
open(p,'w').write(s+'\n</svg>\n')
H=lambda i,f,t,b:{"id":i,"for":f,"text":t,"applies_to":{"box":b}}
dr=["decorator","reviewer"]
json.dump([
H("way-down-past-exit",dr,"The way down to Toraimarai Canal is not on the game map; the data has it. The zone line z5cc lies across it at (1056, 688). The floor from there to the open edge at (1088, 608) is real floor of the data, drawn as the way past the exit, so it fades out at its end.",[984,600,1092,784]),
H("cells-are-floor",dr,"The eight cells behind the doors of the side corridors are floor with walls, not rooms: the game does not list them as rooms and its map draws them like the corridors. Each doorway is about 4 px deep in the data; cell and corridor share one wall line here, as two lines would run together.",[928,840,1120,952]),
H("hall-pillars-drawn",dr,"The four closed squares in the hall are solid pillars, about 6 yalm wide, from floor to ceiling. They are neither holes nor pits. The game map leaves them out.",[996,868,1052,924]),
H("teleporter-platform-drawn",dr,"A raised stone platform, top at 2.6 yalm, with a ledge on its sides and front. The gap in the front is its flight of steps, from about y 799 to 806, x 1053 to 1059: plain floor here, the stairs are the decorator's. It is no bridge, so it has no hidden walls.",[1040,784,1072,816]),
H("north-west-door",dr,"The door _5c9 in the north wall of the north-west chamber is an opening narrower than the way behind it. The game map shows this wall closed. The two short strokes beside the opening are meant.",[976,776,1008,792]),
],open('out/handoff.json','w'),indent=1)
