import json,re,math
d=open('out/drawing.svg').read()
huts=[];pal=None
for i,p in re.findall(r'<path id="(wall-510(?:[6-9]\d))"[^>]* d="([^"]+)"',d):
    if int(i[5:])<51061: continue
    c=[tuple(map(int,q)) for q in re.findall(r'(\d+),(\d+)',p)]
    if p.endswith('Z'): huts.append((i,c))
    else: pal=i
print(len(huts),pal)
H=[h for h in json.load(open('out/handoff.json')) if h['id']!='huts' and not h['id'].startswith(('tent-','palisade'))]
H.append({"id":"palisade","for":["decorator","reviewer"],"text":"A palisade about 3 yalm high closes the way west of the crossing, from cliff to cliff. All floor west of it is cut off from the crossing on purpose. A plank leads up to it from the west, near (759,1126) to (786,1122), so people can get over it eastwards only.","applies_to":{"box":[477,1049,786,1316]},"meant":True})
for n,(i,c) in enumerate(huts,1):
    x=[a for a,_ in c];y=[b for _,b in c]
    H.append({"id":f"tent-{n}","for":["reviewer"],"text":"A closed tent that stands on the ground: a plain outline with floor inside, which nobody can enter.","applies_to":{"box":[min(x)-2,min(y)-2,max(x)+2,max(y)+2]},"meant":True})
H.append({"id":"stone-well","for":["decorator"],"text":"A round stone well with a winch stands in the south camp at (907,1179). It is under 9 square yalms, so I drew no line for it. It could be a landmark; the game map does not show it.","applies_to":{"box":[901,1173,913,1185]}})
json.dump(H,open('out/handoff.json','w'),indent=1)
json.dump([
{"id":"F001","reply":"fixed","text":"Right, I had missed it. One built line now runs from wall-946 at (779,1110) by (783,1121) to wall-t65635.1 at (783,1132), on a point of each wall. The floor goes on under it on both sides. The handoff palisade tells reach that the way is meant to be closed, and tells the decorator about the plank.","changed":[pal]},
{"id":"F003","reply":"fixed","text":"Right: they are closed tents on the ground, and my handoff huts was wrong, so I took it out. All 25 you list have a straight outline of four corners, about 9 by 16 px, turned as in the texture; the floor is unchanged. In the two pairs I made the tents 1 or 2 px smaller so that their lines stay apart. I added one you do not list, at (1428,1230): the 3D view shows the same tent, but walkable.geojson has floor right through it. If you want only what blocks people, take out the last id.","changed":[i for i,_ in huts]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("# Report, map 149/0 (Davoi), round r0\n\nThere were no findings and no feedback.\n","""# Report, map 149/0 (Davoi), round r1

## This round
- F001: drew the palisade across the way west of the crossing, from cliff to cliff.
- F003: drew the 25 tents of the camps as straight outlines, and one more at (1428,1230) that the walkable floor runs through.
""").replace(", lines round the raised hut floors","")
r=r.replace("those are mostly the abbey, hut floors, bridge posts","those are mostly the abbey, bridge posts")
r=r.replace("## Unsure\n","## Unsure\n- Whether the tent at (1428,1230) should have a line: it looks solid, but the data lets people walk through it.\n")
open('out/report.md','w').write(r)
