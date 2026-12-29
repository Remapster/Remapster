import re,json
p='out/decor.svg'; s=open(p).read()
F={'west':['974,1098 989,1098 1008,1102','975,1103 989,1103 1005,1107','975,1108 988,1109 1003,1113','972,1112 986,1114 1001,1118','971,1116 984,1119 999,1123'],
'east':['1101,1098 1117,1098 1136,1102','1101,1103 1117,1103 1133,1107','1100,1108 1116,1109 1131,1113','1099,1112 1114,1114 1130,1118','1099,1116 1112,1119 1127,1123'],
'south':['1099,1189 1112,1186 1127,1181','1099,1193 1113,1191 1129,1186','1100,1197 1114,1196 1131,1191','1101,1202 1116,1201 1133,1196','1102,1207 1117,1206 1135,1201']}
for k,v in F.items():
    for i,l in enumerate(v,1):
        s,n=re.subn(rf'(id="stair-{k}-{i}"[^>]* d=")[^"]*',lambda m:m[1]+'M'+' L'.join(l.split()),s); assert n==1
open(p,'w').write(s)
H=[("one-way-drops",["reviewer"],"Both wings end about 8 to 10 yalm above the hall, so each ledge has a red arrow from the wing down to the hall (E-09). The walkable data runs up to both lips with no step over 1 yalm in the middle, but nothing here proves that the game lets people walk off. The game map shows only the lines. If the drop is not possible, take out drop-west and drop-east.",[944,970,1106,1012]),
("rock-steps",["reviewer"],"Three slopes have bands of rock across the climb in the texture, so they are drawn as stairs (F-08), five lines each, evened out. The heights rise smoothly there and the game map shows no stairs: rough rock steps, not a built flight.",[970,1096,1138,1208]),
("ponds",["reviewer"],"The three green patches of the game map are drawn as ponds in the true shape of the chambers, so they are larger than and a little beside the patches. The cut-off rock pillars in two of them are left out, as on the game map.",[896,1088,1088,1252]),
("shallow-pools",["reviewer"],"The four shallow pools on the ways, at (996, 876), (1044, 852), (944, 1048) and (1108, 1068), are left out on purpose: the game map shows plain ground there and the floor runs on.",[930,840,1136,1078]),
("no-labels",["reviewer"],"The map has no labels on purpose: the game map prints only its title, and the brief lists no exit or named place.",None)]
o=[]
for i,f,t,b in H:
    e={"id":i,"for":f,"text":t}
    if b:e["applies_to"]={"box":b}
    o.append(e)
json.dump(o,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Decorator, map 86/14, round r0

There were no remarks and no findings.

- **Water:** three ponds (west, north, south), each with a thin edge where it meets the floor. The four shallow pools on the ways are left out, as on the game map.
- **Stairs:** rock steps on the three slopes of the south caves.
- **One-way arrows:** one at each wing's ledge, down to the main hall.
- **Labels:** none. The game map prints only the title, and there are no exits.

## Unsure

- Whether people can really drop from the wings into the hall. The floor reaches the lip, but this is not proved in the game.
- Whether the rock bands on the slopes should count as stairs. The texture shows lines across the climb; the heights are smooth.
''')
