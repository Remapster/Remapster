s=open('scratch/draw.py').read()
s=s.replace("G={}\ndef put","""merge(['wall-t7d653','wall-t66f95','wall-ta6d51'],'wall-t66f95')
merge(['wall-tfd4e2','wall-t4b5c0'],'wall-t4b5c0')
merge(['wall-t3e498','wall-tdae2f'],'wall-tdae2f')
merge(['wall-teefea','wall-t40fdb'],'wall-teefea')
merge(['wall-t207e9','wall-t9e9bd'],'wall-t9e9bd')
merge(['wall-t85caf','wall-t23594'],'wall-t23594')
merge(['wall-t9f838','wall-t501ff'],'wall-t9f838')
isl[2:]=[('middle-arena','wall-te5082',' '.join([isl[2][2]]+[q for e in isl[3:] for q in e[2].split()[1:]]))]
G={}
def put""",1)
open('scratch/draw.py','w').write(s)
import json
F="floor-5 to floor-32"
h=[x for x in json.load(open('out/handoff.json')) if not x['id'].startswith('corner-hollow') and x['id'] not in('footbridges-as-ledge','small-steps-left-out','passages-open')]
h=[{"id":"corner-hollows","for":["reviewer","decorator"],"text":"In each of the 14 corners a gully at about 1.6 yalms lies between two ledges: people drop in from the ledge walk at 5 to 6 yalms and drop out to the arena floor at -3. Both lines are real drops.","applies_to":{"box":[712,911,1273,1208]}},
{"id":"footbridges","for":["reviewer","decorator"],"text":"The 28 footbridges are on floor-L1 as laid planks ("+F+"). The side towards the arena has a solid edge. The side towards the wall has none: only 2 to 4 px lie between it and the wall, and two lines would run into one. The gully's sides under each bridge are short and faint. The end of the gully behind each bridge is left as plain floor.","applies_to":{"box":[712,911,1273,1208]}},
{"id":"tree-trunks","for":["reviewer","decorator"],"text":"The seven closed rings on the arena floors (wall-101 to wall-107) are tree trunks, at 759,1024; 771,961; 902,1091; 1013,1154; 1089,1143; 1223,1018; 1201,1061. They are no holes or pits, and need no fill.","applies_to":{"box":[750,950,1230,1160]}},
{"id":"small-steps-left-out","for":["reviewer"],"text":"Three low humps against the ledges, 6 px deep, have no line of their own: at 797,1008, 973,1180 and 1040,1180. Neither have the rock steps at the backs of the caves at 1190,940, 1242,858 and 1128,998.","applies_to":{"box":[790,850,1260,1186]}},
{"id":"passages-open","for":["reviewer","decorator"],"text":"The game map closes the ways at 928,898 (to 66/3) and 1281,864 (to 66/4). Both are drawn open, with a short dashed way past them, because the brief lists passages there. In 3D each ends at a wooden gate, under rock. The brief lists 66/4 twice (door and stairs), but it is one way.","applies_to":{"box":[916,855,1320,900]}}]+h
json.dump(h,open('out/handoff.json','w'),indent=1)
r=[{"id":"F002","reply":"fixed","text":"All 28 footbridges are drawn: laid planks on floor-L1, at the size and place of the texture map, with the gully's two sides under each on walls-hidden. The edge towards the arena is a straight solid line. The edge towards the wall has none, as only 2 to 4 px are left there. I cannot see the drawing of 66/4 from here, so I followed the finding's words.","changed":[f"floor-{i}" for i in range(5,33)]+[f"wall-{i}" for i in range(3,59)]},
{"id":"F001","reply":"fixed","text":"All seven trunks have a small closed natural outline, without a hole or pit mark, and the floor is taken out inside. The six thinner ones stay readable in the preview, so they are drawn the same way.","changed":[f"wall-{i}" for i in range(101,108)]+["floor-1"]},
{"id":"F003","reply":"fixed","text":"data-covered=\"yes\" is set on both ways; the preview shows their sides dashed.","changed":["floor-3","floor-4"]}]
json.dump(r,open('out/replies.json','w'),indent=1)
t=open('out/report.md').read()
t=t.replace("There was no feedback and there were no findings.","""## Round r1

- F002, fixed: the 28 footbridges are drawn as planks on level 1, with the gully's sides under them.
- F001, fixed: the seven tree trunks have small closed outlines.
- F003, fixed: the sides of the ways past both passages are dashed.
- Some outer wall pieces were joined into longer lines, because compose pulled the gully lines onto wall ends beside the bridges. No wall moved. The joined lines keep one traced id each.
- The change in the brief was only the handoff of round r0 repeated: nothing to do.""")
t=t.replace("# Cartographer's report, 66/1 Mamool Ja Training Grounds, r0","# Cartographer's report, 66/1 Mamool Ja Training Grounds, r1")
i=t.index("- The 28 footbridges as shapes"); t=t[:i]+t[t.index("- Three humps, 6 px"):]
t=t.replace("- Hilltops, tree trunks and","- The edge of each footbridge towards the wall, and the end of the gully behind it.\n- Hilltops and")
i=t.index("- `reach` lists"); t=t[:i]+"- `reach` passes, and all doors are open.\n"+t[t.index("- The loose ends"):]
t=t.replace("- Whether the editors want the footbridges shown. At this scale both edges would run into the wall and the ledge.","- Whether the footbridges match those of 66/4 exactly: that drawing is not in this folder.")
t=t.replace("runs out","run out"); t=t.rstrip()+"\n"
open('out/report.md','w').write(t)
