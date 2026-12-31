import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map reads well and all three new remarks are followed: the south corridor is closed by a wall, the stairs up are open at their top, and dashes carry their inner rim on. One thing is left for the cartographer: the two railed openings in the middle of the stairs down are bare paper, where W-12 has a pit. The square rim end of F007 is still there, for compose."
d['remarks']={k:'followed' for k in ("cartographer:south-corridor-barrier","cartographer:stairs-up-open","decorator:stairs-up-go-on")}
eye="the railed eye of the stairs is bare paper instead of a pit, raised"
d['coverage'].update({
"E-6":"Outline and outer wall of the stairs down are clean; "+eye+" at F-7",
"F-6":"Hall wall joins the stair's ring without a gap; "+eye+" at F-7",
"E-7":"Ring of the stairs down closes, treads faint; "+eye+" at F-7",
"F-7":"Ledge-1 parts the flight from the hall and tapers where the first step is level; "+eye+" here",
"E-9":"Ring of the southern stairs down closes, treads faint; "+eye+" at F-7",
"E-10":"Curved floor edge and ring clean; "+eye+" at F-7",
"F-9":"Corridor opens into the south-west hall, ledge-2 tapers at the first step; "+eye+" at F-7",
"F-10":"Hall wall is whole and joins the stair's ring; "+eye+" at F-7"})
d['new']=[{"role":"cartographer","cell":"F-7/a1","box":[685,813,723,851],"ids":["wall-t51a6d","wall-3","wall-t9613a","wall-4"],
"severity":"medium","category":"wrong","title":"The railed openings in both stairs down are not drawn as pits",
"text":"The circle in the middle of the north-west stairs, centre (704,832), radius 19, and its mirror in the south-west stairs, centre (704,1216), box 685,1197 to 723,1235, are bare paper inside. So they read as solid pillars, like the closed block in the central hall. They are open shafts: the height map has nothing in them on this map, and the 3D view of the whole zone shows the floor of 184/1 below, behind a rim. Where the height map shows the rim, along the first part of the flight and on the west side, it stands 1.1 to 1.6 yalms over the floor beside it, more than the 1 yalm people can step up. On the side of the upper floor the height map shows no rim, but the 3D view does: at the north-west stairs, seen from (704,790) and (730,812), it runs on round as a wall with no gap. The south-west stairs are the mirror of them. W-12 (2026-12-30) calls a shaft over floor of a lower map a pit where a rim keeps people out, and its sheet shows this very case, a spiral stair with a brown middle. This answers the question in your handoff stair-eyes: the rule needs no remark of its own. Right: each circle is one closed built wall line with data-pit=\"1\", so that compose fills it brown. Each outline is in two pieces now (wall-t51a6d with wall-3, wall-t9613a with wall-4): take the circle's arc out of the long wall and keep the rest of that wall, with the curved floor edge still ending on the circle. The place and size stay. The middle of the stairs up at (1216,1216) is floor of this map and stays as it is. Also in: E-6, F-6, E-7, E-9, F-9, E-10, F-10."}]
d['changes']=[{"id":"F007","status":"open","why":"Still so: the rim of the stairs up ends at (1235,1221) at full width with a square end. Its other end, at (1216,1235), is square too, but the dashes go on from there, so only the first needs the taper."}]
json.dump(d,open(p,'w'),indent=1)
