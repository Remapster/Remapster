import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("The map is right in shape and easy to follow, and all three remarks came through: no arrow at the low court, stairs from wall to wall, three platform stencils. "
 "The curved north wall is smooth now. One thing is missing: the way into Silver Sea Remnants, behind the south doorway, has no name.")
d['remarks']={k:'followed' for k in ('decorator:no-drop-low-hall','decorator:stairs-full-width','decorator:platform-stencil')}
c=d['coverage']
c['H-7']+='. The 1 yalm steps the drops check lists are the platforms\' edges and the kerb along the north wall, which need no line'
c['H-8']+='. Door _20t lies in the floor under the doorway _20n and needs no line; _20r and _20s (C-14) lie far off this map\'s floor'
c['H-9']+='. The way into Silver Sea Remnants at (1027, 1100) has no name: raised'
c['I-8']+=' (door _200 is the first of them, rightly without a line)'
d['new']=[{
 "role":"decorator","cell":"H-9/c1","box":[1012,1088,1036,1150],"ids":["map.name"],
 "severity":"medium","category":"missing",
 "title":"The way into Silver Sea Remnants has no name",
 "text":"The brief's table of exits has a way to another zone, Silver Sea Remnants (76), at (1027, 1100), just south of doorway _20n; the marker assault_seal stands there too. The map shows only a short way with stairs that ends at a wall, so a player cannot tell that this is where one enters the Remnants. The label map.name at (1024, 384) names the whole map, about 700 px away, and points to nothing. By N-02 a teleport to another zone has that zone's name beside it, small and pale, and by E-04 an exit that only the list of exits has gets a label too. Right: a second label \"Silver Sea Remnants\", type door, close beside the south way, without an arrow. The paper west of it is free, for example with the text ending at about x 1002 and its middle at about y 1120, below the west chamber and between two grid lines. map.name stays as it is."}]
d['changes']=[
 {"id":"F003","status":"fixed","why":"wall-1 is now 24 short pieces in map.svg in place of nine; the curve looks smooth at zoom 1, 2 and 5"},
 {"id":"F002","status":"accepted","why":"the five lines run from x 1014 to 1034 again, because remark stairs-full-width asks for it; the height map climbs over the whole width"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
