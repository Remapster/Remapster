import json
p='out/handoff.json';h=json.load(open(p))
h=[e for e in h if e['id'] not in('fountain-way','shells')]
for e in h:
    if e['id']=='ledge-gaps':
        e['text']="The ledges across the fields end in the open. Between their ends the bank is a ramp of about 6 yalms: the height map shows a smooth slope there with no sharp edge (W-05), looked at again for every gap on 2026-12-31. ledge-tf6445 is the exception and is closed, see partings-ledge. I put no slope line at the ramps: each would be only about 30 px long and look like a stray mark (H-03)."
B=["decorator","reviewer"]
h+=[
{"id":"partings-ledge","for":B,"meant":True,"applies_to":{"box":[490,1280,630,1465]},"text":"ledge-tf6445 runs from wall to wall on purpose (remark partings-ledge-closed), so the basin of Fountain of Partings and its exit z32a are cut off from the fields. People come in from Crawlers' Nest. This replaces what finding F001 asked for. stops.geojson has the whole ledge as a drop down to the north, out of the basin, with no way back: it needs one red arrow (E-09) pointing from the basin to the fields, for instance across the ledge at about (593, 1316). Its walls keep full strength, as an exit leads in (F-03)."},
{"id":"crystal-chains","for":B,"applies_to":{"box":[1328,775,1496,1370]},"text":"The middle lines of the four crystal ridges (remark crystal-chain-walls) are wall-13, wall-14, wall-15 and wall-16, from north to south. The remark calls them chain-wall-1 to chain-wall-4, but compose refuses such ids. Lay the chain of crystals over each. Ends that meet rock stop on the wall line: the south end of wall-14 at (1431, 971) and the north end of wall-15 at (1478, 1078) are up to 9 px shorter than in the remark, as the rest lies in the rock. The ridge at about (1434, 1178) to (1421, 1202) has no line, as the remark says."},
{"id":"chain-pocket","for":B+["editor"],"meant":True,"applies_to":{"box":[1340,1284,1424,1392]},"text":"wall-16 meets the rock at both ends, so the ground behind it in K-10 and K-11 is closed off all round. The remark crystal-chain-walls asks for this line, and the game map draws the chain from wall to wall too. The game map colours the ground behind as floor and the reachable data counts it as reached, so I kept it as floor with walls at full strength. For an editor: can people get in there in the game? If not, its walls should be paler (F-03)."},
]
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md';s=open(p).read()
new='''# Rolanberry Fields (110/0), cartographer

## Run of 2026-12-31, round r0
The ticket asks for the nation's banner, which is the decorator's. For me there were two new remarks and no findings.
- **partings-ledge-closed, done**: ledge-tf6445 goes on from (580, 1297) by (574, 1296) and (570, 1292) to the west wall at (565, 1289). It has no gap now. The height map shows the steep strip without a break, and the stops data has the whole ledge as a drop out of the basin. This replaces the fix of F001 below. The decorator is told that a red arrow belongs there.
- **crystal-chain-walls, done with other ids**: the four middle lines are wall-13 to wall-16, from north to south. compose refuses the ids chain-wall-1 to chain-wall-4. Ends in or at rock stop on the wall line.
- **Other ledge gaps**: W-05 is newer than the last run, so I looked at every gap in the height map again. All are smooth ramps and stay open.
- Six points were added to walls and floor where the new lines meet them; nothing there moves by more than half a px.
- **Checks**: the floor is now three pieces: the fields, the basin of Fountain of Partings, and the ground behind wall-16 in K-10 and K-11. `reach` names the last two; both follow from the remarks. `lint` names 33 loose ends, all meant: three are the free ends of the ridges. `drops` lists 146; I did not go through them again.
- **Unsure**: whether people can get behind wall-16. The remark closes it; the reachable data counts it as reached, and the game map colours it as floor. I left its walls at full strength and ask an editor in the handoff.

The rest of this report is from the earlier runs. Where it says that the floor is one piece or that all 6 exits can be reached, the above counts.

'''
s=new+s.split('\n',2)[2]
open(p,'w').write(s)
