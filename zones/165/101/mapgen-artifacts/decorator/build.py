import json,re
p='out/decor.svg'; s=open('decor.svg').read()
# emblem: runs between the cusps (tips), traced from the texture; smooth inside a run
runs=[
[(750,1024),(766,1013),(774,990),(785,974),(780,955),(769,950),(757,956),(748,972),(738,996)],
[(738,996),(733,980),(736,960),(748,941),(768,925),(790,915),(818,912),(836,918),(849,931)],
[(849,931),(820,930),(797,935),(792,945),(801,962),(825,960),(850,962),(866,957)],
[(866,957),(868,975),(880,990),(886,1006),(894,1016),(908,1017),(920,1010),(920,996),(912,980),(894,959)],
[(894,959),(910,962),(925,975),(936,995),(941,1022),(938,1050),(927,1072),(898,1089)],
[(898,1089),(910,1070),(918,1052),(919,1040),(909,1032),(895,1032),(888,1042),(881,1058),(868,1073),(866,1091)],
[(866,1091),(850,1085),(825,1087),(801,1086),(792,1096),(793,1111),(812,1118),(832,1118),(849,1114)],
[(849,1114),(836,1127),(812,1134),(788,1132),(762,1119),(742,1098),(733,1077),(736,1051)],
[(736,1051),(748,1075),(758,1090),(770,1096),(782,1087),(786,1074),(774,1050),(766,1035),(750,1024)]]
d='M750,1024'
for r in runs:
    q=[r[0]]+r+[r[-1]]
    for i in range(1,len(q)-2):
        a,b,c,e=q[i-1:i+3]
        d+=' C%d,%d %d,%d %d,%d'%(round(b[0]+(c[0]-a[0])/6),round(b[1]+(c[1]-a[1])/6),round(c[0]-(e[0]-b[0])/6),round(c[1]-(e[1]-b[1])/6),*c)
d+=' Z'
def fire(i,x,y,r=9):
    return [f'<circle id="brazier-{i}" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="{r}"/>',
            f'<circle id="brazier-{i}-bowl" data-layer="decorations" class="rm-s-detail" cx="{x}" cy="{y}" r="{r-5}"/>']
def stair(i,ds): return [f'<path id="{i}-{n+1}" class="rm-s-stair" data-layer="stairs" d="{x}"/>' for n,x in enumerate(ds)]
west=['<path id="dais" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M416,989 L437,989 L451,1008 L451,1040 L437,1059 L416,1059 L402,1040 L402,1008 Z"/>',
 '<path id="dais-top" data-layer="landmarks" class="rm-s-detail" d="M419,996 L434,996 L445,1011 L445,1037 L434,1052 L419,1052 L408,1037 L408,1011 Z"/>',
 '<path id="dais-spikes" data-layer="landmarks" class="rm-s-decoration" d="M416,989 L412,977 M437,989 L441,977 M451,1008 L461,1003 M451,1040 L461,1045 M437,1059 L441,1071 M416,1059 L412,1071 M402,1040 L392,1045 M402,1008 L392,1003"/>']
for n,(x,y) in enumerate([(499,980),(486,998),(504,1011),(504,1037),(486,1050),(499,1068)],1):
    west.append(f'<rect id="pillar-{n}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" x="{x-4}" y="{y-4}" width="8" height="8"/>')
west+=fire(1,610,971,8)+fire(2,610,1077,8)
throne=stair('stairs-hall',[f'M{x+9},997 L{x},1006 L{x},1042 L{x+9},1051' for x in range(611,692,5)])
throne+=['<path id="stairs-hall-cheek-n" data-layer="decorations" class="rm-s-decoration" d="M624,997 L700,997 L700,989"/>',
 '<path id="stairs-hall-cheek-s" data-layer="decorations" class="rm-s-decoration" d="M624,1051 L700,1051 L700,1059"/>',
 f'<path id="emblem" data-layer="decorations" class="rm-s-detail" d="{d}"/>',
 '<circle id="emblem-ring" data-layer="decorations" class="rm-s-detail" cx="827" cy="1024" r="37"/>',
 '<circle id="emblem-heart" data-layer="decorations" class="rm-s-detail" cx="827" cy="1024" r="17"/>']
throne+=fire(3,971,980)+fire(4,971,1068)
ter=fire(5,1038,976)+fire(6,1038,1072)
ter+=stair('stairs-bridge-w',[f'M{x},990 L{x},1058' for x in range(1262,1290,5)])
ter+=stair('stairs-bridge-e',[f'M{x},990 L{x},1058' for x in range(1400,1466,5)])
for g,els in(('west-hall',west),('throne-room',throne),('terrace',ter)):
    s,n=re.subn(r'(<g id="%s"[^>]*>\n)'%g,lambda m:m[1]+'\n'.join(els)+'\n',s); assert n==1
open(p,'w').write(s)
H=[
{"id":"no-names","for":["reviewer"],"text":"labels.json is empty on purpose: there is no game map, and neither the brief nor the data names an area or an exit (N-01, N-02, T-06).","applies_to":{"box":[368,848,1676,1200]}},
{"id":"emblem","for":["reviewer"],"text":"The curved figure with two rings is the red emblem in the floor of the throne room, simplified from the texture map. It lies flat, people walk over it: thin detail lines and no fill, no ledge.","applies_to":{"box":[731,911,942,1135]}},
{"id":"stairs-cheeks","for":["reviewer"],"text":"The thin lines beside the hall stairs are the inner edges of their two sloping side walls, about 8 px thick; the ledges at y 989 and y 1059 are the outer edges. The treads bend east at both ends, as in the texture map.","applies_to":{"box":[608,986,704,1062]}},
{"id":"towers-left-out","for":["reviewer"],"text":"The two towers north and south of the east end and the spikes on the parapet are not drawn: they stand outside the floor on bare paper, and nothing is invented round an arena (T-06). The red ornament on the west wall hangs above the floor and is left out too.","applies_to":{"box":[1180,704,1676,1342]}}]
json.dump(H,open('out/handoff.json','w'),indent=1)
