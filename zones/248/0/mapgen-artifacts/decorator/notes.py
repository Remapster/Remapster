import json
p='out/handoff.json'; h=json.load(open(p,encoding='utf-8'))
for e in h:
    if e['id']=='guild-houses-one-shape': e['applies_to']['box']=[951,1095,1100,1204]
    if e['id']=='leaders-cross-cliffs': e['text']+=" For the Sea Travel Agency the report names the ship too: it measures the stencil's square, and the drawn hull lies well south of the leader."
h+= [{"id":"house-porches","for":["reviewer"],"applies_to":{"box":b},"meant":True,
 "text":"Remark house-porches: the porch of "+n+" is part of the gold outline, at the corners the remark gives. It covers the door on purpose, as a gold shape shows no door (R-06); svgq.py reach calls that a closed way."} for n,b in []]
for i,n,b in [("guild-west","the Fishermen's Guild",[949,1119,959,1135]),("guild-east","the Weavers' Guild",[1092,1119,1102,1135]),("inn","the inn",[1209,1129,1226,1139]),("mayor","the Mayor's Residence",[826,1135,844,1153])]:
    h.append({"id":"house-porches-"+i,"for":["reviewer"],"applies_to":{"box":b},"meant":True,
     "text":"Remark house-porches: the porch of "+n+" is part of the gold outline, at the corners the remark gives. It covers the door on purpose, as a gold shape shows no door (R-06); svgq.py reach calls that a closed way."})
h.append({"id":"exits-without-name","for":["reviewer","editor"],"applies_to":{"box":[1040,912,1072,944]},
 "text":"The brief lists two exits without a zone line, both set by hand and not exact: Walk of Echoes at (1056,928), on the floor inside the Main Gate, and Mhaura at (1226,1263), which lies on no floor or boat of the map. Neither has a name on the map. The guide asks for a small name at a teleport to another zone, so Walk of Echoes may want one. It is outside this ticket and was not added: please decide."})
json.dump(h,open(p,'w',encoding='utf-8'),indent=2,ensure_ascii=False)
open('out/report.md','w',encoding='utf-8').write("""# Selbina, decorator, round r0

## Remark house-porches
Done. Each of the four gold houses has its porch, in one outline with the house and with no line between, at the corners the remark gives:
- the two guild houses: on the west wall and on the east wall;
- the inn: on the south wall;
- the Mayor's Residence: on the north-east wall, turned with the house.

The game map shows a porch at each of these places. Nothing else about the houses changed.

## Remark gold-buildings
Still followed: the gold buildings are as before, but for the porches.

## Remark ships
Still followed: the ferry lies at its dock as it was, with its mark and in its true size. Nothing was changed there.

## Checks
I looked at the preview of the whole map, and of the four houses beside the game map. All names are clear, and no fill lies on a wall. The sea, the stairs, the palms and the names are as they were.

## Unsure
- Walk of Echoes (at 1056,928, inside the Main Gate) and Mhaura (by the ferry) are in the list of exits but have no name on the map. Walk of Echoes may want a small one by the newer rule for teleports. The place given for Mhaura lies on no floor or boat. Both are outside this ticket, so I added nothing and asked in the handoff.
- The leaders of the two guilds still cross more lines than N-11 allows. The cliffs lie between the names and the houses, and the game map does the same.
- The small shed in the west follows the game map, which has it square and on the cliff line; the texture map shows it turned and a little farther east.
""")
