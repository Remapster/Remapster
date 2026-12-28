import re,json
W='M772,1050 L777,1055 L789,1053 L794,1046 L794,1038 L787,1028 L790,1008 L793,1002 L806,998 L823,977 L832,972 L837,967 L842,953 L848,950 L862,945 L866,945 L886,953 L889,965 L895,972 L911,980 L916,979 L917,977 L914,972 L905,966 L903,957 L897,948 L875,940 L866,931 L855,931 L845,933 L826,950 L824,964 L813,970 L813,976 L803,984 L791,986 L773,1005 L770,1015 L771,1034 L773,1043 Z'
E='M1104,983 L1108,993 L1115,999 L1124,1000 L1129,1010 L1138,1012 L1144,1021 L1143,1028 L1133,1030 L1128,1035 L1128,1040 L1124,1047 L1124,1065 L1128,1072 L1128,1078 L1133,1082 L1143,1084 L1145,1094 L1151,1100 L1167,1108 L1172,1107 L1173,1104 L1171,1101 L1161,1094 L1159,1085 L1153,1078 L1146,1077 L1141,1074 L1131,1061 L1131,1053 L1138,1041 L1145,1035 L1153,1034 L1159,1027 L1158,1018 L1137,1001 L1132,992 L1126,986 L1114,983 L1109,975 L1104,971 L1101,972 L1100,977 Z'
p='out/drawing.svg'; t=open(p).read()
m=re.search(r'<path id="floor-1"[^>]*>',t); s=m.group(0); assert W not in s
n=re.sub(r' d="([^"]*)"',lambda q:f' fill-rule="evenodd" d="{q[1]} {W} {E}"',s) if 'fill-rule' not in s else re.sub(r' d="([^"]*)"',lambda q:f' d="{q[1]} {W} {E}"',s)
open(p,'w').write(t.replace(s,n))
H=[e for e in json.load(open('out/handoff.json')) if e['id']!='streams']
for i,d,b in (('stream-west-cut',W,[769,930,918,1056]),('stream-east-cut',E,[1099,970,1174,1109])):
    H.append({'id':i,'for':['decorator','reviewer'],'text':f'The stream bed is cut out of floor-1. The outlines in streams-need-floor-cut did not reach the cartographer, so this one was measured from the heights: the bed under -18.4 yalm, which follows the dark ground in the texture. If the water stops short of it, paper shows at the edge: draw the water to this outline or a little past it. {d}','applies_to':{'box':b}})
json.dump(H,open('out/handoff.json','w'),indent=1)
txt='floor-1 has a hole for each stream, with no line along it, and floor-2 and floor-3 stay whole. The outlines in streams-need-floor-cut are not in my sandbox. I measured the beds from the heights instead, the ground under -18.4 yalm, which fits the dark beds in the texture. So the holes may not match the drawn water exactly. My outlines are in the handoffs stream-west-cut and stream-east-cut; please check the edges on the finished map.'
json.dump([{'id':k,'reply':'partly','text':x,'changed':['floor-1']} for k,x in (('F010',txt),('F011','The same cut as for F010. '+txt))],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('# Mamook 65/3, r1\n\n## Findings of this round','''# Mamook 65/3, r2

## Findings of this round
- F010 and F011, partly: both streams are cut out of floor-1. The decorator's outlines did not reach me, so I measured the beds from the heights and the texture. The holes may differ from the drawn water by a little.

## Findings of r1''')
r=r.replace('- Stream beds, tree trunks','- Tree trunks').replace('- Whether the stream beds should be water. They are plain floor now.','- Whether the holes for the streams fit the drawn water at every edge. I do not see the water here.')
open('out/report.md','w').write(r)
