import json
p='out/drawing.svg'; s=open(p,encoding='utf-8',newline='').read()
for a,b in [
 ('M1158,883 L1160,885 L1161,888 L1160,891 L1158,893 L1156,891 L1155,888 L1156,885 Z','M1157,884 L1160,884 L1161,887 L1161,890 L1159,892 L1157,892 L1155,890 L1155,886 Z'),
 ('M1062,1044 L1064,1045 L1065,1048 L1064,1051 L1062,1053 L1060,1051 L1059,1048 L1060,1045 Z','M1061,1044 L1064,1044 L1065,1047 L1065,1050 L1063,1052 L1061,1052 L1059,1050 L1059,1046 Z')]:
    assert s.count(a)==2,(a,s.count(a)); s=s.replace(a,b)
open(p,'w',encoding='utf-8',newline='').write(s)

p='out/handoff.json'; h=json.load(open(p,encoding='utf-8'))
i=next(k for k,e in enumerate(h) if e['id']=='east-passage-ledges')
h[i]['text']=("ledge-5 near (1090, 944) and ledge-6 near (1088, 976) are meant: two rock steps of about 2 to 4 yalm that cross the whole way from cliff to cliff, high side north, low side south. "
 "People drop south over each and cannot walk back up there. Each asks for a one-way arrow pointing south (E-09). They are about 46 to 49 degrees steep, near the limit of what people can walk, and nobody has tried them in the game.")
h[i]['meant']=True
h.insert(i+1,{"applies_to":{"box":[1076,903,1346,1080]},"for":["decorator","reviewer"],"id":"valley-exit-cut-off","meant":True,
 "text":"reach reports the north exit to the Valley of Sorrows (z354) as cut off, because it counts both ledges as shut. People get in from the north over ledge-5 and out to the south over ledge-6. See east-passage-ledges."})
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)

p='out/report.md'; r=open(p,encoding='utf-8').read()
def one(a,b):
    global r
    assert r.count(a)==1,a; r=r.replace(a,b)
one('# Cape Teriggan, 113/0\n','''# Cape Teriggan, 113/0

## Run of 2026-12-31, round r0

- F007: fixed. ledge-5 and ledge-6 now run on to the east cliff. The texture and the 3D view show the rock going all the way across, so the openings I had left are gone.
- F006: fixed. The three rocks wall-3, wall-17 and wall-18 are small rounded outlines on their rocks in the texture, and the holes in the floor follow them.
- Nothing else in the drawing changed. The change on master is in the decorator's feedback and asks nothing of the walls or floors.
''')
one('## Round r1','## Run of 2026-12-27, round r1'); one('## Round r0','## Run of 2026-12-27, round r0')
a=r.index('- Four small rocks close'); b=r.index('\n',a)
r=r[:a]+'- The small rock near (1000, 1079) stands about 2 px off its true place, so that a gap shows between rock and wall; F006 lets it stay. One rock at (920, 826), nearly touching the cliff, is left out.'+r[b:]
a=r.index('- The two ledges at the mouth'); b=r.index('\n',a)
r=r[:a]+'- The two ledges at the mouth of the east passage, near (1090, 944) and (1088, 976). At 46 to 49 degrees they are near the limit of what people can walk. As drawn, people reach the north exit to the Valley of Sorrows only by dropping south over the first, and leave it for the field only by dropping south over the second. Somebody should try both in the game.'+r[b:]
open(p,'w',encoding='utf-8').write(r)

json.dump([
 {"id":"F007","reply":"fixed","text":"ledge-5 now runs along y 944 to the east cliff at (1098, 944), ledge-6 by (1094, 978) to the cliff's corner at (1097, 981). The texture and both 3D views show the rock going right across. reach then calls exit z354 cut off, so the handoff says that both ledges are meant (east-passage-ledges, valley-exit-cut-off). Nobody has tried the drops in the game.","changed":["ledge-5","ledge-6"]},
 {"id":"F006","reply":"fixed","text":"Each outline now lies on its rock in the texture, small and rounded, with the hole in the floor: wall-18 at (1059, 1044) to (1065, 1052), wall-3 at (899, 660) to (905, 668), wall-17 at (1155, 884) to (1161, 892). A gap to the cliff stays open beside each in the preview. wall-21 is unchanged.","changed":["wall-18","wall-3","wall-17","floor-1","floor-2"]}],
 open('out/replies.json','w',encoding='utf-8'),indent=2)
