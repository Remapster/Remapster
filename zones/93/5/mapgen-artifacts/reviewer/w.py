import json
d={"format":"remapster-review-delta/1",
"summary":"The sides of the short way under the upper east terrace are now drawn as covered walls, as the zone review asked. Nothing else changed. The map agrees with the data and the game map; nothing is left open.",
"remarks":{},
"coverage":{
"H-8":"wall-20 and wall-21 are now dashed walls under the upper terrace, two clear dashes each, and touch no other line. The terrace's floor over them is even. Stairs, ledge-1 and the bridge are as before.",
"G-7":"Unchanged: tunnel loop and deck clean; _kl7 is under the deck, so its solid edge is right.",
"H-7":"Unchanged: passage open, bridge head and north terrace clean.",
"I-7":"Unchanged: horseshoe cave clean, way open.",
"G-8":"Unchanged: deck edge solid over _kl8 and _kl9, their ways dashed below; mounds have their lines.",
"I-8":"Unchanged: long cave and the ways round it clean and open.",
"G-9":"Unchanged: large cave and its pillar clean.",
"H-9":"Unchanged: junctions and dead-end cave clean.",
"I-9":"Unchanged: tunnel bend clean and open."},
"new":[],
"changes":[{"id":"F002","status":"fixed","why":"wall-20 and wall-21 are rm-s-wall on walls-hidden, and the finished map shows them as dark dashed walls under the terrace's solid edges (F-07). floor-13 is natural ground and does not show through the terrace."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
s=open('out/report.md').read(); i=s.index('Unsure of:')
open('out/report.md','w').write("# Report: review r0 of map 93/5, after the zone review\n\nF002 is fixed: the way under the upper east terrace has dashed walls as its sides. No new findings, nothing open.\n\n"+s[i:].rstrip()+"\n- **Same style as 93/3 and 93/7 (F002).** This folder has no drawing of those maps. I judged by the classes and the layer the finding names, not by a look at them.\n")
