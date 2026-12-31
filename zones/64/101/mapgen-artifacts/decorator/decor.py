import subprocess
def add(area,xml): 
    r=subprocess.run(['./mgpy','svgq.py','add',area,xml],capture_output=True,text=True)
    if r.returncode: print(xml,r.stdout,r.stderr)
L='data-layer="landmarks"'; D='data-layer="decorations"'
def tower(area,i,x,y,R,r):
    add(area,f'<circle id="{i}" {L} class="rm-f-paper rm-s-building" cx="{x}" cy="{y}" r="{R}"/>')
    add(area,f'<circle id="{i}-inner" {L} class="rm-s-detail" cx="{x}" cy="{y}" r="{r}"/>')
for i,x,y in [('nw',1057,960),('ne',1186,960),('sw',1057,1088),('se',1186,1088)]: tower('arena',f'tower-{i}',x,y,18,11)
for a,ys in (('north-platform',(780,883)),('south-platform',(1165,1267))):
    for y,n in zip(ys,'ab'):
        for x,s in ((1070,'w'),(1172,'e')): tower(a,f'tower-{a[0]}-{n}{s}',x,y,13,7)
for a,y in (('north-platform',832),('south-platform',1216)):
    add(a,f'<circle id="ring-{a[0]}" {D} class="rm-s-detail" cx="1122" cy="{y}" r="18"/>')
for n,(x,y) in enumerate([(1104,968),(1139,968),(1085,980),(1161,985),(1071,999),(1071,1049),(1086,1064),(1160,1063),(1104,1078),(1139,1078)],1):
    add('arena',f'<circle id="post-{n}" {D} class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="3"/>')
for n,(x,y) in enumerate([(922,1002),(922,1049)],1):
    add('bridge-hall',f'<circle id="hall-post-{n}" {D} class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="3"/>')
# gong
add('arena',f'<path id="gong-dais" {D} class="rm-s-detail" d="M1175,1003 L1163,1007 L1154,1016 L1152,1024 L1155,1032 L1163,1040 L1174,1045"/>')
add('arena',f'<path id="gong" {L} class="rm-s-building" d="M1174,1016 L1174,1032"/>')
for n,y in ((1,1011),(2,1037)): add('arena',f'<circle id="gong-post-{n}" {L} class="rm-f-paper rm-s-building" cx="1174" cy="{y}" r="3"/>')
# paving
P=['M1112,994 L1114,989 L1121,987 L1129,989 L1132,994 L1121,992 Z','M1112,1054 L1121,1056 L1132,1054 L1129,1059 L1121,1061 L1114,1059 Z','M1092,1013 L1087,1016 L1085,1024 L1087,1032 L1092,1035 L1090,1024 Z',
'M1121,1012 L1125,1020 L1133,1024 L1125,1028 L1121,1036 L1117,1028 L1109,1024 L1117,1020 Z']
for n,d in enumerate(P,1): add('arena',f'<path id="paving-{n}" {D} class="rm-s-detail" d="{d}"/>')
