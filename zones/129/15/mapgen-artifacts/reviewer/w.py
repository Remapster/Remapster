import json
d={"format":"remapster-review-delta/1",
"summary":"The cavern reads well: all seven passages are open, the walls follow the data, and the terraces, pits and tunnels are where the data has them. No way is closed and no walkable part is missing. One blemish is left: the south-east pit ends in a square stub.",
"remarks":{},
"coverage":{
"I-6":"the north tunnel is open at the passage to 129/11 and fades out; both walls follow the floor's edge",
"G-7":"only the way past the west passage to 129/10, open and fading; clean",
"H-7":"round chamber and tunnel follow the data, both ways to 129/10 are open; clean",
"I-7":"north terrace: the gaps at (1142, 903) and (1203, 946) are the two slopes in the height map; its edge joins the walls; the shell is at its place. The drop drops lists at (1173, 880) is the foot of the cavern wall, not a ledge",
"J-7":"the way to 129/11 is open and fades out; clean",
"H-8":"tunnel and west side follow the data; the middle terrace's west gap at (1037, 1038) is its slope; walls and edges join",
"I-8":"east pit and the shelf beside it match the chasm and its two notches; the shelf reach lists as an island is 2 to 4 yalms down, so its closed line is right. The south gap of the terrace at (1098, 1081) is its slope; the spiral follows the ridge; rock wall-2 is right",
"J-8":"the bay's corner and the east chamber follow the data, the way to 129/11 is open; clean",
"G-9":"the way to 129/14 is open and fades out; clean",
"H-9":"west and south pits lie on their chasms; the shelf reach lists at d3 is 2 to 4 yalms down, so its closed line is right; the south-west terrace's north gap at (1010, 1165) is its slope",
"I-9":"the rising tunnel follows the data and is open; the south-east pit is at its place, but its lower tip ends in a square stub (new finding)",
"J-9":"the tunnel's bend follows the data; clean",
"G-10":"the south-west tunnel and its closed end agree with the data and the game map; clean",
"H-10":"the terrace's west gap at (967, 1225) is its slope, its edge joins the wall; rock wall-3 and the south bay are right; the way to 129/16 is open",
"I-10":"only the way past the passage to 129/16, open and fading; clean"},
"new":[{"role":"cartographer","cell":"I-9/a4","box":[1100,1172,1120,1190],"ids":["wall-103"],"severity":"low","category":"design",
"title":"The south-east pit ends in a square stub",
"text":"At its lower end wall-103 runs into a sharp tip at (1115, 1187). The two sides merge there, the brown fill stops at about (1111, 1181), and a thick stub with a square end sticks out below it. It looks like a loose wall end. In the texture and height maps the chasm is no point here: the neck is about 6 px wide at y 1176 and opens to the south-east. Right would be a short blunt end across that neck, as wall-102 and wall-104 have it, with fill right up to the line."}],
"changes":[]}
json.dump(d,open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Review r0, map 129/15

The map is sound. One low finding: the lower tip of the south-east pit (wall-103).

Unsure of:

- Whether players can drop onto the two shelves beside the east and south pits, or down the terrace edges. The data does not say. The map shows no red arrows there, and I raised none.
- The spiral and the shell are not on the game map. Both are real shapes in the data, so I left them. An editor may see it otherwise.
- The walls lie 5 to 10 px off the game map in many places. They fit the texture and height maps, which count for position.
""")
