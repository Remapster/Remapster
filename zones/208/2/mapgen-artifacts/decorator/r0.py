import json
h=[
 {"id":"pond-g14-filled","for":["reviewer"],"applies_to":{"box":[856,1748,928,1828]},
  "text":"The basin at G-14 is filled with the pond colour, rm-f-pond, up to the cartographer's line wall-t305da (remark hollows-with-water, W-12, S-03). That line is its edge, so the decor adds none. The 3D view shows bare ground there and the game map draws nothing: both are known and say nothing against the water. This takes back the older handoff basin-dry. The pond has no label, as no file here names it."},
 {"id":"decor-only-pond","for":["reviewer"],
  "text":"The pond at G-14 is the only shape in decor.svg, on purpose. The game map shows no landmark, water or stairs on this map. The climbs, such as the corridor corner at J-9, have no lines across them in the texture, so they are ramps and stay plain floor (F-08)."},
 {"id":"pit-rims-no-arrow","for":["reviewer"],
  "text":"The rims of the two sand bowls at E-11 and M-9 have no red arrow, as a pit gets none (E-09) and a trap floor is plain floor (R-07). At M-9 the walker of stops.geojson finds a way back up. At E-11 it finds none, and the height map is about as steep in the gap of the rim as people can climb, so whether they get out there is open."}]
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Quicksand Caves, map 208/2, r0 (regeneration ticket)

There were no remarks and no findings for the decorator. The cartographer's remark hollows-with-water asks for one thing of the decorator, and it is done.

## New in this run
- **Pond at G-14**: the basin east of the cave at F-14 is filled with the pond colour, up to the cartographer's line. The last run left it dry, going by the 3D view; the floor data has deep water there, and that decides (W-12). The game map names no pond, so it has no label.
- The three new rocks (two in the cave at E-11, one in the cave at F-14) touch nothing of the decor.

## Unchanged
- **Eastern Altepa Desert**: beside its arrow, on two lines, where the game map prints it.
- **Western Altepa Desert**: not on the game map; the name comes from the exit data. It stands under its arrow, between two grid lines.
- The game map prints no other name, so there is no other label. The trap floors have none (R-07).
- **Stairs**: none. The climb at the corridor corner at J-9 was found in an earlier run to be a ramp; it was not looked at again.

## Unsure
- The sand bowl at E-11: the gap in its rim is about as steep as people can climb, and the simulated walker finds no way back up there. At M-9 it finds one. Neither has a red arrow, because a pit gets none (E-09). Somebody who tries it in the game could settle whether E-11 is one-way.
- Nothing on the map shows that the lower tunnels are reached through the trap floor at E-11. The rule wants it so (R-07), but a player may wonder.
- The faint band across the exit to Western Altepa Desert is F002, for compose. It was not checked again.
""")
