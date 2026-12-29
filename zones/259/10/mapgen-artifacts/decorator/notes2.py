import json,re
p="out/handoff.json"; h=[e for e in json.load(open(p)) if not e["id"].startswith("way-covered")]
json.dump(h,open(p,"w"),indent=1); print([e["id"] for e in h])
p="out/report.md"; s=open(p).read()
s=s.replace("round r1","round r2")
s=re.sub(r"- \*\*F001\*\*.*\n","- **This round**: no findings for me, and nothing of mine changed. The cartographer marked the ways past the three gates as covered.\n- **F001**, settled: the three gates to the other maps have their bars, one on each side of the way.\n",s)
open(p,"w").write(s); print(s)
