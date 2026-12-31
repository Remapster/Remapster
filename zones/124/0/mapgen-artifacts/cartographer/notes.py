import json
p='out/handoff.json'; h=json.load(open(p))
D=["decorator","reviewer"]
def get(i): return next(x for x in h if x['id']==i)
x=get('caves-trail'); assert 'Each ends in a pit (cave-pits).' in x['text']
x['text']=x['text'].replace('Each ends in a pit (cave-pits).','Each ends in a pond and has another at its west side (cave-ponds, side-pond-east, side-pond-south-east).')
h=[x for x in h if x['id'] not in ('dead-ends','cave-pits','cave-pit-south-east')]
fill="Fill it with the pond colour, rm-f-pond (S-03), up to the line; no arrow. "
ends=[('F-8',76,(751,1001,762,1011)),('E-9',77,(620,1135,632,1147)),('H-9',78,(969,1157,979,1169)),('I-11',79,(1103,1449,1114,1459)),('K-10',80,(1350,1292,1360,1304)),('K-10',81,(1452,1263,1464,1275))]
for c,n,b in ends:
    h.append({"id":f"pond-{n}","for":D,"applies_to":{"box":[b[0]-2,b[1]-2,b[2]+2,b[3]+2]},"text":f"Pond at the end of the tunnel in {c}, outline wall-{n} (hollows-with-water). "+fill+"This takes back the older entry dead-ends, which called it a dry pit: the data has deep water about 8 yalms down, which the 3D view does not show."})
h+=[
{"id":"cave-ponds","for":D,"applies_to":{"box":[1130,1072,1146,1087]},"text":"Pond at the end of the eastern cave in I-8, outline wall-242 (hollows-with-water). "+fill+"This takes back the older entry cave-pits, which called it a dry pit. The clearing's floor is cut out inside the line, though the ground above the cave goes on there. The south-eastern cave has the same: see cave-pond-south-east."},
{"id":"cave-pond-south-east","for":D,"applies_to":{"box":[1383,1379,1400,1395]},"text":"Pond at the end of the south-eastern cave in K-11, outline wall-240 (hollows-with-water). "+fill+"This takes back the older entry cave-pit-south-east. The solid line just west of it is the clearing's wall, above the cave; the cave runs on under it to the pond."},
{"id":"side-pond-east","for":D,"applies_to":{"box":[1151,1092,1163,1110]},"text":"New pond at the west side of the eastern cave in I-9, outline wall-245 (hollows-with-water). "+fill+"The clearing's floor is cut out inside it. The two small round outlines beside it (wall-65, wall-66) are holes, not ponds: leave them."},
{"id":"side-pond-south-east","for":D,"applies_to":{"box":[1311,1380,1323,1398]},"text":"New pond at the west side of the south-eastern cave in J-11, outline wall-246 (hollows-with-water). "+fill+"The clearing's floor is cut out inside it. The two small round outlines beside it (wall-67, wall-68) are holes, not ponds: leave them."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write("""# Yhoator Jungle, cartographer, r0 of the run of 2026-12-31, second run

There were no findings. I worked on the one new remark and left the rest of the drawing as it was.

## Remarks
- **hollows-with-water**: done.
  - The eight outlines at the ends of the tunnels and caves (wall-76 to wall-81, wall-240, wall-242) have no pit mark any more, so compose does not fill them brown. Their lines did not move.
  - Two new ponds: wall-245 in I-9, x 1153 to 1161, y 1094 to 1108, and wall-246 in J-11, x 1313 to 1321, y 1382 to 1396. That is 1 to 2 px larger than the water the remark gives. The dashed side and the paper floor of each cave end on the pond. The bulge of paper floor that stood there is gone.
  - The clearing's floor is cut out inside the two new ponds and inside wall-242, where it used to run on.
  - The four round holes stay as they were.
  - The handoff asks the decorator for the pond colour at each of the ten and takes back the older notes on dry pits.
- **tunnels-dashed**: only its wording changed (the ends are ponds now). The tunnels are as before.
- **temple-broken-stairs**, **h8-clearing-sides**: done in earlier runs, unchanged.

## Unsure
- I could not see the water. The 3D view shows a sunken, green-tinted hollow at both new places, which fits. Their size comes from the remark.
- The brief's table of hollows with water does not list the ponds in I-8, I-9 and at the side of the cave in J-11. I followed the remark.
- The new ponds stand 2 px from the nearest round hole, so the lines nearly touch.
- In an earlier run I took the tunnel mouths from the texture map and checked only a few in 3D.
- Whether people inside the eastern and southern temples can drop out over the ledges at their fronts comes from the data and was not tried in the game.

## Still open from before
- `svgq finish` still says NOT OK for two checks. Lint names the same four loose ends, all ledges that end in the open in the swamps and at H-8. Drops lists 588 places with no line beside walked floor (589 before). I did not go through that list.
- The south-western corridor of the south-eastern temple, ending at (1235, 1509), has no zone line in the data and is drawn closed.
""")
