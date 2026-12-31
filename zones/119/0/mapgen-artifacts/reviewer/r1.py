import json
json.dump({"format":"remapster-review-delta/1",
"summary":"The doubled name is gone: Meriphataud Mountains [S] stands once beside the Cavernous Maw, and nothing else on the map changed. The map follows the data and the game map, and every exit can be reached. Only the faint shadows of F004 are left, low, for compose.",
"remarks":{},
"coverage":{"J-5":"as before, way open; clean","K-5":"as before, way west of the island open; clean","L-5":"as before, outer wall whole; clean",
"G-6":"faint shadow still on the high ground west of ledge-39 (F004); the rest clean","J-6":"as before, way to the north-east open; clean",
"K-6":"the name Meriphataud Mountains [S] stands once, clear of the wall and the grid lines; clean","J-7":"as before, bank ends open, island closed; clean","K-7":"as before, way east of the island open; clean"},
"new":[],
"changes":[{"id":"F005","status":"fixed","why":"teleport.maw is gone from the map; only teleport.maw_present_left:97 is left, at its place and clear of every line"},
{"id":"F004","status":"open","why":"nothing changed there: the faint dark patch still lies on the high ground at (934, 793) beside ledge-39; low, for compose"}]},
open('out/review-delta.json','w'),indent=1)
r=open('out/report.md').read(); i=r.index('## Routes')
r="""# Review r1 of map 119/0, Meriphataud Mountains (regeneration ticket #921)

r0 looked at all 75 cells and found both changed remarks followed. r1 looked at the 8 cells round the one change: the doubled name Meriphataud Mountains [S] is gone and F005 is fixed. Nothing new was found. F004, the faint shadows on the high ground beside some ends of the road banks, stays open for compose, low.

"""+r[i:]
r=r.replace("Raised: the doubled name beside the Maw at K-6.","The name beside the Maw at K-6 stood twice in r0 (F005) and now stands once; walked again in r1.")
r=r.replace("labels says OK for its 8, but it does not check the names mg adds from exits.json, so it misses the doubled name.","labels says OK for its 7. It does not check the names mg adds from exits.json, so the name beside the Maw was checked by eye.")
open('out/report.md','w').write(r)
