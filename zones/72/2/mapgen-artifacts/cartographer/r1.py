import re,json
p='out/drawing.svg'; s=open(p).read()
D={
'wall-t9e50b':'M928,988 L928,980 L963,980 L963,932 L971,932',
'wall-t3e85d':'M928,996 L928,1004 L963,1004 L963,1053 L1012,1053 L1012,1088 L1020,1088',
'wall-t61136':'M1028,1088 L1036,1088 L1036,1053 L1085,1053 L1085,1004 L1117,1004 L1117,980 L1085,980 L1085,932 L1077,932',
'wall-tc94d1':'M1012,1088 L1012,1150 L1036,1150 L1036,1088',
'wall-td87b6':'M884,1027 L884,980 L928,980',
'wall-t7efe8':'M928,1004 L908,1004 L908,1027',
'wall-t2d97a':'M900,1027 L925,1027 L925,1085 L900,1085',
'wall-td0af5':'M867,1060 L867,1085 L892,1085',
'wall-t3bf22':'M892,1027 L867,1027 L867,1052',
'wall-t7d070':'M908,1085 L908,1155',
'wall-tdd6f2':'M884,1085 L884,1155',
'wall-t6c309':'M900,1155 L925,1155 L925,1213 L867,1213 L867,1188',
'wall-te9d8d':'M892,1155 L867,1155 L867,1180',
'wall-t94d8a':'M820,1091 L820,1044 L867,1044',
'wall-tf3ee9':'M867,1068 L844,1068 L844,1091',
'wall-tdfa47':'M836,1091 L861,1091 L861,1149 L836,1149',
'wall-t26822':'M828,1091 L803,1091 L803,1149 L828,1149',
'wall-t6d02e':'M820,1149 L820,1196 L867,1196',
'wall-taf0db':'M844,1149 L844,1172 L867,1172',
}
C1='M993,920 L993,923 L996,925 L999,923 L999,920 L996,918 Z'
C2='M1052,918 L1049,920 L1049,923 L1052,925 L1055,923 L1055,920 Z'
def setd(s,i,d):
    s,n=re.subn(r'(id="%s"[^>]* d=")[^"]*'%i,lambda m:m[1]+d,s); assert n==1,i; return s
for i,d in D.items(): s=setd(s,i,d)
F={'great-hall':'M963,932 L1005,932 L1005,921 A19,19 0 0 1 1043,921 L1043,932 L1085,932 L1085,980 L1117,980 L1117,1004 L1085,1004 L1085,1053 L1036,1053 L1036,1088 L1012,1088 L1012,1053 L963,1053 L963,1004 L928,1004 L928,980 L963,980 Z',
'south-stairs':'M1012,1088 L1036,1088 L1036,1150 L1012,1150 Z',
'northwest-bend':'M884,980 L928,980 L928,1004 L908,1004 L908,1027 L884,1027 Z',
'north-chamber':'M867,1027 L925,1027 L925,1085 L867,1085 Z',
'middle-corridor':'M884,1085 L908,1085 L908,1155 L884,1155 Z',
'south-chamber':'M867,1155 L925,1155 L925,1213 L867,1213 Z',
'upper-west-bend':'M820,1044 L867,1044 L867,1068 L844,1068 L844,1091 L820,1091 Z',
'west-chamber':'M803,1091 L861,1091 L861,1149 L803,1149 Z',
'lower-west-bend':'M820,1149 L844,1149 L844,1172 L867,1172 L867,1196 L820,1196 Z'}
for g,d in F.items():
    s,n=re.subn(r'(<g id="%s"[^>]*>\s*<path id="floor-\d+"[^>]* d=")[^"]*'%g,lambda m:m[1]+d,s); assert n==1,g
s,n=re.subn(r'(<g id="north-end"[^>]*>\s*<path id="floor-\d+"[^>]* d="[^"]*)"([^>]*)',lambda m:m[1]+' '+C1+' '+C2+'" fill-rule="evenodd"'+m[2],s); assert n==1
i=s.index('</g>',s.index('<g id="north-end"'))
s=s[:i]+''.join('<path id="%s" class="rm-s-wall_built" data-layer="walls" d="%s"/>\n'%x for x in(('wall-tde62f',C1),('wall-t62f72',C2)))+s[i:]
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='north-ledge': e['text']='The line along y 932 and round the platform of the northern basin is a ledge, a sheer drop of about 4.4 yalms that the game map does not draw. No stairs or ramp lead back up in the data, so it needs the one-way arrow F003 asks for.'
    if e['id']=='narrow-doorways': e['text']='Each doorway between halls, bends and chambers is a gap in one wall line, 8 px between line ends (about 4 yalms of clear way, R-06). In the data the wall is about 5 px thick: the chambers keep their true size, and the corridors and bends run on up to 5 px to meet them (F007).'
h.append({"id":"court-columns","for":["decorator","reviewer"],"text":"The two columns on the low floor are walls in the drawing now, wall-tde62f and wall-t62f72 (F006). F001 asks the decorator for the same two columns: do not draw them a second time.","applies_to":{"box":[991,917,1057,927]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F006","reply":"fixed","text":"Both columns are drawn as small closed outlines on their traced lines, and the floor is cut out inside them. F001 asks the decorator for the same columns; the handoff says not to draw them twice.","changed":["wall-tde62f","wall-t62f72"]},
{"id":"F007","reply":"fixed","text":"Every doorway, all eight, is now a gap in one wall line, 8 px wide as before and on the same axis. The chambers keep their true size; the corridors and bends run on up to 5 px to meet them. The two doorways between corridors have the line at the door itself, x 928 and y 1088.","changed":[k for k in D]}
],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Report, map 72/2, round r1

- F006: fixed. The two columns in the low north end are drawn as closed outlines. The decorator has a finding for the same columns (F001); the handoff tells them not to draw a second pair.
- F007: fixed. All eight doorways are a gap in one wall line, as wide as before. The chambers keep their true size; corridors and bends are up to 5 px longer than in the data to meet them.

Still so from r0:
- Left out on purpose: column nooks and shallow wall niches (W-07), and everything outside the arches.
- Differs from the game map: a ledge at the north drop, true doorway widths, and the south stairs behind the south door.
- No shading heights were set.

Unsure:
- Whether players can open the south door. The data has walkable floor behind it, so the corridor is drawn at full strength.
- The other maps of the zone are not in this folder, so the match with them (Z-01) goes by the text of the findings only.
''')
