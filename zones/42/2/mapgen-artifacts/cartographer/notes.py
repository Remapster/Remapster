import json
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id'] not in('closed-tunnels','gone-ground-i6')]
h.insert(0,{"id":"closed-tunnels","for":["decorator","reviewer"],"applies_to":{"box":[855,610,1240,815]},"text":"The four cave tunnels were exits on the original. The exits are gone here, and an unseen wall stops people who come from the cave a few yalms into each tunnel. The map ends there with a natural wall (wall-43 north-west, wall-44 north-east, wall-45 south-east, wall-46 south-west), and nothing is drawn behind it, though the game map and the texture show the tunnels going on. No exit label, name or arrow belongs there. The data has these walls stop people from the cave side only; nobody is known to come from behind, so no one-way arrow either. reachable.geojson counts the tunnels as reached; no way in was found. The sliver of gone ground in I-6 lies on the south-east wall."})
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([{"id":"F001","reply":"fixed","text":"Checked first whether people get in. On the line of each unseen wall, the height map's level floor ends within about 1 px of the wall's two ends. The strips past the ends (up to 4.5 px in walkable.geojson) are the foot of the rock, where the height map rises or has no floor. reachable.geojson does count the tunnels as reached and does not say why; I found no way past the walls. So each tunnel now ends in a natural wall along its unseen wall, joined to both sides (wall-43 to wall-46), and the floor and walls behind are gone. The short piece on the cave side stays. The handoff closed-tunnels is rewritten.","changed":["floor-1","wall-tf89b1","wall-1","wall-2","wall-3","wall-4","wall-43","wall-44","wall-45","wall-46"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Cartographer, map 42/2, round r0

There was no feedback, and one finding, F001.

## Changed

- F001, fixed: the four cave tunnels (G-5, H-6, I-5, I-6) now end at the unseen walls that stop people coming from the cave. Each has a natural wall there, joined to the tunnel's sides. The floor and walls behind are taken out (E-01, E-11). The last run had drawn the tunnels to their dark ends.

## Left as it was

- Everything else, with the changes from master, is as it was placed. `svgq finish` names nothing in the four tunnels; the 5 reach places and 14 drops it lists are on the approved original too.

## Unsure

- `reachable.geojson` counts the four tunnels as reached, against the unseen walls in `stops.geojson`. The walls span the level floor, and only the foot of the rock lies past their ends, so I went by the walls. Nobody has tried it in the game for this map.
- The low way under the west walkway (F-9) still fades out to the west at x 718. The data's floor ends near x 745, and the brief names no exit, passage or change there. It stays as on the original.
""")
