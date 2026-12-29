import json
p='out/handoff.json';h=[e for e in json.load(open(p)) if e['id'] not in('terrace-ledges','terrace-foot','gates')]
b=["decorator","reviewer"]
h=[
{"id":"terrace-north","for":b,"meant":True,"text":"The upper rock terrace in the north bulge of the wall. ledge-1 is its edge and runs from wall to wall, as on 93/14 and 93/18 (F003), so the drawing shows no way up. The game map does not draw it.","applies_to":{"box":[1030,982,1064,997]}},
{"id":"terrace-east","for":b,"meant":True,"text":"The upper rock terrace in the east bulge of the wall. ledge-2 is its edge and runs from wall to wall, as on 93/14 and 93/18 (F003), so the drawing shows no way up. The game map does not draw it.","applies_to":{"box":[1115,1037,1131,1072]}},
{"id":"lower-step","for":["reviewer"],"text":"The lower step in front of each terrace has no line, for the sake of the zone's other halls (F003). Its fronts, near (1050,1002) and (1110,1050), do drop about 2.2 yalms; F001 had asked for ledges there, and F003 takes them out again.","applies_to":{"box":[1036,994,1118,1058]}},
{"id":"passages-solid","for":b,"text":"The sides of all four ways past the map are solid and fade out, set by hand with data-covered=\"no\" on floor-2 to floor-5, as on the zone's other maps (F004). A gate stands across each. The game map draws these ends closed.","applies_to":{"box":[820,980,1192,1190]}},
]+h
json.dump(h,open(p,'w'),indent=1)
json.dump([
{"id":"F003","reply":"fixed","text":"ledge-1 and ledge-2 run on to the wall at both ends; ledge-3 and ledge-4 are gone. Two things to know. This reverses F001, which the brief lists as settled: the fronts of the lower step do drop about 2.2 yalms, so they are left out for the zone's sake, not because they are low. And the ends of the upper edges are less steep than the middle, about 48 degrees near (1056,991) and (1120,1055), so the walkable floor counts them as walked; I could not check that in the game. I have not seen 93/14 or 93/18 and went by your words.","changed":["ledge-1","ledge-2","ledge-3","ledge-4"]},
{"id":"F004","reply":"fixed","text":"data-covered is \"no\" on all four; their sides are solid and fade out. I had set \"yes\" because a gate stands across each way.","changed":["floor-2","floor-3","floor-4","floor-5"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Ruhotz Silvermines, map 93/16, round r2

## This round

- F003, fixed: `ledge-1` and `ledge-2` now run from wall to wall, and `ledge-3` and `ledge-4` on the lower step are gone. This takes back what F001 asked for in the last round.
- F004, fixed: the sides of all four ways past the map are solid and fade out.

There are no remarks. F002 is for compose; it was about `ledge-4`, which is no longer there.

## What is drawn

- One cave floor on `floor-L0`, natural ground, with natural walls all round. The walls start from the four traced lines, with points moved to the floor's edge in the texture map and the walkable floor.
- The west end of the tunnel is open, where the traced line ran across it. The gap in the arena's south wall is closed.
- Four passages, each with a short way past the map in `context`.
- Three rock pillars as small closed outlines, and one ledge at the edge of each upper terrace. The game map has neither.

## Left out on purpose

- Hoists, rubble heap, boulders, sheds and carts: plain floor.
- The lower step in front of each terrace, though its fronts drop about 2.2 yalms: the zone's other halls leave it out (F003).

## Unsure

- Whether people can climb the upper terraces. The drawing now says no. The walkable floor says yes, by a slope of about 48 degrees near (1056,991) and (1120,1055).
- The bends of the ways past the passages come from 3D views, by eye.
""")
