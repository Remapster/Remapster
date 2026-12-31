import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The four teleporter platforms are now the stencil teleporter-aht-urhgan, upright, 20 px square, exactly on their places, and the old rings and squares are gone. Walls, floor, doorways and stairs match the data and the layout of the game map, and every hall can be reached. No findings."
d['remarks']={"decorator:platform-stencil":"followed"}
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 73/1, Zhayolm Remnants, regeneration ticket #797

No findings. The remark platform-stencil is followed: the four teleporter platforms are the stencil `teleporter-aht-urhgan`, upright, 20 by 20 px, with their middles at (832, 960), (1088, 960), (1088, 1216) and (832, 1216). The old drawing of them is gone. That is also all that `gone.md` lists. All 18 cells were looked at.

## Routes

The map has no exit on its floor, so the walk starts at the closed south end.

- South end (H-11) to the middle hall in H-9, by G-10/H-10 and G-9/H-9: three narrow doorways and two flights; the way reads as open. The end is closed on the game map too.
- H-9 to the platform in I-10, by I-9, I-10 and H-10: clear, round three halls and a corner corridor.
- H-9 to the platform in I-8, by H-8, H-7, I-7 and I-8: clear.
- H-8 to the platform in G-8, by G-8, F-8, F-7 and G-7: clear.
- G-8 to the platform in G-10, by G-9, G-10, F-10 and F-9: clear.

Each teleporter hall has one way in. The game map, laid beside the map, has the same halls and corridors.

## What the checks still print, and why it is fine

- **lint, 8 loose ends**: the two sides of the doorway of each teleporter hall. The openings are real.
- **doors, 5 with "no line"**: all five are open, 9.6 px for a door of 6.4 px. The door stands in the thick wall, a little off the drawn line.
- **drops, 45 with a line just off**: column bases, door frames and trim beside a drawn wall. None is a ledge. `stops.geojson` has no line at all.

## Where I am unsure

- **South end**: the brief lists a way to Alzadaal Undersea Ruins at (964, 1387), set by hand and not exact, about 13 px past the closed end. The data has no floor there and the game map closes it, so there is no opening and no name (E-04). An editor who knows the place may want to say so.
- **Teleporter platforms**: in the texture each has a small step towards its doorway. The stencil has none, and the remark wants it upright and not turned, so I raise nothing. I see only this map and cannot compare the platforms with those of the other maps.
- **Height tone**: the halls lie between about 8 and 20 yalm, yet have one tone; only the low end of the south corridor is darker. This comes from the minimum range of 120 yalm (`mg tone`), and H-01 allows it. The stairs do not show which way they climb.
""")
