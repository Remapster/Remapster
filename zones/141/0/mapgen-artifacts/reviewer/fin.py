import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The ways, huts, tunnels and exits match the game map and the data, and all four exits can be reached. The arrow of the south exit now stands off the terrace, as the remark asks. The height tones now set the upper terraces apart; only the word Elevator still has the type of a building."
d['remarks']={"decorator:south-exit-arrow-off-terrace":"followed"}
d['coverage']['G-6']="yard, watchtower and the mouth of the plank bridge are right; Elevator is lettered as a building, raised"
d['coverage']['H-7']="lift open to west and east; the drops round the terrace stand behind a palisade, so no red arrow is missing"
d['coverage']['I-6']="curved plank bridge and ways open; a palisade stands along the terrace's north edge, so no red arrow is missing"
d['new']=[{"role":"decorator","cell":"H-6/a2","box":[898,727,1022,868],"ids":["elevator"],"severity":"low","category":"design",
"title":"Elevator is lettered as a building, not small and slanted",
"text":"The label elevator in labels.json has the type building: upright, 34 px, and as strong as the name of a house. E-10 asks for the type door for this word: small, slanted and pale. Right would be the type door, with the place and the leader as they are. A nearer place is not asked for: labelspot finds none within 160 px of the lift for the smaller word that crosses no line. Also in: G-6."}]
d['changes']=[{"id":"F001","status":"accepted","why":"Looked at again on the new map: the yards are darkest, the terraces at 44 to 52 yalm a shade lighter, and the upper one at 60 and the top one at 84 clearly lighter still. The upper and the top one differ only faintly, but land and two walls lie between them, so the map reads well."}]
json.dump(d,open(p,'w'),indent=1)
