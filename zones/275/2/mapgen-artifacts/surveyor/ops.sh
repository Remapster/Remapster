A(){ ./mg trim 275/2 "$@" | tail -1; }
IDS='["0:4758","0:4759","0:4852","0:4853","0:4785","0:4877","0:4878"]'
A add-op halls "{\"op\":\"drop\",\"ids\":$IDS,\"why\":\"low plinths along the walls of both halls that run on through the wall into the void; the floor of the halls lies under them\"}"
A add-op halls "{\"op\":\"notfloor\",\"ids\":$IDS,\"why\":\"tops of the same plinths, a yalm over the floor, half of them behind the wall\"}"
A add-op halls '{"op":"notfloor","box":[202,203,246,211.5],"h":[183,192],"why":"ledges on the two great pillars and the wall columns, 5 yalms and more over the upper floor of the north hall"}'
A add-op halls '{"op":"notfloor","box":[202,214.5,210,222.5],"h":[173,184],"why":"top of the slanting west wall of the lower floor, 6 yalms over it"}'
A add-op halls '{"op":"notfloor","box":[238,214.5,246,222.5],"h":[173,184],"why":"top of the slanting east wall of the lower floor, 6 yalms over it"}'
A add-op halls '{"op":"notfloor","box":[213,177,235,184],"h":[181.5,201],"why":"ledges on the shrine front in the north wall of the north hall, over its niche"}'
A add-sel halls target '{"source":"main","level":1,"box":[269,221,275,227],"h":[155,165]}'
A add-sel halls target '{"source":"main","level":1,"box":[208,202,240,212],"h":[170,179.5]}'
A validate
./mg extract cover 275/2 > scratch/c.txt; sed -n '1,45p' scratch/c.txt
for k in cover tex; do ./mg extract view 275/2 --trim halls --kind $k --box 173 172 339 338 --px 1400 >/dev/null; done
