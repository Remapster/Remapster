import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({"I-10":"race hall, columns, stall and strip mirror the west one and match the texture; the same darker blob at the gateway (raised under G-10)","J-10":"east end of the race hall; the strip end is closed by a tiled wall in 3D, so closed is right; way north to the stable open"})
d['summary']="The map is complete and true: every hall, corridor, flight, counter and name of the game map is there, and all ways are open. The closed ends of the earth strips differ from the game map but are walls in 3D. One small blemish: a darker blob on the earth at the two south gateways."
d['new']=[{"role":"compose","cell":"G-10/a3","box":[835,1276,877,1325],"ids":["ground.edge","floor-13","floor-20"],"severity":"low","category":"design","title":"A darker blob lies on the earth at the south gateways",
"text":"The earth strip of the race hall is even in tone all along its straight, built walls, but round the open gateway at (854,1293) it darkens in a soft blob, about x 835 to 877 from y 1280 down, and along both sides of the way past (floor-13). The heights are flat there (-4), and all walls beside it are rm-s-wall_built. F-01 darkens natural ground along natural walls only, and not across an open mouth. It looks as if compose takes the sides of the way past on natural floor for natural walls. Right is one even earth tone from the strip into the gateway, which then only fades out. Also in: I-10/d3, the same at (1194,1293), floor-20."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 70/1, Chocobo Circuit

The map is complete, and every way on it is open. One low finding, for compose (G-10 and I-10): a darker blob on the earth at the two south gateways.

## What I am unsure of

- **Ends of the earth strips** (F-10, G-10, I-10, J-10): the game map lets them run out open. In 3D a tiled wall closes each of the four ends, so I agree with the cartographer and not with the decorator's handoff `strip-ends`.
- **Leaders of Bastok and Windurst**: each crosses three walls and three stair lines, and N-11 allows one line more than the building's own. Halls and corridors close these two stables in on all sides, so I found no way out with fewer walls. An editor may see it otherwise.
- **Where the leaders end**: in the side hall of each stable; the game map's leaders stop just outside the alcove of the same stable. I take the names to mean the whole stable.
- **Cause of the blob**: I saw the tone on the map and that the walls there are built; that compose takes the sides of the way past for natural walls is a guess.

## What the checks flag and why it is fine

- `doors`: all five gates have no line, and the opening is 17.9 px for a door of 11.5 px. They are low gates between two counters, and the way there is open.
- `reach`: the whole floor is an island, as the map has no zone line.
""")
