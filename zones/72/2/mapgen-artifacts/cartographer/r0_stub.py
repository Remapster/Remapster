import json
p='out/handoff.json'; h=json.load(open(p))
h.append({"id":"terrace-foot-stubs","for":["reviewer"],"applies_to":{"box":[966,924,1082,936]},"text":"Where the pale terrace wall meets the ledge, at (971, 932) and (1077, 932), the finished map shows a dark stub about 2 px high at the foot of the pale line. It comes from compose, which draws its corner patch in full ink also along the pale wall. Ending the wall 1 px higher did not help. The drawing is right there; if it is to go, it is for compose, and probably on every map of the zone with such a terrace."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
p='out/report.md'; s=open(p).read()
open(p,'w').write(s.replace("\nUnsure:\n","\nUnsure:\n- At both feet of the pale wall, (971, 932) and (1077, 932), the finished map has a dark stub about 2 px high. compose draws it in joining the lines; I found no way round it that leaves the ledge and the hall's walls as they are.\n"))
