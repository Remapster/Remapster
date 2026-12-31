import json
H=json.load(open('out/handoff.json'))
d={h['id']:h for h in H}
d['yorcia-label']['text']="The label Yorcia Weald covers one short piece of a wall, wall-t7d3e2, near (1172, 995). It is known and stays (F003). N-03 does not let the name of an exit take the type of a building or door, and at 34 px it would not keep 3 px from the walls either. The nearest clear spot in its own size is about 390 px away, past several tunnels."
a=d['no-stairs-no-arrows']
a['id']='climbs-two-way'
a['text']="The slopes between the heights -30, -20 and -10 are bare rock with no treads in the texture: ramps, so no stairs are drawn. The five cliffs have climbing markers and people climb them both ways, so each has the red two-way arrow (E-09) and none a one-way arrow."
d['lines-across-tunnels']['text']="The game map draws a thin line across four tunnels, near (800, 483), (992, 1060), (1248, 1058) and (1118, 931). The first is the rock door _pi5, which does not open: wall-3 closes it (remark two-doors-are-walls). The other three stand at doors or barriers of the data (_7ij, _pig, _7il) that are open ways; no door symbols are drawn, so those lines are left out."
json.dump(H,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F003","reply":"refused","text":"The label stays where it is, as the finding asks if an exit label cannot be smaller. N-03 says so: the name of an exit never takes the type of a building or a door, and 34 px is the building type. I measured it all the same: at 34 px the text box is 192 x 36 px, and no place within 60 px of the pocket is clear of the walls by 3 px. Only a box of about 182 x 30 px goes in, touching the limits with no space left. In its own size, on one line or two, there is no clear place within 420 px of the road's end by labelspot. The name stays readable and crosses this one wall.","changed":[]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Cirdas Caverns, 270/1, round r0

A run for a regeneration ticket. The decor and the labels are unchanged: I checked them against the new floorplan and nothing had to move.

- **F003** (Yorcia Weald covers a piece of wall): refused, the label stays. N-03 does not let an exit take a smaller type, and at 34 px it would not fit clear of the walls either.
- **The two shut rock doors** (two-doors-are-walls): no decor, name or arrow of mine lies at them or behind them.
- **Water**: the underground river, filled inside the cartographer's outline.
- **Climbs**: the red two-way arrows at the five cliffs are kept from master. Each stands across its ledge with floor free on both sides.
- **Landmarks and stairs**: none. The game map shows no landmark, and the slopes are bare rock ramps.
- **Labels**: the five exits. The game map prints no other name but the title.
- **Handoff**: brought up to date for the climb arrows and the shut door in the north.

Unsure of:

- Yorcia Weald still crosses one short piece of wall. Only an editor can allow a smaller exit label, and 34 px would still be too wide.
- The river is water by the brief; the game map shows plain ground there.
- The nest of roots at (668, 1152) could be drawn as a landmark if the editors want it.
""")
