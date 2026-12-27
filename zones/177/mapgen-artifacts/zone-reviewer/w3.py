import json
cross="are straight-edged crosses after the traced walls, like those of 177/2, and their openings to the corridor are still there."
fade="The floor and both walls now fade out together past the edge, before the oval hall, as on 177/3. The hall's wall is whole."
ch=[
("F004","All floor of 177/5 is laid floor and all walls are built: straight corridors, round halls, straight-edged crosses, as on the other maps. Both hall doors have a short wall on each side, the passage is open and the stair lines meet the walls. No duplicate: F002 was about two missing discs and F003 about the shape of the small rooms, this one is about built or natural for the whole map."),
("F005","All floor of 177/6 is laid floor and all walls are built, with straight corridors, round halls and straight-edged crosses. The hall door has its two short walls, the passage is open and the stair lines meet the walls."),
("F006","177/9 has laid floor and built walls again and matches the other eight maps. The hall door, the small rooms and the passage are open and the stair lines meet the walls. No duplicate: F001 asked for the opposite, natural ground, and was my mistake. It stays closed and must not be opened again."),
("F007","The four small rooms of 177/3 "+cross),
("F008","The four small rooms of 177/4 "+cross+" The ends of the arms come to a slight point, as in the data."),
("F009","The eight small rooms of 177/7 "+cross),
("F010","The eight small rooms of 177/8 "+cross+" The ends of the arms come to a slight point, as in the data."),
("F011",fade),("F012",fade),
("F013","All four doorways are necks about 12 px wide now, as on 177/7. The 20 px necks to the north-south corridors can stay: they already read as doorways."),
]
json.dump({"format":"remapster-review-delta/1",
"summary":"All nine maps now look drawn by one hand: laid floor, straight built walls, round halls and small rooms as crosses. The passages are open on both sides and lie where the other map says. All ten findings are fixed and there is no new one.",
"new":[],"changes":[{"id":i,"status":"fixed","why":w} for i,w in ch]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r1 with all nine maps, 177 (Ve'Lugannon Palace)

Looked again at the seven changed maps, 177/3 to 177/9, and compared them with 177/1 and 177/2 as seen in r0. All ten findings are fixed. No new ones.

F004 and F006 are no duplicates. F004 is about another point than F002 and F003. F006 asks for the opposite of F001, which was my mistake.

## Unsure

- **Built or natural.** All nine maps now show the palace as built. The stone in the corridors has no tiles, so the editors may want to confirm it.
- **Small rooms.** They are crosses, as in the data; the game map draws circles. On 177/4 and 177/8 the arms end in a slight point, on most others they are flat. I raised nothing for that.
- **Oval halls.** Their doorways are 12 to 20 px wide, depending on the map, and on 177/1 the corridors join them without a neck. The outline is a little more angular on 177/8 than on 177/7. All small, so not raised.
- **177/1, north-west and north-east stairs to Ru'Aun Gardens.** They end square, a little short of the floor in the data. Left to the map's own reviewer.
""")
