import json
h=[e for e in json.load(open("out/handoff.json")) if e["id"]!="northeast-bay"]
h.insert(1,{"id":"drain-mouth-left-out","for":["decorator","reviewer"],"text":"The wall and the floor pass the mouth of the northeast side hole on purpose (F002): the same drain mouths are on many maps of the zone, and the wall goes straight past them there and on the game map. This replaces F001, which had asked for a bay here.","applies_to":{"box":[986,986,1012,1002]}})
json.dump(h,open("out/handoff.json","w"),indent=1)
json.dump([{"id":"F002","reply":"fixed","text":"The wall and the floor pass the mouth at (990, 996) again, as on the game map and the zone's other maps. This undoes the bay that F001 asked for: its ground is level with the cave, but the zone's maps should agree.","changed":["floor-1","wall-tb4042","wall-t66fe9"]}],open("out/replies.json","w"),indent=1)
t=open("out/report.md").read()
def r(a,b):
    global t
    assert a in t,a; t=t.replace(a,b)
r("round r1","round r2")
r("- F001, fixed: the northeast side hole is now a closed bay with floor. Its ground is level with the cave, and rock closes its far end.","- F002, fixed: the wall and floor pass the northeast side hole, a drain's mouth, as on the game map and the zone's other maps.\n- F001, undone by F002: it had asked for a closed bay with floor there, which round r1 drew.")
r("- The west side hole","- The northeast side hole near (1000, 992) is not drawn (F002).\n- The west side hole")
r("- The data flags the ground of the northeast bay as water and has no walkable floor there. That people can step in is judged from the heights and the pictures.","- F001 and F002 ask for opposite things at the northeast side hole. Its ground is level with the cave, so people may be able to step in; the drawing follows F002, so that the zone's maps agree. The other maps are not in this sandbox, so that they draw it so is taken from F002.")
open("out/report.md","w").write(t)
