import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"pale-wall-stubs","for":["reviewer"],"applies_to":{"box":[966,1112,1082,1122]},
"text":"Where the pale terrace wall meets the ledge, at (971,1118) and (1077,1118), the first 2 px or so are dark: compose draws its corner pieces there at full strength, also for the end of the pale wall. The drawing has no line of its own there."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','a').write("- Where the pale wall meets the ledge, at (971,1118) and (1077,1118), a dark stub of about 2 px is left. It comes from the corner pieces compose adds, not from the drawing, and shows only when zoomed in.\n")
