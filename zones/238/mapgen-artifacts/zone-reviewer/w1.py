import json
json.dump({"format":"remapster-review-delta/1",
"summary":"The two maps fit together. The passage between them is open, lines up and has its arrow on both sides, and the gold buildings of one kind now have one form on both maps. Nothing new came up.",
"new":[],"changes":[
{"id":"F001","status":"fixed","why":"One arrow points north from (1074, 672) to (1074, 590), just past the end of the drawn way, in the style and length of south.arrow on 238/1. It touches no line and has no name or number."},
{"id":"F002","status":"fixed","why":"Seen beside 238/2: all five huts have smooth round ends like hut.west, hut.middle and hut.east there. The links, landings, labels and leader dots still fit, and no floor shows at the edges."},
{"id":"F003","status":"fixed","why":"Both halls end in cut corners as on the game map; corridor and stairs' edge are as before. Each corner is one straight cut, where the Optistery and the Aurastery have two short ones, but the three buildings now read as one kind."}]},open("out/review-delta.json","w"),indent=1)
p="out/report.md"; t=open(p).read()
t=t.replace("""# Zone review r0, zone 238 (Windurst Waters)

Three findings: one medium (238/2 has no arrow at the passage north), two low (round ends and cut corners of the gold buildings).
""","""# Zone review r1, zone 238 (Windurst Waters)

The three findings of r0 are fixed: the arrow at the passage north on 238/2, the round huts on 238/1 and the cut corners of the Rhinostery on 238/2. No new ones. The question below is still open.
""")
t=t.replace("the low finding on the Rhinostery falls away and the Optistery and the Aurastery change instead.","the Rhinostery goes back to round ends and the Optistery and the Aurastery change with it.\n- The Rhinostery's corners are one straight cut each, those of the Optistery and the Aurastery two short ones. I took that as near enough.")
open(p,"w").write(t)
