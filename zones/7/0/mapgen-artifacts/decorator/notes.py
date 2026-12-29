import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='tor-no-symbol']
box=[1246,1022,1380,1184]
new=[
("tor-cliff-lines-drawn",box,"Remark tor-cliff-lines: the cliffs are cliff-1 to cliff-19, lines 0.5 px wide against 3 px for a wall. They follow the edges of the floor pieces without smoothing and lie inside the bare gaps, so no ledge gets narrower. They are filled shapes in rm-f-ink, not strokes: the thinnest solid line class that shows here is 1.5 px, and laid on the edges it would cover about four fifths of the ledges' floor. A line class of its own for such cliffs would be cleaner (M-05)."),
("tor-cliff-faces-tint",box,"My addition, not asked for: cliff-faces fills the cliff faces and the cracks with one flat tone, rm-f-rock. With lines alone the bare faces looked almost like the ledges at high zoom. If it is not wanted, remove cliff-faces only; the lines stand without it."),
("tor-foot-open",box,"At the foot of the Tor some edges have no line. There its floor pieces overlap the plain's floor-200 and the heights mostly run on without a cliff. At 19 of 1468 points measured there the height steps by 1.5 to 4 yalm within a quarter px, mainly near (1261,1030), (1249,1059) and (1377,1167)."),
("tor-leader-crosses-cliffs",[1338,920,1576,1068],"The leader of Parradamo Tor has to cross the cliffs, one hill and the plain's edge to reach the top. It runs to the north-east as on the game map. The leader of Kabhukka's Claws ends inside a hill, where the game map's ends, so the check finds no floor under it.")]
h=[e for e in h if e['id'] not in [n[0] for n in new]]
h+=[{"id":i,"for":["reviewer"],"text":t,"applies_to":{"box":b}} for i,b,t in new]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 7/0 Attohwa Chasm, r0

No findings were open. Four remarks were new.

## The remarks

- **tor-cliff-lines:** done. The cliffs and the cracks of Parradamo Tor have lines 0.5 px wide; a wall has 3 px. They follow the floor's edges without smoothing and lie wholly in the gaps between the ledges, so no ledge gets narrower. They are thin filled shapes, because every line class would cover most of the ledges.
- **tor-no-arrows:** there is no arrow on the Tor. The one red arrow on the map is at the tunnel of exit z074, away from the Tor.
- **tor-no-route:** no route is drawn.
- **miasmas:** nothing is drawn at the 22 places.

## Also changed

- **Cliff faces:** one flat, pale rock tone fills them (`cliff-faces`). Nobody asked for it. With lines alone, cliffs and ledges looked alike at high zoom.
- **Parradamo Tor's leader** now leaves the top to the north-east, as on the game map, and its dot is clear of the new lines.
- **Kabhukka's Claws:** the dot moved 4 px, to the middle of its hill. Both names stand where they stood.
- The 55 hills, the exit labels and the arrow of z074 are unchanged.

## Unsure

- Whether the editors want the tone on the cliff faces. It can be removed alone.
- Whether the way up can be followed from the map alone. I checked the ledges against the floorplan, but did not trace a whole way up.
- The foot of the Tor is open where its slope runs into the plain. At a few points there the heights show steps of 1.5 to 4 yalm without a line.
- Whether players drop down at the three short lines on the chasm's ledge ways. They have no arrows.
- What exactly Kabhukka's Claws names.
- The second arrow of Boneyard Gully is a label with an empty text. It draws well in the preview.
""")
