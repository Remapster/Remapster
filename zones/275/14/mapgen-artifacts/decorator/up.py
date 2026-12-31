import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='middle-hall-benches':
        e['text']="The low stone benches along the walls of the middle hall are left out: the game map does not show them and walkable.geojson counts their place as floor. The solid piers in the middle of its north and south wall are the cartographer's, drawn as part of the wall line (wall-blocks-in-halls)."
h+=[{"id":"lift-shaft-no-decor","for":["reviewer"],"applies_to":{"box":[807,839,977,1009]},
"text":"The brown square is the open lift shaft, the cartographer's wall-1, drawn as lift-shaft-pit asks. It has no lift, platform, name or arrow on purpose. The game map does not show the shaft."},
{"id":"no-drop-arrows","for":["reviewer"],"applies_to":{"box":[688,720,1286,1304]},
"text":"The drops in stops.geojson are no ways down: they start on wall tops, roof rims and door ornaments, 6 yalms or more over the floor, which nobody is known to reach. So there is no red arrow (E-09)."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, 275/14, r0 of the regeneration

There were no remarks for the decorator and no open findings.

decor.svg and labels.json stay empty. The game map shows only the outline of the halls and corridors, and its only text is the title. The brief lists no exits and no water.

What changed in the floorplan since the last run, both by remarks to the cartographer:

- **Lift shaft** (lift-shaft-pit): a brown square where two corridors end. The remark asks for no lift, platform, name or arrow there, so I added none.
- **Piers in the middle hall** (wall-blocks-in-halls): a shallow point in the north and in the south wall. They touch nothing of mine.

What I checked:

- **Stairs:** none. I measured the heights along nine stretches of corridor and looked at all corridors in one texture picture: the slopes rise evenly and no treads show.
- **Drops:** no arrows. The drops in the data start on wall tops, roof rims and door ornaments, which nobody is known to reach.
- **Red floor crosses** in the two diamond halls: left out. People walk over them, and the game map does not show them.
- **Benches in the middle hall:** left out, as scenery the game map does not show.
- **Preview:** it matches the game map, apart from the lift shaft, the piers, and the middle hall's stepped sides, cross wall and south door, which come from the remarks and the data. The label, leader, decor and reach checks report nothing.

Unsure of:

- The red crosses are the most striking thing in the diamond halls. If an editor wants them as a landmark, they can be drawn as a plain outline at (892, 1180) and (1148, 924).
""")
