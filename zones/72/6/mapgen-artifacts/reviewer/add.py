import json
p='out/review-delta.json'
d=json.load(open(p))
d["new"]=[{"role":"compose","cell":"H-8/a1","box":[959,968,965,1080],"ids":["wall-tde800"],
"severity":"low","category":"design","title":"The pale wall has a darker stub at both ends",
"text":"Where the pale outer wall of the low terrace meets the entrance hall, at (962, 971) and (962, 1077), its last 2 px or so before the hall's wall are darker than the rest. In map.svg, wall-tde800 is two paths, the line and a short piece that squares its ends, each with opacity 0.5, so they add up where they overlap. It shows only when zoomed in far. Right: one even half opacity up to the hall's wall (F-03), for instance with the opacity once on the group. drawing.svg is right; the cartographer has nothing to change. Other pale built walls that end on a full one may have the same."}]
d["summary"]=d["summary"].replace("No new findings.","One low finding for compose: a tiny darker stub at both ends of the pale wall.")
d["coverage"]["H-8"]+="; a darker stub of about 2 px at both of its ends, raised for compose"
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
r='out/report.md'
s=open(r).read()
s=s.replace("No new findings; none were open. The one","One new finding, low, for compose: the pale wall has a darker stub of about 2 px at both ends, at (962, 971) and (962, 1077), where two half-opaque pieces overlap. None were open. The one")
s=s.replace("gets there. `stops","gets there. `stops").replace("both ways. Nothing raised.","both ways. Raised only the stubs at the ends of the pale wall.")
open(r,"w").write(s)
