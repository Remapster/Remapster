import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id'] not in('round-hall-storeys','hall-mouths','lift-opening','loop-zone-lines')]
def a(i,f,b,t,**k): h.append(dict(id=i,**{'for':f},text=t,applies_to={'box':b},**k))
DR=['decorator','reviewer']
a('round-hall-pit',DR,[964,964,1084,1084],"The open shaft of the round hall is a pit now (W-12, data-pit), as the style guide names it for the lift in Pso'Xja. Its paved bottom at -16 is no longer drawn: the hall down there has a closed wall all round and no door, in the 3D view of the whole zone. The walkway along the west wall, the bridge, the ring and the balcony at the north-east corridor are floor at height 0. The balcony has no way to the walkway. No red arrow belongs here (E-09). The game's map draws only the plain circle.")
a('lift-platform',DR,[1008,1008,1040,1040],"The round place inside the ring is the platform of lift @094, drawn as plain floor (E-10) because it fills the hole when it is up. Its edge has a line, open on the west over the full 16 px of the bridge. svgq doors calls door _i9i narrow because the door's box, 25.6 px, is wider than the bridge. The place needs the label Elevator, where the last run had Lift. A second circle for the platform is not needed: with the ring's two lines it would look like a target again (F002).",meant=True)
a('loop-zone-lines',DR,[1083,851,1197,941],"The zone lines z09s and z09w cross both long sides of the loop at x 1136 and lead elsewhere in the zone, so people may never walk its far end. It is drawn whole, as plain floor with no context piece and no open end, because the game's map and the data both have it so (E-02: as far as the game map draws it). Ending both sides past the zone lines was tried: it cuts the south-east room and the balcony off from the rest and loses the game map's shape. The reviewer or an editor may decide otherwise.")
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Pso'Xja 9/16, regeneration for the style guide of 2026-12-23

No remarks and no open findings to answer.

Changed:
- **Round hall (W-12):** the open shaft round the lift is a pit, one closed line with `data-pit`. The deep floor at -16 is no longer drawn, nor are the two dashed arcs of its wall under the corridors. The style guide names this shaft as its example, and the 3D view shows no door at the bottom.
- **Lift (E-10):** the hole in the ring is now plain floor, the lift's platform. Its line is open to the bridge over 16 px (10 before).
- **Height tone:** the heights set by hand are taken out. All floor drawn now lies near 0, so it has one even tone.
- **Floors** overlap where the north-west and north-east corridors meet the hall, so that no seam shows.
- **Class values** in the drawing are those of today's tokens.

Looked at and kept: the straight built walls (laid stone everywhere), the doorways at their true 10 px (R-06), and the three square rooms as floor with walls (R-02).

Left out on purpose, as before:
- The west, east and south groups and the way to Beaucedine Glacier: they belong to other maps of the zone (F001).
- The half-round pillars along the walls, the low parapets and the kerb round the shaft.

Unsure of:
- **The pit.** The data counts the bottom of the shaft as walkable floor, which would make it a hole (W-11). I found no way in or out on foot, but whether a player can drop down there was not tested in the game.
- **The loop.** Two zone lines cross it at x 1136, so its far end may never be walked from here. It stays whole, as on the game map.
""")
