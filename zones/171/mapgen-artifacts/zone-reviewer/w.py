import json
d={"format":"remapster-review-delta/1",
"summary":"The three maps fit together. Both passages are open on both sides and lie where the other map says, the exit label has one spelling, and floors, walls and tones look drawn by one hand. One blemish: the passage from map 1 to map 3 is dashed on map 1 alone.",
"new":[{"map":"171/1","role":"cartographer","cell":"J-10/a3","box":[1238,1278,1264,1316],"ids":["floor-4"],"severity":"low","category":"design",
"title":"The passage to map 3 is dashed on this map only",
"text":"The sides of the way past the passage (floor-4) are dashed. The same passage on 171/3 (its floor-3, at 1248, 848), the other passage on this map (floor-3, at 1054, 1008) and its other side on 171/2 (floor-3, at 1056, 1326) all have solid sides that fade out. It is the same open cave tunnel in all four places, and the game map draws its walls solid here too. Right: solid sides that fade out, as at the others. data-covered=\"no\" on floor-4 does it; its shape can stay."}],
"changes":[]}
json.dump(d,open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r0, zone 171

One finding, low: on map 1 the passage to map 3 has dashed sides, while the other three passage ends of the zone have solid ones.

Checked and in order: both passages from both sides, the exit labels, the floor on two maps (only the strips at the passages), walls and height tones.

## Unsure

- Map 3, J-8, about (1268, 1056): the data has a short piece of floor east of the big hall, cut off straight at x = 1280. It is not drawn. In 3D the hall's rock wall stands closed in front of it, seen from both sides, and the game map shows nothing there. No exit is listed for map 3. I take it as floor nobody can reach and raise nothing. If players can walk through that wall in the game, a way is missing here.
- The dashed sides may be what compose works out by itself from the rock above. By that reading all four ends lie under rock; I ask for solid ones because three of the four are solid and the game map draws them so.
""")
