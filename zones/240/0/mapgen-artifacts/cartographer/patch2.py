import json
s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("built('mid-harbour',P('883,870 928,870 928,883 938,883 938,1165 957,1165 957,1161 1030,1161 1030,1143 1024,1143'),'66030')","built('mid-harbour',[P('883,870 928,870 928,883 938,883 938,1165 957,1165 957,1161 1011,1161'),P('1024,1161 1030,1161 1030,1143 1024,1143')],'66030')")
r("470,753 460,748 436,743 422,737 408,743 398,758 396,780 400,815 403,838","470,753 459,747 436,742 422,736 407,742 397,757 395,780 398,815 402,838")
r("404,751 455,751 455,837 404,837 404,751","407,753 455,753 455,837 407,837 407,753")
open('scratch/build.py','w').write(s)
H=[("rock-passages",None,[744,650,1345,872],"Note rock-passages: the two covered passages (box 784 763 904 836 and box 1255 663 1336 715) are drawn as the game's map draws them: land colour, no floor, thin side lines, no line across the mouths. The street runs through them, so the reach check calls the middle and east harbour cut off from the west; they are joined for a player. Do not fill them, and put no water there."),
("islets",None,[131,1110,1754,1734],"Note islets: the five islets of the game's map (near 160,1195; 685,1135; 890,1312; 907,1447; 1720,1710) are outlined with no floor: keep them in land colour, without water. All five are also in the data. The one near 890,1312 is moved 8 px east and 3 px south, clear of the cape, as the game's map has it."),
("land-no-floor",["decorator","reviewer"],[339,1223,1561,1964],"The capes, the far shores, the two rafts, the two ringed jetties with their stone pillars and the lighthouse islet are outlined without floor, as the game's map gives them the land colour: nobody reaches them. No water inside their outlines. The thin line beside each raft is a floating pole."),
("river",["decorator","reviewer"],[1114,192,1312,758],"Blacktea River runs between the two bank lines down to the street bridge at y 758 to 778. The line at y 633 is the waterfall's brink, a drop of about 9 yalm. The game's map draws a narrow bar across the river near y 585 to 600; the data has only water there, so it is left out."),
("orastery",None,[474,790,756,1036],"The terrace is floor-L1 with the two outside stairs, x 548 to 559 and x 644 to 656. The stairs are open at the north; their inner sides end at y 888, where the stairs reach the terrace, so the gap below that is the way on. The thin outline under it is the hall, room 411; the dashed line is the hall's ground wall under the terrace, open at door _6o2. The oval is the tower's base wall. The half ring in the south is street as on the game's map, reached only through door _6o2; the line at y 872 is a wall."),
("ships",None,[368,935,1100,1242],"The four ships are whole hulls of floor, also where the cabins are empty hull, so that no water shows inside. The thin outlines are the shop rooms 412 and 413, open to their gangways. No door is listed there: the entrances have none."),
("airship",None,[1656,930,1806,1022],"The pier's end is open at door _6os, where the airship docks. The square past it is the airship's cabin, room 416, with floor and no way drawn to it: it needs its landmark or name to make sense. The game's map leaves it out."),
("agency-stair",None,[1638,792,1693,842],"The strip on the north-east side of the air travel agency is an outside stair, open at the north-west and closed at the far end."),
("consulate-garden",None,[622,633,736,748],"The line round the consulate is its garden wall, the shape the game's map fills as the building. Nobody walks between it and room 410."),
("closed-warehouses",None,[395,625,948,839],"The three warehouses are closed blocks without doors: nobody goes in. The narrow ground between the third and the cliff is floor on purpose.")]
json.dump([{k:v for k,v in dict(id=i,**({'for':f} if f else {}),text=t,applies_to={'box':b}).items()} for i,f,b,t in H],open('out/handoff.json','w'),indent=1)
open('out/notes.md','w').write("""# Port Windurst, map 240/0, round 1

## Notes
- **rock-passages**: done. Both passages have the land colour and thin side lines, as on the game's map. The game's map also has a very faint line at the mouths; left out, as no line should cross a way.
- **islets**: done. The game's map has five, all five also in the data; no islet was found that only the game's map has. The one by the west cape is moved a little east to stand clear.
- **F002 (keep)**: the ground behind the third warehouse is drawn, with the cliff line round it.

## Moved or left out on purpose
- Shores follow the foot of the cliff at the water, so rock rims count as floor, as on the game's map.
- The nooks in the Orastery's two pools are smoothed to plain arcs.
- Left out: the straight ends of the terrain, crates, supports under the half ring, counters, and a scrap of the airship's gangway (1726 to 1740, 1013 to 1027).
- The ground strips under the Orastery's terrace, beside the hall, have no outline of their own: they lie under the terrace.
- Rafts, jetties and the lighthouse have no floor: the game's map draws them as land.

## Unsure
- The bar across the river near y 590 on the game's map is not in the data and not drawn.
- The end of the airship pier is open for door _6os; the game's map closes it.
- The inner sides of the Orastery's stairs end at y 888, where the heights become level; the earlier drawing ran them to y 904.
- `reach` reports the east exits as cut off. That comes from the passages having no floor.
""")
json.dump([],open('out/replies.json','w'))
