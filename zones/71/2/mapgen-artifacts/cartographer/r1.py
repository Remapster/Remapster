import json
s=open('scratch/build.py').read()
s=s.replace("    f([[(890,819),(915,819),(915,864)","    sand=[(893,852),(912,852),(912,870),(928,870),(928,922),(912,922),(912,940),(893,940),(893,922),(877,922),(877,870),(893,870)]\n    f([[(890,819),(915,819),(915,864)",1)
s=s.replace("(870,864),(890,864)]],'floor-L0')\n","(870,864),(890,864)],sand],'floor-L0')\n    out.append(f'<path id=\"floor-{47+2*south+east}\" data-layer=\"floor-L0\" class=\"rm-f-floor_field\" d=\"{path(T(sand),1)}\"/>')\n",1)
open('scratch/build.py','w').write(s)
ids=["floor-1","floor-11","floor-21","floor-31","floor-47","floor-48","floor-49","floor-50"]
json.dump([{"id":"F001","reply":"fixed","text":"The sand of each pit is now its own piece in rm-f-floor_field (floor-47 to floor-50); the stone border and the ramps stay laid floor, with the sand cut out of them. The edges were checked in the pit trim's texture for all four pits and lie where the finding gives them. The walls are unchanged and the sand's edge has no wall.","changed":ids}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
h.append({"id":"pit-sand","for":["decorator","reviewer"],"text":"The middle of each pit is sand, drawn as natural ground; the stone border and the ramps round it are laid floor. The sand's edge is a change of ground with no drop to speak of (0.6 yalm), so it has no line, and the pits' walls stay built (F001).","applies_to":{"box":[877,852,1184,1196]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read().replace("round r0\n\nThere were no remarks and no findings.\n","round r1\n\n## This round\n- F001, fixed: the sand in the four pits is natural ground, the stone border and ramps stay laid floor. Nothing else changed.\n- The brief changed only by the notes handed to the decorator; they ask nothing of the drawing.\n")
open('out/report.md','w').write(r)
