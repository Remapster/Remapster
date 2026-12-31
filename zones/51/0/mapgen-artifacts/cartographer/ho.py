import json
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='closed-clearing']
D={e['id']:e for e in h}
D['further-ways']['text']="Five pieces are not on the game map or are joined differently: the sunken way from (715, 1455) by (800, 1540) to (710, 1640), the way from (850, 1510) up to the pond at (880, 1427), the way from (1490, 947) to the eastern watchtower, the two pockets at tunnel mouths (tunnel-pocket, mamook-clearing), and the hollow of cartographer:hollow-g9."
D['tunnel-pocket']['text']="The hollow at the Aydeewa Subterrane exit z1fg is reached only through its tunnel. People leave it over the drop at its north end, (830, 1178) to (840, 1175), into the hollow north of it (hollow-g9), and cannot get back up. The game map does not draw it."
D['mamook-clearing']['text']+=" The wood on its west side is closed now. The way from the tunnel runs along the bank, by (640, 1748) and (656, 1738); wall-405 stands on that bank now, up to 8 px further out than before, so that the way stays open."
D['mamook-clearing']['applies_to']['box']=[550,1640,730,1762]
D['ponds']['text']="Four ponds are cut out of the floor, at (979, 1392), (880, 1427), (1263, 1011) and (1199, 908), with the same shapes as before (F018). On its far side the wall now runs along the pond's own edge; only the side open to the floor has no line and needs the water's edge. Take the outline from the wall there and from the floor's edge on the open side. Open sides: east for (979, 1392), south and west for (880, 1427), south and east for (1263, 1011), north for (1199, 908)."
D['tone']['text']="The heights of the tone are unchanged from the last run: main floor 22, highest 52 yalms."
D['land-for-woods']['text']="The plain land between the ways is dense wood in the 3D, and the game map has its hills and trees there. More of it is plain now: see wood-edges."
D['broad-ways']['text']=D['broad-ways']['text'].replace('Drawn anew for','Drawn in the last run for')
h+=[
{"id":"wood-edges","for":["decorator","reviewer"],"text":"At the 13 places of cartographer:wood-edge-walls the wall stands at the edge of the dense wood, and the land behind it is plain. walkable.geojson and the heights still show floor there; that is meant. The ways beside it are narrow, about 7 to 10 px, and must stay clear of stencils and names. Places: (1160, 790), (1165, 1280), (975, 1345), (500, 1530), (830, 1450), (1310, 1655), (1150, 960), (1470, 910), (670, 1185), (645, 1705), (1410, 1155), (915, 1090), (860, 765)."},
{"id":"hollow-g9","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[804,1072,888,1182]},"text":"New floor for cartographer:hollow-g9, reached by a drop, so at full strength. Two stretches of its edge are drops people take one way only, tried in the game client: from the pocket north into the hollow at about (830, 1177), over the top of wall-418, and from the hollow north-east onto the way at about (878, 1093), over wall-415. Each needs a red arrow in that direction. All the rest of its edge is closed."},
]
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F018","reply":"fixed","text":"At all four ponds the wall now runs along the pond's own edge on the far side, so no floor is left between them, and the floor touches the pond on its open side only: pond.south (wall-416), pond.southwest (wall-416), pond.north and pond.east (wall-410). The ponds keep their shape; each is an opening at the floor's edge now, no longer a hole inside it. The small spit of wall south-east of pond.south at (994, 1397) is gone too, as it only closed off part of the rim.","changed":["wall-416","wall-410","floor-1"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Wajaom Woodlands, map 51/0, round r0

## Changed

- **cartographer:wood-edge-walls**: done at all 13 places, with the points of the remark. Each line joins the old wall at both ends, and the floor behind it is gone.
  - Place 10 (E-13) has two lines. Ended on the nearest wall each, they would have shut the tunnel z1fu off from its clearing. They meet at the wood's corner instead, (654, 1733) to (644, 1743), and wall-405 opposite moved up to 8 px out, onto the bank the height map shows. The way runs between them.
  - At D-12 and H-10 the way beside the new line was under 7 px wide. The wall on its other side moved out by 1 to 3 px.
  - Place 6 (J-13) ends 10 px short of the wall in the remark. The line runs on to it at (1333, 1674).
- **cartographer:hollow-g9**: the hollow is floor (floor-35), closed by wall-420 in the west and wall-421 in the east. It shares the top of wall-418 with the pocket, and wall-415 with the way north-east of it. That way stays open.
- **F018**: fixed at all four ponds. On the far side the wall is the pond's edge.
- **cartographer:broad-ways**: holds as drawn in the last run.

Coast, tunnels, watchtowers and tone are as before.

## Left to the other roles

Bushes, the signal tower, map numbers under exit names, entrance signs and the banner are not walls or floors. The names in the preview are the starting ones and still lie over walls. The two drops of the hollow each need a red arrow; the handoff says where.

## Left out on purpose

- The wooded high ground and the land behind the new lines, though walkable.geojson counts them as floor.
- The tops of the ruin arches.
- Openings for the doors _1f1 and _1f2, which stand at rocks.

## Checks

- `svgq.py reach`: 14 of 16 exits are joined. z1fg and z1fu are reached from their tunnels, and people leave their pockets only over a drop. The other islands it names are the hollow, the islet and the insides of two watchtowers, all meant.
- `svgq.py lint`: 8 loose ends, all on the far shores and meant.
- `svgq.py doors`: no line at any of the three doors, as before.
- `measure.py drops` lists about 1600 drops with no line, as the closed land has none. They were not gone through one by one.

## Unsure

- Place 10: the join of the two lines, and the bank opposite, are read from the heights and a 3D view. Nobody tried that way in the game for this.
- Other edges on level ground that the remark does not name still rest on the hedges of the 3D: south of Giwahb Watchtower, west of (530, 1450) and at (1030, 1580).
""")
