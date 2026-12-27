import json
p='out/review-delta.json'; d=json.load(open(p))
d["coverage"].update({
"I-8":"Unchanged and clean: south round hall with its ledge, rock and open ramp.",
"J-8":"Unchanged and clean: ring of tunnels and pillars.",
"I-9":"wall-69 has full lines now, as the other decks have. The north deck is shut off from its stairs by a line up to the cave wall: a finding. I missed it in the earlier reviews.",
"J-9":"Unchanged and clean: the dead end is closed."})
d["summary"]="The four findings of the zone review are fixed: pond colour, one-way arrows, the doorway of _jk4 and the full deck lines. One fault remains that earlier reviews missed: at the north-east storehouse the line beside the stairs runs up to the cave wall and shuts the deck off."
d["new"]=[{"role":"cartographer","cell":"I-9/d1","box":[1174,1093,1187,1112],"ids":["wall-66"],"severity":"medium","category":"wrong",
"title":"wall-66 shuts the deck off from its stairs",
"text":"On the finished map the line between the stairs and the deck at u 1184 runs from (1184, 1110) right up to the cave wall, so the stairs stairs.se-right lead to nothing and the deck has no way in. In drawing.svg wall-66 ends at (1184, 1101), but the cave wall is so near there that compose closes the rest: it closes gaps of up to 6 px. The height map (street) has the landing at deck height, about 19 yalms, from the cave wall down to v 1101, with no rail across it, and mg view shows it open. The other four decks with stairs are open there, such as wall-64 at (1056, 1101). Right is the same opening here: end wall-66 a little sooner, at about (1184, 1103), so that the gap stays over 6 px, and look at the finished map to see that it stays open."}]
d["changes"]=[
{"id":"F002","status":"fixed","why":"The basin and both pools beside the bridge have the greener pond colour up to their lines; the lake keeps the water colour."},
{"id":"F003","status":"fixed","why":"One arrow on each bank, west over ledge-3 and east over ledge-4: tail on the high bank, head on the hall's floor, clear of water and walls."},
{"id":"F004","status":"fixed","why":"wall-70 and wall-71 make the doorway at (966, 1056), where the height map shows the gate; both join the tunnel's walls and the way is open. That wall-71 is only 3 px long comes from the tunnel's width there."},
{"id":"F005","status":"fixed","why":"wall-68 and wall-69 are drawn in full like the other decks."}]
json.dump(d,open(p,"w"),indent=1)
open('out/report.md','w').write("""# Review r0 of map 56/8, after the zone review

The 14 cells asked for were looked at. F002, F003, F004 and F005 are fixed. One new finding: wall-66 shuts the north-east storehouse deck off from its stairs (I-9).

## Unsure

- **The new finding is not new on the map.** Nothing changed at that line since the first review; I missed it there and called the cell clean. drawing.svg leaves a gap, and compose closes it as a gap of up to 6 px.
- **Doorway _jk4.** The two walls stand 8 px apart, as wide as the door, but with the ends of their strokes about 5 px stay clear on the map. The way still reads as open.
- **Arrows in the gully.** They have the stencil's own size, about 100 px, and are the strongest things in that hall. The style guide gives no smaller one.
- **Other maps.** That ponds, arrows and decks now match the other maps of the zone is taken from the zone review's findings; I see this map only.
- **Tone.** The gully floor and the eastern tunnels lie 7 to 14 yalms under the main floor, yet have almost its tone. This follows the standard setting, so it is no finding.

## Tool messages judged as fine

- lint: wall-71 is a stub of 3 px, because the tunnel leaves no more room beside the door.
- doors: the walls at _1km, _1kl and _1kp are the tunnels' own sides; _jko is a trap door in the bridge floor.
- reach: the three ways to 56/10 at the lake lie in water, and the island is joined to the rest under the bridge.
- drops: those left in the list, as far as checked, are gate frames, posts and crates, rocks, the bed under the water, and short steep places on the gully's slopes.
""")
