import json
P='out/handoff.json'; h=json.load(open(P))
D=["decorator","reviewer"]
h=[e for e in h if e['id'] not in('south-room','south-room-stairs')]
for e in h:
    if e['id']=='beds':
        e['text']="The strips and patches between the walkway edges and the stone hall walls are the waterway's bed, at -5 yalms, about 10 under the walkways. Nobody reaches it, so it has no floor here on purpose. The game map draws all of it green. The 3D shows dry stone, but the floor data has deep water at eight spots of it, all in the strips beside the walkways at four gates (the brief's Hollows with water). They are parts of the one channel, no ponds of their own, so they have no outline of their own. The decorator decides on the fill. The bed is closed by the lines round it, also the four openings in the crossing of the south-west hall. The ground between two halls is solid and stays paper."
    if e['id']=='gates':
        e['text']="channels-run-on-beside-the-ways: the water now goes on through the strips on both sides of the walkway where it goes through the wall between two basins, so the basins join there. Each strip is 7 px wide and 16 px long, channel and not floor: fill it like the basins. Middles of the walkways: (960,736), (1344,864), (832,992), (832,1120), (960,1120), (896,800), (896,928), (1152,928), (1280,928), (640,1056), (768,1056), (1152,1056), (1280,1056), (1024,1312), (1152,1312), and (1088,1120), see south-gate-channel. The game map closes the channel there; the difference is meant."
h.insert(1,{"id":"south-gate-channel","for":D+["editor"],"applies_to":{"box":[1064,1104,1112,1136]},"text":"The gate between the middle hall and the south room, (1088,1120), is a sixteenth place drawn as channels-run-on-beside-the-ways asks, though the remark does not list it. The new data shows the same neck there: ground at -5 yalms without a break, to 16 px from the middle of the walkway on both sides, with deep water in the floor data. The walkway runs through, open; the planks missing in the picture are no gap in the floor."})
h.insert(2,{"id":"south-corridor-end","for":D,"applies_to":{"box":[1240,1168,1320,1200]},"text":"south-stairs-shut: the corridor east of the south room ends at a wall at x 1248, the foot of the stairs, as nobody can go up them. No stairs, name, arrow or water east of it, although the game map and the texture show a piece there. This replaces south-room-stairs and goes before F002."})
json.dump(h,open(P,'w'),indent=1)
open('out/report.md','w').write("""# Rala Waterways [U], map 259/5: cartographer, round r0

A regeneration ticket (#1015) and two remarks. No open finding.

## Remarks
- channels-run-on-beside-the-ways: done at all 15 places. The hall walls end 16 px from the middle of the walkway and are joined there by a line across, on both sides. The walkways are unchanged. The decorator is told that the water goes on through the strips.
- south-stairs-shut: done. The corridor ends at a built wall at x 1248, y 1175 to 1193. The data has the foot of the stairs at the same place. The floor east of it and the fading piece are gone. This reverses F002.

## The south room on the new data
- Outline: the hall, the platform, the walkway from the north and the way east fit the new texture and heights within about 1 px. Nothing had to move but the two places above.
- Gate (1088,1120): the walkway runs through, open. The channel beside it is drawn like the 15 places, though the remark does not list this one: the ground at -5 yalms goes on there in the same width. **An editor may want to confirm it.**
- Left out: the small wall pillars round the hall, and the jog of about 1 yalm in the hall wall beside the way east (W-07). The game map has neither.

## Unchanged, left out on purpose
- Pillars, buttresses, roof beams, leaning planks, crates and their low stages. The drops that svgq still lists beside walked floor are up to 1.5 yalms high; none was changed in this round.
- The scrap of floor near 1296,1280, and anything at door _77w: no walkable floor there.
- The waterway's bed has no floor, as nobody reaches it.

## Unsure
- The sixteenth place at the south gate, as said above.
- What lies behind the carved slab at the south-east end, which stays closed as on the game map.
- Whether the bed should look like water everywhere: green on the game map, dry in 3D, deep water in the floor data at eight small spots.
""")
