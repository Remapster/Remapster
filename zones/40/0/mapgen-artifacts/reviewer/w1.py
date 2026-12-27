import json
json.dump({"format":"remapster-review-delta/1",
"summary":"The map reads well and follows its original. The way at D-7 now ends with a wall at the new rocks, with nothing drawn behind it. No new finding.",
"remarks":{},
"coverage":{
"D-7":"the way ends at the rocks at about (559,853); both walls meet there without a gap, and nothing is left west of it",
"E-7":"wall-td1b43 runs on into wall-t825ef; road, outpost and its leader as in the original",
"E-8":"south walls and the leader as in the original; nothing changed here"},
"new":[],
"changes":[{"id":"F002","status":"fixed","why":"wall-tccfd0 and wall-td1b43 meet at (559,853), where the walkable floor ends at the new rocks. The floor and walls west of it are gone, with nothing paler in their place."}]},open('out/review-delta.json','w'),indent=1)
s=open('out/report.md').read()
i=s.index("## What I am unsure of")
s="""# Review r1 of 40/0, Dynamis - Buburimu (third loop)

F002 is fixed: the way at D-7 now ends with a wall at the new rocks, about (559,853), and nothing is drawn behind it. The game map still draws the way to about x 460; that difference is meant. No new finding, and nothing is open.

"""+s[i:]
open('out/report.md','w').write(s)
