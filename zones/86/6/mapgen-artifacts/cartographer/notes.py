import json
h=json.load(open("out/handoff.json"))
h[0]={"id":"west-hole-left-out","for":["decorator","reviewer"],"text":"The dark side hole in the west rock is left out on purpose: it lies above a step of about 3 to 4 yalm, ends after a few yalms, and the game map does not draw it. The wall runs across its mouth, and the small walkable piece at (964, 1008) is left out with it.","applies_to":{"box":[958,1002,975,1014]}}
h.insert(1,{"id":"northeast-bay","for":["decorator","reviewer"],"text":"The small bay is a side hole level with the cave floor. The game map leaves it out. It is a dead end, closed by rock: no passage, no label, no water.","applies_to":{"box":[986,986,1012,1002]}})
json.dump(h,open("out/handoff.json","w"),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"The floor goes on into the northeast hole and the wall follows the rock round it. The ground has no step at the mouth, and a view from inside shows solid rock at the far end, so it is a closed bay. The west hole stays out.","changed":["floor-1","wall-tb4042","wall-t66fe9"]}],open("out/replies.json","w"),indent=1)
t=open("out/report.md").read()
def r(a,b):
    global t
    assert a in t,a; t=t.replace(a,b)
r("map 86/6, round r0\n\nThere was no feedback and there were no findings.","map 86/6, round r1\n\nThere was no feedback.\n\n## Findings\n- F001, fixed: the northeast side hole is now a closed bay with floor. Its ground is level with the cave, and rock closes its far end.")
r("- The two side holes near (1000, 992) and (964, 1008) are not drawn, as on the game map.","- The west side hole near (964, 1008) is not drawn: it lies above a step of about 3 to 4 yalm, and the game map leaves it out.")
r("- Short drops of 1.1 to 1.2 yalm at rocks inside the cave have no line.","- Short drops of 1.0 to 1.7 yalm at rocks and along the walls have no line.")
r("- The northeast side hole opens at floor level. The data flags its ground as water, so it does not say whether people can step in. If they can, it should be a small bay.\n","- The data flags the ground of the northeast bay as water and has no walkable floor there. That people can step in is judged from the heights and the pictures.\n")
open("out/report.md","w").write(t)
