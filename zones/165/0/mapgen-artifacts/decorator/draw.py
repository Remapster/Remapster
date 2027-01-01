p='out/decor.svg'; s=open(p).read()
def st(id,xs,y): 
    return ['<path id="%s-%d" data-layer="stairs" class="rm-s-stair" d="M%d,%d L%d,%d"/>'%(id,i+1,x,y(x),x,2048-y(x)) for i,x in enumerate(xs)]
flat=lambda x:1009
up=lambda x:1008 if (x<676 or x>1356) else 1009
br=lambda id,x,y:'<circle id="%s" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="%d" cy="%d" r="4"/>'%(id,x,y)
emblem=('M968,1010 A43,43 0 0 1 1028,977 L1010,978 Q1001,979 999,985 L1002,993 A31,31 0 0 1 1030,993 L1035,991 L1036,1001 '
 'A31,31 0 0 1 1047,1020 L1060,1020 Q1060,1003 1051,990 A38,38 0 0 1 1051,1058 Q1060,1045 1060,1028 L1047,1028 '
 'A31,31 0 0 1 1036,1047 L1035,1057 L1030,1055 A31,31 0 0 1 1004,1054 L999,1062 Q1002,1069 1010,1070 L1028,1071 '
 'A43,43 0 0 1 968,1038 Q975,1054 989,1060 L996,1052 L996,1047 A31,31 0 0 1 987,1035 L978,1024 L987,1013 '
 'A31,31 0 0 1 996,1001 L994,994 L988,988 Q975,995 968,1010 Z')
arena=st('stair-west-low',range(730,761,5),flat)+st('stair-west-high',range(668,681,4),up)
arena+=st('stair-east-low',range(1272,1303,5),flat)+st('stair-east-high',range(1352,1365,4),up)
arena+=['<path id="emblem" data-layer="decorations" class="rm-s-detail" d="%s"/>'%emblem]
arena+=['<circle id="emblem-ring" data-layer="decorations" class="rm-s-detail" cx="1016" cy="1024" r="16"/>','<circle id="emblem-disc" data-layer="decorations" class="rm-s-detail" cx="1016" cy="1024" r="7"/>']
g={'arena':arena,'west-hall':[br('brazier-west-1',565,1001),br('brazier-west-2',565,1047)],
'east-hall':[br('brazier-east-1',1467,1001),br('brazier-east-2',1467,1047)]}
import re
for k,v in g.items():
    s=re.sub(r'(<g id="%s"[^>]*>\n).*?(</g>)'%k,lambda m:m[1]+'\n'.join(v)+'\n'+m[2],s,flags=re.S)
open(p,'w').write(s)
